<!-- repo-task-proof-loop:start -->
## Repo task proof loop

For substantial features, refactors, and bug fixes, use the repo-task-proof-loop workflow.

Required artifact path:
- Keep all task artifacts in `.agent/tasks/<TASK_ID>/` inside this repository.

Required sequence:
1. Freeze `.agent/tasks/<TASK_ID>/spec.md` before implementation.
2. Implement against explicit acceptance criteria (`AC1`, `AC2`, ...).
3. Create `evidence.md`, `evidence.json`, and raw artifacts.
4. Run a fresh verification pass against the current codebase and rerun checks.
5. If verification is not `PASS`, write `problems.md`, apply the smallest safe fix, and reverify.

Hard rules:
- Do not claim completion unless every acceptance criterion is `PASS`.
- Verifiers judge current code and current command results, not prior chat claims.
- Fixers should make the smallest defensible diff.
- For broad Codex tasks, bounded fan-out is allowed only after `init`, only when the user has explicitly asked for delegation or parallel agent work, and only when task shape warrants it: use bounded `explorer` children before or after spec freeze, use bounded `worker` children only after the spec is frozen, keep the task tree shallow, keep evidence ownership with one builder, and keep verdict ownership with one fresh verifier.
- This root `AGENTS.md` block is the repo-wide Codex baseline. More-specific nested `AGENTS.override.md` or `AGENTS.md` files still take precedence for their directory trees.
- Keep this block lean. If the workflow needs more Codex guidance, prefer nested `AGENTS.md` / `AGENTS.override.md` files or configured fallback guide docs instead of expanding this root block indefinitely.
<!-- repo-task-proof-loop:end -->

## Thesis project

Lidia authors this thesis. The topic choices, the analysis and the wording are
hers. Treat an unrequested edit as damage: read, inspect and report freely, and
change a file only after she asks for that specific change. Reply in Russian;
keep thesis prose, code, comments and commits in English.

### Document map

- `proposal-v4.tex` — current proposal: thin main file (preamble, title,
  schedule of sections) with `\input` of `proposal-v4/section1..6.tex`.
- `thesis-v2.tex` — current thesis: thin main file with `\include` of
  `thesis-v2/abstract.tex` and `thesis-v2/chapter1..3.tex`
  (Introduction, Literature Review, Methodology).
- `thesis-v1.tex` — earlier self-contained thesis draft, history only.
- Everything else at the root (`proposal.tex`, `proposal-short.tex`,
  `proposal-v1..v3.tex`, `thesis.tex` with `chapters/*.tex`) — earlier drafts
  and the upstream Overleaf template. History to read, not to edit.
- A new draft is a new `-vN` file; earlier versions stay intact.
- `references.bib` is the only bibliography. `references/` holds the source PDFs
  and, for most papers, a `.txt` extract.
- `pilot/` — the pilot study package. `pilot/README.md` documents the pipeline
  and commands; `pilot/docs/` holds the protocol, specs and checklist.

### Build

```bash
latexmk -pdf proposal-v4.tex   # likewise for thesis-v1.tex
```

Biblatex/IEEE on biber — bibtex fails. Build artefacts are ignored by git, so a
PDF older than the `.tex` says the edit is not in the build yet.

### Sources

Every `\cite` names a key that exists in `references.bib`, and says what that
paper actually claims. Check the matching `references/<name>.txt` before
attributing a result; when it is missing, describe the idea uncited or name the
source that is needed.

### Git

The parent repo is the only history of `pilot/`. The nested `pilot/.git` was an
older diverged copy that kept reporting clean work as dirty; it was removed on
2026-12-16.

Commit hashes written before 2026-12-23 do not resolve. Both repositories were
rewritten that day so the reviewer codes `r1` and `r2` reach the first annotation
pass, and a rewrite changes every hash below the first edited commit. Treat older
hashes in notes, evidence files and commit messages as labels, not addresses, and
never cite one in text that has to stay readable later.

The pilot-package repository `LidaDavydova/thesis_pilot_study` holds the `pilot/`
contents at its root. It is a distribution copy for annotators, not a second place
to work: sync it by committing the current `pilot/` contents on top of its `main`,
and never push the whole thesis into it.

Stage explicit paths. `pilot/data/` (participant data, generated reports) stays
out of git; annotator state such as `pilot/benchmark/mbpp/review_state.json` is
tracked deliberately — blind task ratings, no participant data.

## Literature review

The literature review runs on the lit-review pipeline. The full workflow is
`.claude/skills/lit-review/SKILL.md` (skill id `lit-review`); read it before any
work in `lit/`. It is separate from the thesis bibliography: `lit/references.bib`
holds verified review entries, the root `references.bib` stays as the document's
own until the chapter merges.

- Read `lit/topic.md` before any literature task. If it still has placeholders,
  fill it with Lidia first: research questions, chapter section map, topic codes.
- Never read a PDF directly. Convert it first, with page markers, then read the
  Markdown: `uv run .claude/skills/lit-review/scripts/convert_pdf.py
  lit/pdfs/<file>.pdf` writes `lit/converted/<file>.md` with `<!-- page N -->`
  before each page. Read a converted paper about three pages at a time, appending
  findings with their page numbers to `lit/summaries/<key>.notes.md`.
- Every finding and quote in a summary carries a page number. Before a summary is
  done, run
  `uv run .claude/skills/lit-review/scripts/check_numbers.py lit/summaries/<key>.md lit/converted/<file>.md`,
  fix or justify every number it flags, and log each in
  `lit/insights/verification.md`.
- No BibTeX entry without checking it through paper-search MCP
  (`search_crossref`, `get_crossref_paper_by_doi`). An empty MCP answer usually
  means a CrossRef rate limit, not a missing paper: retry, then
  `curl -s https://api.crossref.org/works/<DOI>`. Never copy metadata from a PDF
  title page.
- No insight claim reaches the thesis without a row in
  `lit/insights/verification.md`; run
  `uv run .claude/skills/lit-review/scripts/check_insight.py lit/insights/<file>.md`
  first and fix or justify every flag.
- Update `lit/status.md` in the same turn as the work it records. Papers that
  cannot be downloaded go to the top of `lit/download.md` in the same turn.
- Drafts in `work/` are Lidia's to rewrite. Do not present generated paragraphs
  as final text. Summary and insight files are English, plain academic prose.
