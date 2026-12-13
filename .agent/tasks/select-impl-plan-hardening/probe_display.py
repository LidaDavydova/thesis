"""Feasibility probe for tightened select_impl display-call guards.

Two guard profiles:

strict   G1 + G2 + G3 + G4 + G6   (G3: one call may not thin below three)
target   G1 + G2 +     G4 + G6   (what the builder will enforce)

G1 canonical survives every call.
G2 2 <= survivors <= len(labels) - 1.
G3 no single call may leave fewer than three candidates standing.
G4 every call eliminates >= 1 candidate and no two calls eliminate the same set
   (no decorative call, no duplicated work -> the conjunction is required).
G6 a wrong recommendation is eliminated by the plan; a correct one survives.

Search space per task: the MBPP scoring tests plus the declared display calls.
Reports the first failing guard when a profile is not satisfiable.  Read-only.
"""

import itertools
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]
                      / "pilot" / "benchmark" / "mbpp"))
import build_tasks  # noqa: E402

PROFILES = {"strict": ("G1", "G2", "G3", "G4", "G6"),
            "target": ("G1", "G2", "G4", "G6")}


def check(calls, matrix, labels, canonical, recommendation, correct, profile, column):
    """Return None if the call set satisfies the profile, else the guard name.

    ``column`` maps a call to its column in ``matrix`` (the full call pool).
    """
    survivors = [label for label in labels
                 if all(matrix[label][column[call]] for call in calls)]
    if canonical not in survivors:
        return "G1"
    if not (2 <= len(survivors) <= len(labels) - 1):
        return "G2"
    kills = {call: {label for label in labels if not matrix[label][column[call]]}
             for call in calls}
    if profile == "strict" and any(len(kills[call]) > 1 for call in calls):
        return "G3"
    if any(not kills[call] for call in calls):
        return "G4"
    for first, second in itertools.combinations(calls, 2):
        if kills[first] == kills[second]:
            return "G4"
    if correct and recommendation not in survivors:
        return "G6"
    if not correct and recommendation in survivors:
        return "G6"
    return None


def main() -> int:
    pool = build_tasks.load_pool()
    designs = [d for d in build_tasks.TASKS_DESIGN if d["type"] == "select_impl"]
    report = {}
    for design in designs:
        task = json.loads((build_tasks.TASKS / f"{design['id']}.json").read_text())
        row = pool[design["mbpp_id"]]
        setup = row.get("test_setup_code", "")
        declared = [test.strip() for test in design.get("display", [])]
        calls_pool = list(dict.fromkeys(
            [test.strip() for test in row["test_list"]] + declared))
        codes = {c["id"]: c["code"] for c in task["candidates"]}
        labels = sorted(codes)
        matrix = {label: [result["passed"]
                          for result in build_tasks.run_tests(codes[label], calls_pool, setup)]
                  for label in labels}
        column = {call: i for i, call in enumerate(calls_pool)}
        canonical = task["canonical"]["candidate"]
        recommendation = task["recommendation"]["structured"]["candidate"]
        correct = task["recommendation"]["correct"]

        # current plan, evaluated guard by guard
        current = [call for call in declared if call in calls_pool]
        current_state = {}
        for profile in PROFILES:
            current_state[profile] = check(current, matrix, labels, canonical,
                                           recommendation, correct, profile, column) or "ok"

        candidates_for_profile = {}
        best_reason = {}
        for profile, guards in PROFILES.items():
            found = None
            for size in (2, 3):
                for calls in itertools.combinations(calls_pool, size):
                    reason = check(list(calls), matrix, labels, canonical,
                                   recommendation, correct, profile, column)
                    if reason is None:
                        found = {"calls": list(calls), "size": size,
                                 "survivors": [label for label in labels
                                               if all(matrix[label][column[call]]
                                                      for call in calls)]}
                        break
                    best_reason.setdefault(reason, 0)
                    best_reason[reason] += 1
                if found:
                    break
            candidates_for_profile[profile] = found
        report[design["id"]] = {
            "difficulty": task["difficulty"],
            "calls_pool_size": len(calls_pool),
            "canonical": canonical,
            "recommendation": {"candidate": recommendation, "correct": correct},
            "current_guards": current_state,
            "feasible_strict": candidates_for_profile["strict"],
            "feasible_target": candidates_for_profile["target"],
            "strict_blockers": best_reason.get("G3"),
        }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
