# Evidence Bundle: recommendation-provenance-fix

## Summary
- Overall status: PASS
- Last updated: 2026-11-27
- Commit with implementation: `c89f7d3` ("Separate perturbed recommendations from genuine model errors")

## Acceptance criteria evidence

### AC1 — provenance separated in task data
- Status: PASS
- Proof:
  - `pilot/benchmark/tasks/T05.json`, `T13.json`, `T16.json`, `T18.json` carry
    `recommendation.source = "perturbed_model"` and `flags.model_seeded = true`.
  - All other 14 task files carry `recommendation.source = "model"` and
    `flags.model_seeded = false`.
  - Machine check (`.agent/.../raw/test-unit.txt`, `.agent/.../raw/lint.txt`):
    `perturbed == {T05,T13,T16,T18}`, `seeded == {T05,T13,T16,T18}`,
    no unexpected `source` values.
- Gaps: none. No task files were modified for this criterion because the data
  already satisfied it; the criterion was verified, not enforced.

### AC2 — T08 prompt mismatch documented
- Status: PASS
- Proof:
  - `pilot/benchmark/mbpp/perturbations.json` → `_provenance_issues.T08`
    (`type: prompt_mismatch`, description of the missing `2 * B[i - 1]`,
    `action: recollected`, resolution text).
  - `pilot/benchmark/docs/building.md` → paragraph **T08 provenance issue**.
  - `llm_recommendations_report.md` → section 11.2 with the two code snippets.
- Gaps: none.

### AC3 — docs/building.md separates genuine vs perturbed, mentions T08
- Status: PASS
- Proof:
  - **Provenance separation** paragraph names the five genuine errors
    (T04, T06, T07, T09, T11) and the four perturbations (T05, T13, T16, T18)
    with their `source` values.
  - **T08 provenance issue** and **Replacement attempt** paragraphs present.
  - Machine check in `.agent/.../raw/lint.txt`.
- Gaps: none.

### AC4 — report updated with provenance section
- Status: PASS
- Proof:
  - `llm_recommendations_report.md` section 11 with 11.1 (table of the nine
    incorrect recommendations, five genuine vs four perturbed), 11.2 (T08),
    11.3 (replacement attempt), 11.4 (sensitivity analysis).
- Gaps: none.

### AC5 — perturbations.json corrected
- Status: PASS
- Proof:
  - T05 rationale now states that all fifteen samples chose line 4 and that the
    answer was moved to the adjacent statement; the false "guarded body" claim
    is gone.
  - `_provenance_issues.T08` added (see AC2).
  - Machine check in `.agent/.../raw/lint.txt`.
- Gaps: none.

### AC6 — replacement attempt performed and documented
- Status: PASS
- Proof:
  - `pilot/benchmark/mbpp/resample_attempt.py` reuses the original prompt
    builder, endpoint caller, parser and correctness check, but writes to
    `recommendations_extra.jsonl`, leaving the frozen archive untouched.
  - Both `Qwen3-8B-Q8_0.gguf` copies (server `/mnt/raid/llm-cache/...` and local
    `/media/data/models/...`) hash to
    `408b955510e196121c1c375201744783b5c9a43c7956d73fc78df54c66e883d6`,
    identical to the archive `model_hash` — same frozen snapshot.
  - Collection run (`.agent/.../raw/resample.txt`, 135 samples):
    T05/T13/T16/T18 × 30 samples at temperature 1.0 → **120/120 correct**;
    T08 × 15 samples at temperature 0.7 against the current code → **15/15
    COMPLIANT** (canonical).
  - Documented in `docs/building.md` (**Replacement attempt**, **T08 provenance
    issue**) and `llm_recommendations_report.md` 11.2/11.3.
- Gaps: replacement of the four perturbations is impossible within this task
  pool; documented explicitly rather than silently dropped.

### AC7 — sensitivity analysis documented
- Status: PASS
- Proof:
  - `llm_recommendations_report.md` 11.4 excludes T05, T13, T16, T18 and states
    that T08 is included after re-collection.
  - `docs/building.md` states the same exclusion in the perturbation paragraph.
- Gaps: none.

### AC8 — changes committed
- Status: PASS
- Proof:
  - `c89f7d3 Separate perturbed recommendations from genuine model errors`
    contains the docs, perturbations, script and extra archive.
  - The evidence bundle and proof-loop scaffolding are committed separately.
- Gaps: none.

## Constraints
- `pilot/benchmark/mbpp/recommendations_raw.jsonl` unmodified:
  `git status --porcelain` returns no entry for it (0 lines).
- 9 correct / 9 incorrect balance in `recommendations_selection.json` untouched
  (file not modified).
- No task file content changed.

## Commands run
- `python3 -m compileall -q pilot/benchmark/mbpp` → OK (`raw/build.txt`)
- all task JSON + perturbations + extra archive parse (`raw/build.txt`)
- provenance/consistency check → all PASS (`raw/lint.txt`, `raw/test-unit.txt`)
- `python3 -m pilot.app.seed --check-only` → exit 1,
  `BenchmarkError: No ready tasks found in the benchmark`
  (`raw/test-integration.txt`) — pre-existing state: every task file has
  `status: "draft"` because the two-annotator review has not run. Independent of
  this change: no task file is modified by the commit.
- extra sampling run, 135 samples (`raw/resample.txt`)

## Raw artifacts
- .agent/tasks/recommendation-provenance-fix/raw/build.txt
- .agent/tasks/recommendation-provenance-fix/raw/test-unit.txt
- .agent/tasks/recommendation-provenance-fix/raw/test-integration.txt
- .agent/tasks/recommendation-provenance-fix/raw/lint.txt
- .agent/tasks/recommendation-provenance-fix/raw/resample.txt

## Known gaps
- The benchmark cannot pass `seed --check-only` until tasks are promoted from
  `draft` to `ready` by the two-annotator review; that is out of scope here.
- Perturbations T05, T13, T16, T18 remain synthetic distractors; they are now
  labelled as such and excluded from the main analysis.
