# Evidence: non-decisive select_impl evidence

## Commands run

1. `python3 build_tasks.py` (check mode) — success; all 18 canonical answers
   unchanged; per-task line shows one passing candidate per `select_impl`.
2. `python3 build_tasks.py --write` followed by a splice of the previous
   `recommendation`, `annotations` and `flags` objects (snapshot taken from
   `git show HEAD:pilot/benchmark/tasks/*.json`).
3. Validator (inline): compared every task file against HEAD — only
   `select_impl` `evidence` blocks changed; for all tasks `canonical`,
   `recommendation`, `annotations`, `flags`, `candidates`, `prompt`, `code`,
   `difficulty`, `type` are equal to HEAD. For each rebuilt table, computed the
   set of candidates whose row equals the canonical row (expected values are
   canonical outputs by construction, so row-equality equals
   spec-agreement on the shown calls). Result: `VERIFY PASS`.
   Machine-readable output: `evidence.json`.
4. `find_display.py` (this directory) records the search that selected the
   display calls: candidate rebuild identical to the builder, call pools per
   task, subset search requiring canonical + ≥1 distractor agreement and ≥1
   elimination.

## Result table (from selection.json + validator)

| task | canonical | scoring-suite passing | display-call survivors | eliminated by table |
|---|---|---|---|---|
| T13 | B | B | A, B, C | D |
| T15 | A | A | A, B | C, D |
| T16 | D | D | A, D | B, C |
| T17 | B | B | A, B | C, D |
| T18 | C | C | B, C | A, D |
| T19 | D | D | C, D | A, B |

## AC status
- AC1 PASS — enforced in `build_one` (ValueError branches) and
  `validate_design` (minimum two display calls).
- AC2 PASS — see result table; `display_survivors` in `selection.json`.
- AC3 PASS — check mode exits 0; canonical answers unchanged (validator).
- AC4 PASS — validator compares all guarded fields against HEAD.
- AC5 PASS — validator: `agrees_with_canonical_row` ≥ 2 and non-empty
  `eliminated` for all six tasks.

## Unverified
- `pilot/tests/test_annotator_app.py` could not run: the environment pytest is
  broken (`ModuleNotFoundError: _pytest.scope` from the anyio plugin) —
  pre-existing, unrelated to this change. The annotator app only renders the
  `evidence` blocks, which keep their existing schema.
- Blind two-annotator ratings recorded against the old tables are stale by
  design (see spec Out of scope).

## Verification pass (fresh session)
A fresh reviewer session verified AC1/AC2/AC5 statically and recomputed every
table cell by hand from the candidate code: no defects, no mismatches; its
sandbox could not run shell commands, so it left AC3/AC4 unverified. Both
were then rerun in the main session: `python3 pilot/benchmark/mbpp/build_tasks.py`
exit 0, and the full HEAD field-by-field comparison plus the table guard
(≥2 canonical-equal rows, ≥1 differing) printed `HEAD-COMPARE + TABLE-GUARD:
PASS`. Overall: all ACs PASS.
