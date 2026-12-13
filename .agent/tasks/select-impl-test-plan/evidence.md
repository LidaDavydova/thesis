# Evidence: select_impl test-plan evidence

## Commands

| Check | Command | Result |
| --- | --- | --- |
| AC3 build | `python3 pilot/benchmark/mbpp/build_tasks.py` (then `--write`) | exit 0; builder guards (plan non-decisive, informative) enforced at build |
| AC2/AC3 splice+integrity | fresh-script comparison vs `git show HEAD:...` for T01-T19 (no T14) | `VERIFY: PASS` — recommendation/annotations/flags/canonical/prompt/code identical; only select_impl evidence differs |
| AC2 no tables | `grep -l execution_table pilot/benchmark/tasks/*.json` | `none` |
| AC1/AC2 content | same script | all six select_impl blocks are `kind: test_plan`, `table: null`, body has calls + `Expected:` lines, no candidate letters |
| AC4 renderers | read `annotator_app.py:328-346`, `pilot/app/benchmark.py:135-150` | pass `kind/title/body/table` through; `table: null` is falsy and renders nothing; no code change needed (AC4 static) |
| AC5 docs | greps after edits | schema.md, benchmark-spec.md (kind table + observations paragraph), building.md, task-audit.md M4 blockquote all describe the test plan |

## Example (T18, high difficulty)

```
These tests check the specification. No candidate has been run
for you: work out which candidates pass every test.

Test 1: first([1, 2, 3, 4, 5, 6, 6], 6, 6)
Expected: 5
Test 2: first([1, 1, 1, 2, 3], 1, 5)
Expected: 0
```

Survivors of this plan (builder-enforced, recorded in `selection.json`
`display_survivors`): T13 A,B,C; T15 A,B; T16 A,D; T17 A,B; T18 B,C; T19 C,D.
The plan therefore cannot single out the canonical candidate even under
perfect mental simulation; eliminating a survivor requires noticing the plan
is only two of the scoring tests.

## Notes

- HEAD baseline for the splice: 08a1e04 (contains the collected
  recommendations/annotations/flags).
- `.agent/` is gitignored; spec/evidence stay local by repo convention.
- pytest still broken environment-wide (pre-existing); AC4 checked statically.
- Consequence unchanged from the previous rebuild: the six select_impl tasks
  need the blind two-annotator pass again.
