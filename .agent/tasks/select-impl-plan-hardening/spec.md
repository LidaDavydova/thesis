# Spec: tighten non-decisiveness of `select_impl` evidence

Task id: `select-impl-plan-hardening`. Frozen 2026-12-11 before implementation.
Owner: Lidia. Baseline HEAD: `08a1e04`. Kanban card `cmxj6wu8a8vg6`.

## Problem

Lidia's complaint: the `select_impl` evidence is "too light — you can just run the
test in your head".  The audit (`.agent/tasks/select-impl-plan-hardening/audit_display.py`,
output `audit_display.json`) shows the complaint is real, and locates it precisely.

Current plan body per task (`Expected:` values removed from the calls):

| task | diff | canonical | rec (source) | call 1 kills | call 2 kills | survivors | verdict |
|---|---|---|---|---|---|---|---|
| T13 | low | B | A (perturbed, wrong) | D | — nobody | A,B,C | **decorative call** |
| T15 | low | A | A (correct) | D | C,D | A,B | ok, one call alone leaves the pair |
| T16 | medium | D | A (perturbed, wrong) | — nobody | B,C | A,D | **decorative call**, A never caught |
| T17 | low | B | B (correct) | C,D | C,D | A,B | **duplicate calls** (one call = the whole answer) |
| T18 | high | C | A (perturbed, wrong) | D | A,D | B,C | ok |
| T19 | low | D | D (correct) | A | B | C,D | ok, conjunctive |

Second, worse defect: every plan prints the **expected value** of each call
(`Expected: 5`).  The participant therefore never needs the specification at all —
verification degenerates into tracing candidate code against given numbers.  All six
plans leak both values (`expected_values_in_body` in the audit).

## Why the fix is not "make the evidence opaque"

Recorded in `lit/summaries/` with page numbers (see `lit/insights/verification.md` V23-V27):

- Vasconcelos2022 p. 7 (Prediction 2) and p. 18 (H2a): harder-to-understand evidence
  **increases** overreliance.  Prose-constraint, invariant and "hard-to-simulate" evidence
  formats are predicted to hurt.
- Chen2023 p. 14: concrete (example-based) evidence reaches complementary performance,
  abstract feature-based evidence does not.
- Chen2023 p. 8: the fix for naive use is to pick evidence whose naive reading fails, not
  to hide the content — the same property the builder calls `display_survivors >= 2`.
- Zhang2024Verify pp. 7-8: the lever is instance difficulty; evidence cannot buy competence.

Decision: keep the evidence format concrete (`test_plan`), stop handing out the answers,
and repair the defective display-call sets.

## Guards

Hard, enforced by `build_one` with a `ValueError` naming the task id:

- **G1** canonical passes every display call (existing).
- **G2** `2 <= survivors <= len(labels) - 1`: the plan neither decides the answer nor
  eliminates nobody (existing).
- **G5** the plan never states an expected value: the body contains no `Expected:` line and
  no `==`; each printed call equals `call_of(test)`.  (A value-substring check is useless:
  `Expected: 3` occurs inside the call text `sum(3, 3)`.)
- **G6** the evidence can catch a wrong recommendation: when `recommendation.correct` is
  false the recommended candidate must be eliminated by the plan; when true it must survive.

Recorded metrics, not guards (`selection.json` per task): `display_matrix`,
`decorative_calls`, `duplicate_kill_calls`, `single_call_min_survivors`.

Rejected as hard guards, with evidence (probe `probe_display.py`):

- **G3** "no single call may leave fewer than three candidates standing" — satisfiable for
  T19 only; every other task's distractors fail many calls at once, so any call that kills
  one kills several.  Kept as `single_call_min_survivors`.
- **G4** "every call eliminates at least one candidate and no two calls eliminate the same
  set" — holds for T15, T18, T19.  For T16 and T17 the *only* non-decisive call sets have
  identical kill sets (see feasibility notes), so enforcing G4 would force either a
  decisive plan or a rewritten distractor, which is outside this task.  Kept as
  `decorative_calls` / `duplicate_kill_calls`.

## Feasibility notes (probe output)

- T16: `multiply_int(1, y)` is the only input family that separates the distractors —
  candidate C (`recurse(y-1) + 1`) equals the canonical result when `x == 1`, A and B do
  not.  Two such calls give survivors `{C, D}` and eliminate the wrong recommendation A.
- T17: A (`maxEle - arr[0]`) is correct whenever `arr[0]` is the minimum; C and D are off
  by one on every input.  A call with `arr[0]` not the minimum eliminates A, C and D at
  once, i.e. decides the answer; only `arr[0] == min` calls keep two survivors.
- T13: **structurally impossible.**  A (`str + int`) fails exactly the mixed-type calls, and
  every mixed-type call also fails C (`sorted(mixed_list)` raises `TypeError`) and D
  (drops the strings); single-type calls eliminate at most D.  So every call set is either
  decorative or decisive.  T13 needs a new distractor, which changes task content and is
  therefore not done here — see `problems.md`.

## Acceptance criteria

- **AC1** For all six `select_impl` tasks the plan body lists the display calls with no
  expected value: no line starts with `Expected:`, no line contains `==`, and each printed
  call equals `call_of` of the underlying assert.
- **AC2** `build_one` enforces G1, G2, G5, G6 and raises a `ValueError` naming the task on
  violation; a unit-level check demonstrates each guard fires (negative test with a
  deliberately decisive / value-leaking / rec-hiding plan).
- **AC3** T15, T16, T17, T18, T19 satisfy G1, G2, G5, G6 with the rebuilt plans; the rebuilt
  `selection.json` records `display_matrix`, `decorative_calls`, `duplicate_kill_calls`,
  `single_call_min_survivors` per task.  T13's status is reported, not silently passed.
- **AC4** `schema.json` evidence-kind enum contains `test_plan` (currently missing while all
  six tasks use it); `docs/schema.md` documents the enum and the no-expected-value rule,
  `docs/building.md` documents the guards and the metrics.
- **AC5** Rebuild is minimal and deterministic: `python3 build_tasks.py` twice produces
  identical `tasks/*.json`; per task the only changed field is `evidence[0].body` (plus the
  new `display_calls` for the repaired tasks); `canonical`, `recommendation`, `candidates`,
  `prompt`, `response_schema`, `annotations`, `difficulty` are byte-identical to the
  baseline; `review_state.json` untouched.
- **AC6** Both renderers still show the plan unchanged in structure: `annotator_app.py` and
  `pilot/app/benchmark.py` pass `kind/title/body/table` through and need no new field
  (static check, pytest is broken environment-wide — pre-existing).

## Out of scope

- Replacing a distractor in T13 (task content; needs Lidia's decision).
- Re-measuring instance difficulty (Zhang2024Verify p. 4 precedent) — separate task.
- Chapter 2 prose.
