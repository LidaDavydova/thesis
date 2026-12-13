#!/usr/bin/env python3
"""Negative tests: each build guard must reject a broken plan.

pytest is broken environment-wide (pre-existing), so this is a plain script:
python3 test_guards.py
"""

import copy
import sys
from pathlib import Path

import build_tasks as bt

POOL = bt.load_pool()
DESIGNS = {design["id"]: design for design in bt.TASKS_DESIGN}


def build(design_id: str, mutate) -> str:
    design = copy.deepcopy(DESIGNS[design_id])
    mutate(design)
    try:
        bt.build_one(design, POOL)
    except ValueError as error:
        return str(error)
    raise AssertionError(f"{design_id}: expected the builder to reject the plan")


CASES = [
    # G1: a call the canonical candidate fails.
    ("T18", lambda d: d.__setitem__("display", ["assert first([1,2,3],4,3) == 5"]),
     "canonical candidate fails a display call"),
    # G2 decisive: one candidate left standing.
    ("T19", lambda d: d.__setitem__("display", ["assert find_lucas(2) == 3", "assert find_lucas(3) == 4"]),
     "decide the answer"),
    # G2 uninformative: nobody eliminated.
    ("T13", lambda d: d.__setitem__("display", ["assert sort_mixed_list([3, 1, 2]) == [1, 2, 3]"]),
     "eliminate no candidate"),
]

failures = 0
for design_id, mutate, needle in CASES:
    message = build(design_id, mutate)
    ok = needle in message
    failures += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {design_id}: {message}")

# G5: the body must not state a value, even if a future edit reintroduces one.
original = bt.evidence_for


def leaking(kind, results, candidate_results=None, trace=None):
    evidence = original(kind, results, candidate_results, trace)
    if kind == "select_impl":
        evidence[0]["body"] += "\nExpected: 0"
    return evidence


bt.evidence_for = leaking
try:
    message = build("T15", lambda d: None)
    ok = "states an expected value" in message
except AssertionError:
    message, ok = "the builder accepted a value-leaking plan", False
finally:
    bt.evidence_for = original
failures += not ok
print(f"{'ok  ' if ok else 'FAIL'} G5: {message}")

# G6 is not a builder guard (the builder writes a placeholder recommendation); it
# lives in validate_plans.check over the built artifacts.  Two directions here:
# the committed bank, and one deliberate mislabel proving the predicate is live.
import json as _json  # noqa: E402

import validate_plans as vp  # noqa: E402

HERE = Path(vp.__file__).resolve().parent
METAS = {meta["id"]: meta for meta in _json.loads((HERE / "selection.json").read_text())["tasks"]}
expected_fails = {"T13": {"G6"}}  # the accepted exception, see EXPECTED_EXCEPTIONS
for task_id, design in DESIGNS.items():
    if design["type"] != "select_impl":
        continue
    task = _json.loads((HERE.parent / "tasks" / f"{task_id}.json").read_text())
    fails = vp.check(task, design, METAS[task_id])[0]
    ok = set(fails) == expected_fails.get(task_id, set())
    failures += not ok
    print(f"{'ok  ' if ok else 'FAIL'} G6 on the bank, {task_id}: {fails or 'no guard fails'}")

# Deliberate mislabel: T18 recommends A and A is eliminated, so claiming the
# recommendation is correct must trip G6.
t18 = _json.loads((HERE.parent / "tasks" / "T18.json").read_text())
t18["recommendation"]["correct"] = True
fails = vp.check(t18, DESIGNS["T18"], METAS["T18"])[0]
ok = "G6" in fails
failures += not ok
print(f"{'ok  ' if ok else 'FAIL'} G6 mislabel: {fails}")

sys.exit(1 if failures else 0)
