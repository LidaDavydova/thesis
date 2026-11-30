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

Installed workflow agents:
- `.codex/agents/task-spec-freezer.toml`
- `.codex/agents/task-builder.toml`
- `.codex/agents/task-verifier.toml`
- `.codex/agents/task-fixer.toml`
<!-- repo-task-proof-loop:end -->

## Thesis project

Lidia authors this thesis. The topic choices, the analysis and the wording are
hers. Treat an unrequested edit as damage: read, inspect and report freely, and
change a file only after she asks for that specific change. Reply in Russian;
keep thesis prose, code, comments and commits in English.

### Document map

- `proposal-v4.tex` — current proposal.
- `thesis-v1.tex` — current thesis body, self-contained (front matter,
  Introduction, Literature Review).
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

Two histories overlap on `pilot/`: the parent repo tracks those files, and
`pilot/.git` is an older copy that has diverged. The parent repo carries the
current work — check both (`git status`, `git -C pilot status`) and commit there;
the same file is often dirty in both.

Stage explicit paths. `pilot/data/` (participant data, generated reports) stays
out of git; annotator state such as `pilot/benchmark/mbpp/review_state.json` is
tracked deliberately — blind task ratings, no participant data.
