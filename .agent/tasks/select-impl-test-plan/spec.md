# Spec: select_impl evidence as a result-free test plan

## Freeze notes

Follow-up to `select-impl-evidence-rebuild` (done, commit 08a1e04). The author
decided the execution table is the wrong evidence type for `select_impl`: a
table of return values still hands the participant work the machine should
not do for them. Replace it with a **test plan** — declared calls with their
expected values, no actual per-candidate results. The participant must run
each candidate mentally against the plan to use it.

## Decisions (author)

- Evidence kind `test_plan`: calls + expected values only; no table, no
  actual values, no pass/fail cells.
- The plan lists exactly the existing `display` calls, so the established
  survivor semantics carry over: perfect mental simulation of the plan still
  leaves >=2 candidates passing and eliminates >=1.

## Acceptance criteria

- AC1 `build_tasks.py`: the `select_impl` evidence block is
  `kind: test_plan`, `table: null`, body contains every display call and its
  expected value and no candidate return values. Build guards are unchanged
  in meaning (canonical passes the plan; >=2 survivors; >=1 eliminated), and
  the ValueError texts no longer call it a table.
- AC2 All six select_impl tasks (T13, T15..T19) are rebuilt with test-plan
  evidence; no execution table remains in `pilot/benchmark/tasks/`.
- AC3 Rebuild is safe: `python3 pilot/benchmark/mbpp/build_tasks.py` exits 0,
  and the splice restores `recommendation`, `annotations`, `flags` from git
  HEAD for every task; canonical answers unchanged for all 18 tasks.
- AC4 Renderers work without change: both the annotator app and
  `public_evidence` pass `kind/title/body/table` through, and a `null` table
  renders nothing extra. (Static check; pytest is broken environment-wide.)
- AC5 Docs list the new kind: `schema.md`, `pilot/docs/benchmark-spec.md`,
  the building.md display-call paragraph now describes a test plan, and the
  task-audit.md M4 update blockquote says test plan.

## Out of scope

- identify_bug/check_spec evidence; annotator re-review itself; selection.json
  display_survivors semantics (still correct: survivors of the plan).
