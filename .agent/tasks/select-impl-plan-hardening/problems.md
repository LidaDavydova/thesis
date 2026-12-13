# Problems and deviations

## 1. G6 cannot be a build-time guard (spec AC2 deviation)

The spec asked `build_one` to enforce G1, G2, G5 **and** G6. `build_one` writes a
placeholder recommendation; the real recommendation is attached later by
`collect_recommendations.py` from the archived model samples. A builder-side G6
would therefore always test a placeholder.

Resolution: the builder enforces G1, G2, G5 (`ValueError` naming the task);
`validate_plans.py` enforces all four, including G6, on the built artifacts, and
recomputes the plan independently of the builder so a stale `tasks/*.json` or
`selection.json` fails as `stale`.

## 2. `collect_recommendations.py` was not idempotent

`build_tasks.py --write` resets the recommendations, so the offline re-selection
has to run afterwards. Re-running it appended the provenance sentence to
`annotations.notes` a second time in all 18 tasks. Fixed in
`collect_recommendations.py` by stripping both appended sentences before adding
the current one. Verified: two consecutive full rebuilds produce identical
`sha256sum` for every task file, `design.json` and `selection.json`.

## 3. The re-selection needs its provenance flags

`collect_recommendations.py --select-only` defaults to `--model Qwen3-8B-Q8_0.gguf`
and no hash, which rewrote `recommendation.model`/`model_hash` on all 18 tasks.
The frozen bank is reproduced only with
`--select-only --include-extra --allow-perturbation --model qwen3-8b-q8_0
--model-hash 408b955510e196121c1c375201744783b5c9a43c7956d73fc78df54c66e883d6`.
Recorded in `pilot/benchmark/docs/building.md` so the rebuild cannot silently
lose model provenance.

## 4. T13 fails G6 for a structural reason — ACCEPTED, task kept as built

Decision (Lidia, 2026-12-13): no distractor replacement; T13 stays exactly as
built. Recorded, not fixed.

Distractor A (`str_part + int_part`) differs from the specification exactly on
mixed-type calls; every mixed-type call also fails C (`sorted(mixed_list)` raises
`TypeError` on a mixed list) and D (drops the strings). A single-type call
eliminates at most D. So any plan that eliminates the wrong recommendation A
leaves only the canonical candidate, i.e. becomes decisive.

A distractor replacement (T13's C, the `sorted(mixed_list)` variant, with one
that survives a single-type call and fails a mixed-type call) would fix it; it
changes task content and was declined, so the exception is permanent.
`validate_plans.py` lists T13 in `EXPECTED_EXCEPTIONS` and fails if the listed
guard ever starts to pass, so the exception cannot survive an unrecorded change.
Consequence for analysis: on T13 the evidence cannot falsify the recommendation.

## 5. Two candidate guards rejected by feasibility, demoted to metrics

Measured over the whole call pool (scoring tests + declared display calls,
`probe_display.json`):

- "no single call may leave fewer than three candidates standing" — satisfiable for
  T19 only; the distractors of the other tasks fail many calls at once, so any
  informative call thins the field to a pair.
- "every call eliminates at least one candidate and no two calls eliminate the same
  set" — holds for T15, T18, T19. For T16 the only separating family is `x == 1`
  (C agrees with the specification there), and for T17 every call with
  `arr[0] == min` eliminates `{C, D}` identically while any other call decides the
  answer. Enforcing the guard would force a decisive plan or rewritten distractors.

Both are recorded per task as `decorative_calls`, `duplicate_kill_calls` and
`single_call_min_survivors`.

## 6. Outcomes of the fresh verification pass (2026-12-13)

Fixed in that round: the missing negative test for G6 (now: G6 fails on T13 only,
and a deliberate T18 `correct` mislabel trips it); `docs/schema.md` kind enum
without `execution_table` and a stale `T01.json ... T18.json` range;
`task-audit.md` §6 keeping the T13 evidence row open and saying the fix list still
applies, which read as an expected rewrite of today's T13 evidence - the row
belongs to the removed hand-authored bank, where T13 was `check_spec`;
`collect_recommendations.py` crashing on a `null` `annotations.notes`.

Kept deliberately: the G5 `==` substring test (see `evidence.md`), the per-task
`load_pool()` reload in `validate_plans.py`, and the validator's one-column
`guards` display.

The verifier had no shell in its environment, so its command-level evidence for
checks 1-4 and 6 was `BLOCKED`; those runs are recorded in `evidence.md` from this
session, where shell works.

## 7. Verification tooling

`pytest` fails environment-wide (pre-existing, unrelated to this change), so AC2
is a plain script (`test_guards.py`) and AC6 a static check. Nothing in this task
added a dependency.
