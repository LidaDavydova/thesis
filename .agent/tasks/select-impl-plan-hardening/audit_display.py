"""Audit the select_impl evidence: candidate x display-call pass matrix.

Read-only.  Reports, for every select_impl task, what the test plan can and
cannot eliminate, so the non-decisiveness guards can be frozen against facts:

* survivors        - candidates passing every display call
* per-call pass    - how many candidates a single call leaves standing
* unique kills     - candidates a call eliminates that no other call eliminates
* recommendation   - whether the evidence can catch a wrong recommendation

Usage: python3 audit_display.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]
                      / "pilot" / "benchmark" / "mbpp"))
import build_tasks  # noqa: E402


def main() -> int:
    pool = build_tasks.load_pool()
    designs = [d for d in build_tasks.TASKS_DESIGN if d["type"] == "select_impl"]
    report = []
    for design in designs:
        task = json.loads((build_tasks.TASKS / f"{design['id']}.json").read_text())
        display = [test.strip() for test in design["display"]]
        setup = pool[design["mbpp_id"]].get("test_setup_code", "")
        codes = [candidate["code"] for candidate in task["candidates"]]
        labels = [candidate["id"] for candidate in task["candidates"]]
        matrix = [
            [build_tasks.run_tests(code, [test], setup)[0]["passed"] for test in display]
            for code in codes
        ]
        survivors = [label for label, row in zip(labels, matrix) if all(row)]
        pass_counts = [sum(row[index] for row in matrix) for index in range(len(display))]
        eliminated = {
            index: [label for label, row in zip(labels, matrix) if not row[index]]
            for index in range(len(display))
        }
        unique = {
            index: [
                label for label in eliminated[index]
                if all(label in eliminated[other] for other in eliminated if other != index) is False
            ]
            for index in eliminated
        }
        canonical = task["canonical"]["candidate"]
        recommended = task["recommendation"].get("candidate")
        rec_kind = task["recommendation"].get("kind")
        body = task["evidence"][0]["body"]
        canonical_code = next(
            candidate["code"] for candidate in task["candidates"]
            if candidate["id"] == canonical
        )
        expected_leaks = [
            str(build_tasks.format_value(result["expected"]))
            for result in build_tasks.run_tests(canonical_code, display, setup)
            if str(build_tasks.format_value(result["expected"])) in body
        ]
        report.append({
            "id": design["id"],
            "difficulty": task["difficulty"],
            "calls": len(display),
            "matrix": {label: row for label, row in zip(labels, matrix)},
            "survivors": survivors,
            "per_call_pass": pass_counts,
            "per_call_eliminate": {str(k): v for k, v in eliminated.items()},
            "per_call_unique_kill": {str(k): v for k, v in unique.items()},
            "canonical": canonical,
            "recommended": recommended,
            "recommendation_kind": rec_kind,
            "recommendation_correct": recommended == canonical,
            "recommendation_survives": recommended in survivors,
            "expected_values_in_body": expected_leaks,
        })
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
