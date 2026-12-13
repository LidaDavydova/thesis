# Spec: non-decisive select_impl evidence

## Context
Audit finding M4 (`pilot/benchmark/task-audit.md`): every `select_impl`
execution table showed the scoring-suite return values, so exactly one
candidate agreed with the specification on every shown call — the table alone
determined the canonical answer. The pilot's verification-effort contrast
would have measured answer-key compliance.

## Decision
The evidence table renders only declared `display` calls, never the scoring
suite. `build_tasks.py` validates each set at build time.

## Acceptance criteria
- AC1 `build_tasks.py` accepts a `display` list per `select_impl` design entry
  and fails the build unless: the canonical candidate passes every display
  call; at least one distractor passes all of them (table cannot decide); at
  least one distractor fails at least one (table stays informative); at least
  two display calls are declared.
- AC2 All six `select_impl` tasks (T13, T15–T19) declare display calls and the
  rebuilt tables narrow the field to 2 candidates (T15–T19) or 3 (T13).
- AC3 `python3 build_tasks.py` (check mode) succeeds; canonical answers are
  unchanged for all 18 tasks.
- AC4 Regenerated task files preserve the collected `recommendation`,
  `annotations` and `flags` objects byte-for-byte; for non-`select_impl` tasks
  nothing but formatting may change, and their `evidence` is unchanged.
- AC5 `decisiveness: partial` on the tables is now accurate: for every rebuilt
  table at least one distractor row equals the canonical row (expected values
  equal canonical outputs by construction) and at least one distractor row
  differs.

## Out of scope
- Re-scoring `identify_bug` line-level decisiveness (still open in M4).
- Reviewer re-ratings: blind ratings recorded against the old tables are
  stale by design; the two-annotator review completes after this change.
