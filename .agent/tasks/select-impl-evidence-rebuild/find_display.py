#!/usr/bin/env python3
"""Find display-call subsets for the select_impl tasks.

For each task, candidates are rebuilt exactly as build_tasks.build_one does.
Display calls are asserts whose expected value is the canonical candidate's
output.  A subset is good when the canonical candidate plus one or two
distractors pass all of its calls (so the table cannot decide) while at least
one distractor fails one of them (so the table stays informative).
"""
import sys, itertools, json
sys.path.insert(0, "/home/hedg/Documents/thesis_template/pilot/benchmark/mbpp")
import build_tasks as B

pool = B.load_pool()

POOLS = {
    37: [  # T13 sort_mixed_list
        "sort_mixed_list(['b', 'a', 'a'])",
        "sort_mixed_list([3, 1, 2])",
        "sort_mixed_list(['z'])",
        "sort_mixed_list([5])",
        "sort_mixed_list(['q', 'p'])",
        "sort_mixed_list([9, 4, 7])",
    ],
    126: [  # T15 sum
        "sum(2, 2)", "sum(3, 3)", "sum(4, 4)", "sum(6, 6)", "sum(8, 8)", "sum(10, 10)",
    ],
    127: [  # T16 multiply_int
        "multiply_int(0, 0)", "multiply_int(0, 1)", "multiply_int(0, 2)",
        "multiply_int(0, 3)", "multiply_int(0, 4)", "multiply_int(0, 5)",
        "multiply_int(0, 6)", "multiply_int(0, 7)",
    ],
    145: [  # T17 max_Abs_Diff
        "max_Abs_Diff((1, 5, 3, 2), 4)",
        "max_Abs_Diff((2, 7, 4), 3)",
        "max_Abs_Diff((0, 4, 9, 1), 4)",
        "max_Abs_Diff((1, 2), 2)",
        "max_Abs_Diff((3, 3, 5, 1), 4)",
    ],
    195: [  # T18 first
        "first([1, 2, 3, 4, 5, 6, 6], 6, 6)",
        "first([1, 1, 1, 2, 3], 1, 5)",
        "first([1, 2, 3], 1, 3)",
        "first([1, 2, 3], 4, 3)",
        "first([1, 1, 2], 1, 3)",
        "first([2, 2, 2, 2], 2, 4)",
        "first([1, 2, 3], 2, 3)",
    ],
    389: [  # T19 find_lucas
        "find_lucas(0)", "find_lucas(1)", "find_lucas(2)", "find_lucas(3)", "find_lucas(4)",
    ],
}

by_id = {d["id"]: d for d in B.TASKS_DESIGN}
report = {}
for task_id, design in by_id.items():
    if design["type"] != "select_impl":
        continue
    row = pool[design["mbpp_id"]]
    original = B.normalize(row["code"])
    if design.get("rename"):
        original = B.apply_rename(original, design["rename"])
    base = B.apply_mutation(original, design.get("base_mutation"))
    sources = [base]
    for src, repl, occ in design["variants"]:
        sources.append(B.apply_mutation(base, (src, repl, occ)))
    ordered = sources[:]
    correct = ordered.pop(0)
    ordered.insert(design["correct_position"] - 1, correct)
    labels = ["A", "B", "C", "D"]
    setup = row.get("test_setup_code", "")
    # scoring suite to identify the canonical candidate
    tests = list(row.get("test_list", [])) + list(design.get("extra_tests", []))
    tests = list(dict.fromkeys(tests))
    scoring = {l: B.run_tests(s, tests, setup) for l, s in zip(labels, ordered)}
    canonical = [l for l, o in scoring.items() if all(t["passed"] for t in o)]
    assert len(canonical) == 1, (task_id, canonical)
    canon = canonical[0]

    # evaluate the call pool: expected value = canonical output
    calls = []
    for expr in POOLS[design["mbpp_id"]]:
        results = {l: B.run_tests(s, [f"assert {expr} == __EXP__"], setup) for l, s in zip(labels, ordered)}
        # first pass: get canonical actual to use as expected
        canon_actual = results[canon][0]["actual"]
        if str(canon_actual).startswith("<") or not results[canon][0]["passed"] and not isinstance(canon_actual, str):
            pass
        # rerun with the expected value substituted
        call = f"assert {expr} == {canon_actual}" if not str(canon_actual).startswith("<") else None
        if call is None:
            continue
        results = {l: B.run_tests(s, [call], setup) for l, s in zip(labels, ordered)}
        if not results[canon][0]["passed"]:
            # canonical disagrees with its own output (e.g. non-deterministic repr)
            continue
        outcome = {l: results[l][0]["passed"] for l in labels}
        calls.append((call, outcome))

    best = None
    for size in (2, 3):
        for combo in itertools.combinations(range(len(calls)), size):
            surv = [l for l in labels if all(calls[i][1][l] for i in combo)]
            if canon in surv and 2 <= len(surv) < len(labels):
                score = (len(surv), size)
                if best is None or score < best[0]:
                    best = (score, combo, surv)
        if best and best[0][0] == 2:
            break
    print(f"--- {task_id} (canonical {canon}) ---")
    if best is None:
        print("  NO SUBSET FOUND; per-call outcomes:")
        for call, outcome in calls:
            print("   ", call, outcome)
        continue
    _, combo, surv = best
    for i in combo:
        print("  ", calls[i][0], "  outcomes:", calls[i][1])
    print("   survivors:", surv)
    report[task_id] = [calls[i][0] for i in combo]

print(json.dumps(report, indent=2))
