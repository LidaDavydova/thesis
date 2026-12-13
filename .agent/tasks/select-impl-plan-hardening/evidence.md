# Evidence: tighten non-decisiveness of `select_impl` evidence

Verified 2026-12-11 against the working tree at `HEAD` = `08a1e04` + this change.
`pytest` is broken environment-wide (pre-existing), so every check below is a
plain script or a static inspection; nothing here relies on the test runner.

| AC | Check | Result |
|---|---|---|
| AC1 | `python3 validate_plans.py` (G5 = no `Expected:` line, no `==`, printed call == `call_of(test)`) and a direct scan of the six bodies | PASS — `Expected:`/`==` present in 0 of 6 bodies |
| AC2 | `PYTHONPATH=pilot/benchmark/mbpp python3 .agent/tasks/select-impl-plan-hardening/test_guards.py` | PASS — G1, G2 (decisive), G2 (uninformative), G5 each raise a `ValueError` naming the task; exit 0. G6 is checked by `validate_plans.py`, not the builder — see `problems.md` |
| AC3 | `python3 validate_plans.py` in `pilot/benchmark/mbpp` | PASS with one documented exception — table below; exit 0 |
| AC4 | `schema.json` kind enum + `jsonschema` validation of all 18 tasks; docs diff | PASS — enum `["test","trace","spec_case","execution_table","test_plan"]`, `18 tasks OK`; `docs/schema.md`, `docs/building.md`, `pilot/docs/benchmark-spec.md`, `benchmark/task-audit.md` updated |
| AC5 | full offline rebuild twice, `sha256sum` of `tasks/*.json`, `design.json`, `selection.json` | PASS — hashes identical; `git diff` touches only `evidence[0].title`/`body` of T13,T15-T19 (2 lines each), the other 12 task files are unmodified; `review_state.json` untouched |
| AC6 | `annotator_app.py:328-346` and `pilot/app/benchmark.py:135-150` render `kind/title/body/table` as before; no new evidence field; `"Expected"` appears 0 times in `annotator_app.py`, `app/benchmark.py`, `review.py` | PASS |

## Guard state after the change (`python3 validate_plans.py`)

```
task  diff   rec ok  guards           metrics
T13   low    A   False G6               {'survivors': ['A','B','C'], 'decorative_calls': 1, 'duplicate_kill_calls': 0, 'single_call_min_survivors': 3}
T15   low    A   True  G1,G2,G5,G6      {'survivors': ['A','B'], 'decorative_calls': 0, 'duplicate_kill_calls': 0, 'single_call_min_survivors': 2}
T16   medium A   False G1,G2,G5,G6      {'survivors': ['C','D'], 'decorative_calls': 0, 'duplicate_kill_calls': 1, 'single_call_min_survivors': 2}
T17   low    B   True  G1,G2,G5,G6      {'survivors': ['A','B'], 'decorative_calls': 0, 'duplicate_kill_calls': 1, 'single_call_min_survivors': 2}
T18   high   A   False G1,G2,G5,G6      {'survivors': ['B','C'], 'decorative_calls': 0, 'duplicate_kill_calls': 0, 'single_call_min_survivors': 2}
T19   low    D   True  G1,G2,G5,G6      {'survivors': ['C','D'], 'decorative_calls': 0, 'duplicate_kill_calls': 0, 'single_call_min_survivors': 3}
all guards hold (documented exceptions reported as `known`)
```

`G1,G2,G5,G6` in the `guards` column means those guards hold; `G6` alone means
only G6 fails and it is the documented T13 exception (`known`, exit 0).

## What the participant sees now

Before (T16):

```
These tests check the specification. No candidate has been run
for you: work out which candidates pass every test.

Test 1: multiply_int(0, 0)
Expected: 0
Test 2: multiply_int(0, 2)
Expected: 0
```

After (T16):

```
The specification decides these calls, not the candidates.
For each call work out what the specification requires, then
check every candidate against all of them: a candidate is
acceptable only if it satisfies every call. None of them has
been run for you.

Test 1: multiply_int(1, 4)
Test 2: multiply_int(1, 5)
```

The old T16 plan had a decorative call (`y == 0` eliminates nobody) and never
caught the wrong recommendation A. The new plan keeps C and D standing (the
answer stays open) and eliminates A, the recommended-but-wrong candidate.

## Fresh verification pass (2026-12-13)

A fresh read-only verifier re-checked AC1-AC6 against the tree after `d8be48b`.
Its environment had **no shell tool**, so its commands 1-4 and the jsonschema and
git runs were `BLOCKED` there; those are the runs recorded above (builder check
exit 0, `validate_plans.py` exit 0, `test_guards.py` exit 0, `18 tasks | invalid
none`). Its static reconstruction of the candidate x call matrices matched
`selection.json` for all six tasks, including the non-obvious ones (T15 B passes
because `or` equals `and` when `a == b`; T18 B `return mid` passes both calls).

Findings accepted and fixed in this round:

- `test_guards.py` had no negative case for G6, which AC2 asks for. Added: G6
  must fail on T13 and on no other task, and a deliberate mislabel of T18
  (`correct: true` while its recommendation A is eliminated) must trip G6. All
  eight new lines pass, exit 0.
- `pilot/benchmark/docs/schema.md` documented the kind enum without
  `execution_table`, and the opening line still pointed at `T01.json ... T18.json`
  (the bank is `T01`-`T13`, `T15`-`T19`).
- `pilot/benchmark/task-audit.md` §6 kept the T13 evidence row open and said the
  fix list "still applies", which read as an expected T13 evidence rewrite. Closed
  with the clarification that the row belongs to the removed hand-authored bank
  (there T13 was `check_spec`), not to today's `select_impl` T13.
- `collect_recommendations.py` would raise `AttributeError` on a task whose
  `annotations.notes` is explicitly `null` (the schema allows it); `.get` does not
  save a `None` value. Now `( … or "" )`.

Accepted as they are, with reasons:

- G5 rejects any body line containing `==`, so a display call with `==` inside an
  argument would be refused. No display call does, and the failure is a loud
  build-time `ValueError`; loosening the test would only weaken a leak guard.
- `validate_plans.py` reloads `mbpp.jsonl` per task (six reads, sub-second).
- The validator's `guards` column lists held guards (`G1,G2,G5,G6`) or the single
  failed one (`G6`); explained here and in the table above rather than in code.

## Files

- `pilot/benchmark/mbpp/build_tasks.py` — plan body without values, guards G1/G2/G5,
  metrics in `selection.json`, new T16 display calls.
- `pilot/benchmark/mbpp/validate_plans.py` — new: re-checks G1/G2/G5, adds G6, reports
  metrics, fails on a stale artifact.
- `pilot/benchmark/mbpp/collect_recommendations.py` — idempotent notes provenance
  line, and no crash on an explicitly `null` `annotations.notes`.
- `pilot/benchmark/schema.json` — `test_plan` added to the evidence-kind enum.
- docs: `pilot/benchmark/docs/schema.md`, `pilot/benchmark/docs/building.md`,
  `pilot/docs/benchmark-spec.md`, `pilot/benchmark/task-audit.md`.
- `.agent/tasks/select-impl-plan-hardening/` — `audit_display.py/.json` (the original
  candidate x call matrix), `probe_display.py/.json` (guard feasibility over the call
  pool), `test_guards.py` (negative tests), `spec.md`, `problems.md`.
