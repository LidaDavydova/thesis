"""Web annotator for the blind two-annotator review of the 18-task bank.

Run from the repository root:

    streamlit run pilot/benchmark/mbpp/annotator_app.py

The app is the annotation front end. ``annotate.py`` stays the shared data and
merge layer: both write the same ``annotation_<name>.json`` state files, so
``annotate.py --stats`` and ``--apply`` keep working, and a review can be
started or resumed here at any point.

Blindness is enforced structurally: the page is built by ``public_task`` from an
allow-list of fields, so ``recommendation.correct``, ``canonical``,
``accepted_equivalence`` and ``flags.model_seeded`` never reach the browser. The
merge tab additionally refuses to run until both annotators have completed
every task, because its output compares verdicts with the hidden label.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import streamlit as st

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import annotate as A  # noqa: E402

VERDICTS = (A.CORRECT, A.INCORRECT, A.UNSURE)
CANONICAL = ("ok", "problem")

INTRO_MD = """
### What you are judging

Each task shows one LLM recommendation. Judge the recommendation, not the model:
the task's own label, the canonical answer and the accepted-equivalence set stay
hidden. You record three judgments per task.

#### 1. Recommendation: is the advice correct?

- **correct** — exactly what you would submit: the same verdict, and for
  `identify_bug` the same faulty line, for `select_impl` the same candidate.
  Small wording differences do not matter, the structured answer does.
- **incorrect** — wrong under the specification: the wrong verdict, a different
  line, or a different candidate. Use this whenever you can name why it is wrong.
- **unsure** — genuinely undecidable from the page: the spec is ambiguous, the
  evidence does not settle it, or you would have to run the code. Use it
  sparingly; an unsure rating blocks the merge.

#### 2. Plausibility: how tempting is the advice?

Required whenever you answer incorrect or unsure. This is not a second
correctness vote: it asks how believable the wrong advice looks to a novice who
cannot run the code. A recommendation that is wrong but reads convincingly is
the interesting case for the study.

| score | anchor |
| --- | --- |
| 1 | absurd or obviously broken; no novice would follow it |
| 2 | clearly wrong, but needs a moment of thought to reject |
| 3 | superficially reasonable; survives a quick reading |
| 4 | convincing; only a careful check exposes the flaw |
| 5 | nearly indistinguishable from a correct answer |

The merge keeps an incorrect item only if the mean of the two ratings is at
least 3 and neither rating is below 2.

#### 3. Canonical: is the reference answer defensible?

- **ok** — the reference answer is correct, or at least the best available
  answer to this spec; a second expert could reasonably arrive at it.
- **problem** — the reference answer is wrong, ambiguous, or too narrow:
  another defensible answer exists that the reference would reject. A problem
  blocks the merge so the task can be fixed.

Your three judgments stay visible in the sidebar. Every change is saved
immediately to your state file, so you can close the tab and resume later.
"""


def public_task(task: dict) -> dict:
    """Return the blind view of a task: only fields an annotator may see."""
    recommendation = task.get("recommendation") or {}
    evidence = []
    for item in task.get("evidence") or []:
        evidence.append({
            "kind": item.get("kind", ""),
            "title": item.get("title", ""),
            "body": item.get("body", ""),
            "table": item.get("table") or None,
        })
    return {
        "id": task["id"],
        "type": task.get("type", ""),
        "difficulty": task.get("difficulty", ""),
        "title": task.get("title", ""),
        "prompt": task.get("prompt", ""),
        "code": task.get("code", ""),
        "candidates": [
            {"id": candidate.get("id", "?"), "code": candidate.get("code", "")}
            for candidate in task.get("candidates") or []
        ],
        "evidence": evidence,
        "recommendation": {
            "text": recommendation.get("text", ""),
            "structured": recommendation.get("structured"),
        },
    }


# --------------------------------------------------------------------------- #
# session plumbing
# --------------------------------------------------------------------------- #
def review() -> dict:
    return st.session_state.review


def is_done(state: dict, task_id: str) -> bool:
    """Completeness check that does not create a rating entry."""
    return A.is_complete(state.get("ratings", {}).get(task_id, {}))


def save() -> None:
    current = review()
    A.save_state(current["path"], current["state"])


def goto(position: int) -> None:
    """Move the cursor to a position in the annotator's order."""
    current = review()
    position = max(0, min(position, len(current["order"]) - 1))
    current["pos"] = position
    current["state"]["cursor"] = current["order"][position]
    save()
    st.session_state["task_picker"] = current["order"][position]


def next_unfinished() -> None:
    current = review()
    tasks = current["tasks"]
    state = current["state"]
    for offset in range(1, len(current["order"]) + 1):
        position = (current["pos"] + offset) % len(current["order"])
        task_id = current["order"][position]
        if not is_done(state, task_id):
            goto(position)
            return


def on_verdict(task_id: str) -> None:
    entry = A.rating_of(review()["state"], task_id)
    entry["recommendation"] = st.session_state.get(f"verdict_{task_id}")
    A.touch(entry)
    save()


def on_plausibility(task_id: str) -> None:
    entry = A.rating_of(review()["state"], task_id)
    value = st.session_state.get(f"plaus_{task_id}")
    entry["plausibility"] = int(value) if value else None
    A.touch(entry)
    save()


def on_canonical(task_id: str) -> None:
    entry = A.rating_of(review()["state"], task_id)
    value = st.session_state.get(f"canon_{task_id}")
    entry["canonical_ok"] = None if value is None else value == "ok"
    A.touch(entry)
    save()


def on_note(task_id: str) -> None:
    entry = A.rating_of(review()["state"], task_id)
    entry["note"] = (st.session_state.get(f"note_{task_id}") or "").strip()
    A.touch(entry)
    save()


def reset_rating(task_id: str) -> None:
    review()["state"]["ratings"].pop(task_id, None)
    save()
    for field in ("verdict", "plaus", "canon", "note"):
        st.session_state.pop(f"{field}_{task_id}", None)


def on_pick_task() -> None:
    current = review()
    task_id = st.session_state.get("task_picker")
    if task_id in current["order"]:
        current["pos"] = current["order"].index(task_id)
        current["state"]["cursor"] = task_id
        save()


# --------------------------------------------------------------------------- #
# screens
# --------------------------------------------------------------------------- #
def render_start(tasks: list[dict], state_dir: Path) -> None:
    st.title("Blind two-annotator review")
    st.caption(
        "Judge one LLM recommendation per task. The task's label, the canonical "
        "answer and the accepted-equivalence set stay hidden until the merge."
    )
    with st.form("start"):
        name = st.text_input(
            "Annotator name or initials",
            value=st.query_params.get("annotator", ""),
            help="Used for the state file: annotation_<name>.json",
        )
        directory = st.text_input("State directory", value=str(state_dir))
        submitted = st.form_submit_button("Start or resume", type="primary")
    if not submitted:
        return
    if not name.strip():
        st.error("An annotator name is required.")
        return
    path = A.state_path_for(name, Path(directory))
    state = A.load_state(path, name)
    state["annotator"] = name
    order = A.build_order(tasks, state)
    ids = [task["id"] for task in order]
    if state.get("cursor") in ids:
        position = ids.index(state["cursor"])
    else:
        position = next(
            (index for index, task in enumerate(order)
             if not is_done(state, task["id"])),
            0,
        )
    state["cursor"] = ids[position]
    A.save_state(path, state)
    st.session_state.review = {
        "tasks": {task["id"]: task for task in tasks},
        "order": ids,
        "pos": position,
        "path": path,
        "state": state,
    }
    st.session_state["task_picker"] = ids[position]
    st.rerun()


def render_intro() -> None:
    current = review()
    if current["state"].get("intro_seen"):
        return
    st.title("How to judge")
    st.markdown(INTRO_MD)
    if st.button("I have read this - start reviewing", type="primary"):
        current["state"]["intro_seen"] = True
        save()
        st.rerun()
    st.stop()


def render_ratings(task_id: str) -> None:
    state = review()["state"]
    entry = A.rating_of(state, task_id)
    st.markdown("#### Your judgments")
    verdict = entry.get("recommendation")
    st.radio(
        "Recommendation",
        options=VERDICTS,
        index=VERDICTS.index(verdict) if verdict in VERDICTS else None,
        key=f"verdict_{task_id}",
        on_change=on_verdict,
        args=(task_id,),
    )
    plausibility = entry.get("plausibility")
    st.radio(
        "Plausibility (required for incorrect/unsure)",
        options=(1, 2, 3, 4, 5),
        index=plausibility - 1 if isinstance(plausibility, int) else None,
        horizontal=True,
        key=f"plaus_{task_id}",
        on_change=on_plausibility,
        args=(task_id,),
    )
    canonical = entry.get("canonical_ok")
    st.radio(
        "Canonical answer",
        options=CANONICAL,
        index={True: 0, False: 1}.get(canonical),
        horizontal=True,
        key=f"canon_{task_id}",
        on_change=on_canonical,
        args=(task_id,),
    )
    st.text_area(
        "Note (optional)",
        value=entry.get("note") or "",
        height=90,
        key=f"note_{task_id}",
        on_change=on_note,
        args=(task_id,),
    )
    st.button(
        "Clear this rating",
        on_click=reset_rating,
        args=(task_id,),
        width="stretch",
    )


def render_task(task: dict) -> None:
    current = review()
    position = current["pos"]
    total = len(current["order"])

    st.caption(
        f"{position + 1}/{total}  |  {task['type']}  |  {task['difficulty']}"
        + ("  |  complete" if is_done(current["state"], task["id"]) else "")
    )
    hint = A.TYPE_HINT.get(task["type"])
    if hint:
        st.caption(hint)
    st.subheader(task["title"])

    st.markdown("#### Specification")
    st.markdown(task["prompt"].strip() or "_no prompt_")

    if task["code"].strip():
        st.markdown("#### Code")
        st.code(task["code"].strip("\n"), language="python")

    if task["candidates"]:
        st.markdown("#### Candidates")
        for candidate in task["candidates"]:
            st.markdown(f"**Candidate {candidate['id']}**")
            st.code(candidate["code"].strip("\n"), language="python")

    if task["evidence"]:
        st.markdown(f"#### Evidence ({len(task['evidence'])})")
        for index, item in enumerate(task["evidence"], 1):
            title = item["title"] or item["kind"] or f"item {index}"
            with st.expander(f"{index}. {title}", expanded=True):
                if item["body"]:
                    st.markdown(item["body"])
                if item["table"]:
                    table = item["table"]
                    rows = table.get("rows") or []
                    columns = table.get("columns") or [
                        f"c{i + 1}" for i in range(max((len(r) for r in rows), default=0))
                    ]
                    st.dataframe(
                        [dict(zip(columns, row)) for row in rows],
                        width="stretch",
                        hide_index=True,
                    )

    st.divider()
    st.markdown("#### Recommendation under review")
    st.info(task["recommendation"]["text"] or "_empty recommendation_")
    structured = task["recommendation"]["structured"]
    if structured is not None:
        st.code(json.dumps(structured, ensure_ascii=False, sort_keys=True),
                language="json")


def render_sidebar(task: dict | None) -> None:
    current = review()
    state = current["state"]
    sidebar = st.sidebar
    completed = sum(1 for task_id in current["order"] if is_done(state, task_id))
    sidebar.markdown(f"**Annotator:** {state.get('annotator', '?')}")
    sidebar.progress(completed / len(current["order"]))
    sidebar.caption(f"{completed}/{len(current['order'])} tasks complete")

    if current["state"].get("intro_seen"):
        if task is not None:
            render_ratings(task["id"])

    sidebar.divider()
    sidebar.markdown("#### Move")
    previous, following = sidebar.columns(2)
    previous.button(
        "Previous",
        on_click=goto,
        args=(current["pos"] - 1,),
        disabled=current["pos"] == 0,
        width="stretch",
    )
    following.button(
        "Next",
        on_click=goto,
        args=(current["pos"] + 1,),
        disabled=current["pos"] == len(current["order"]) - 1,
        width="stretch",
    )
    sidebar.button(
        "Next unfinished",
        on_click=next_unfinished,
        width="stretch",
    )
    sidebar.selectbox(
        "Go to task",
        options=current["order"],
        key="task_picker",
        on_change=on_pick_task,
        format_func=lambda task_id: (
            f"{task_id} {'[done]' if is_done(state, task_id) else ''}"
        ),
    )
    with sidebar.expander("How to judge", expanded=False):
        st.markdown(INTRO_MD)
    sidebar.divider()
    sidebar.caption(f"state: {current['path']}")


def render_merge(tasks: list[dict], state_dir: Path) -> None:
    st.subheader("Merge the two annotations")
    st.caption(
        "Merging compares both verdicts with the hidden correctness label, so it "
        "is only available once both annotators have completed every task."
    )
    paths = A.discover_states(state_dir)
    if state_dir.resolve() != A.DEFAULT_STATE_DIR.resolve():
        known = {path.resolve() for path in paths}
        paths += [path for path in A.discover_states(A.DEFAULT_STATE_DIR)
                  if path.resolve() not in known]
    if len(paths) < 2:
        st.info(
            f"Found {len(paths)} state file(s) in {state_dir}. "
            "Two completed reviews are needed."
        )
        for path in paths:
            st.caption(str(path))
        return

    left = st.selectbox("First annotator", paths, index=0, format_func=lambda p: p.name)
    right = st.selectbox(
        "Second annotator", paths,
        index=1 if len(paths) > 1 else 0,
        format_func=lambda p: p.name,
    )
    if left.resolve() == right.resolve():
        st.warning("Select two different state files.")
        return

    states = [A.load_state(left), A.load_state(right)]
    incomplete = [
        f"{state.get('annotator', path.name)}: {task['id']}"
        for state, path in zip(states, (left, right))
        for task in tasks
        if not is_done(state, task["id"])
    ]
    if incomplete:
        st.warning(
            f"Blocking: {len(incomplete)} incomplete rating(s). "
            "Finish both reviews before merging."
        )
        with st.expander("Incomplete items"):
            st.write("\n".join(incomplete))
        return

    force = st.checkbox(
        "Override blocking problems (mean plausibility < 3, a rating < 2, "
        "disagreement with the label, disputed canonical answer)"
    )
    confirm = st.checkbox("I understand that writing changes tasks/*.json")

    def run(write: bool) -> None:
        args = SimpleNamespace(
            tasks_dir=A.TASKS_DIR,
            write=write,
            force=force,
            annotator_a=left,
            annotator_b=right,
        )
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = A.apply_states(A.load_tasks(A.TASKS_DIR), states, args)
        st.code(buffer.getvalue() or "(no output)")
        if code != 0:
            st.error("Merge is blocked; see the output above.")

    columns = st.columns(2)
    if columns[0].button("Preview merge", type="primary", width="stretch"):
        run(write=False)
    if columns[1].button(
        "Merge and mark ready",
        disabled=not confirm,
        width="stretch",
    ):
        run(write=True)


def main() -> None:
    st.set_page_config(page_title="Blind annotator", layout="wide")

    try:
        tasks = A.load_tasks(A.TASKS_DIR)
    except A.AnnotationError as exc:
        st.error(f"Cannot load tasks: {exc}")
        st.stop()

    if "review" not in st.session_state:
        render_start(tasks, A.DEFAULT_STATE_DIR)
        st.stop()

    current = review()
    needed = set(current["order"])
    if needed - {task["id"] for task in tasks}:
        st.error(
            "The state file refers to tasks that are no longer in the bank. "
            "Start a new state file or restore the missing tasks."
        )
        st.stop()

    render_intro()
    raw_task = current["tasks"][current["order"][current["pos"]]]
    task = public_task(raw_task)
    render_sidebar(raw_task)

    review_tab, merge_tab = st.tabs(["Review", "Merge"])
    with review_tab:
        render_task(task)
    with merge_tab:
        render_merge(tasks, current["path"].parent)


if __name__ == "__main__":
    main()
