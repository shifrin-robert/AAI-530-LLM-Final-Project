"""Build the reference-answer check sheet: the 50 labelled cases, for a person to verify.

    python -m evaluation.make_reference_sheet               # build or refresh the sheet
    python -m evaluation.make_reference_sheet --set-flags   # then set the flags from the sheet

What it covers:
* The 40 benchmark cases (evaluation/test_cases.json) and the 10 generalization cases
  (evaluation/generalization/cases.json). Claude Code wrote their reference answers. A test checks
  that every required fact appears on its expected page of the PDFs. No person has yet checked
  that each reference answer is right, complete and fair.
* For each case the sheet shows the question, the expected answer and what the scorer requires,
  with four blank columns for the person who checks it.

Rebuilding the sheet rewrites the case columns from the case files and keeps every entry already
made. `--set-flags` sets `reference_verified_by_human` to true for each case the sheet records as
checked and holding, and to false for every other case. It edits only those flags.
tests/test_reference_sheet.py checks that the flags and the sheet agree.
See docs/HUMAN_REVIEW_GUIDE.md.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

from evaluation import review_records
from evaluation.make_review_sheet import HERE, REVIEW_DIR, expected_pages, question_text

SHEET = REVIEW_DIR / "reference_answer_check.csv"
CASE_FILES = {
    "benchmark": HERE / "test_cases.json",
    "generalization": HERE / "generalization" / "cases.json",
}
CASE_COLUMNS = [
    "Set",
    "Test ID",
    "Category",
    "Task",
    "Question",
    "Expected answer",
    "Accepted response status",
    "Must contain",
    "Must not contain",
    "Accepted conflict type",
    "Expected source pages",
    "Case notes",
]
HOLDS = "Reference holds (yes/no)"
PROBLEM = "Problem found"
CHECKED_BY = "Checked by"
CHECK_DATE = "Check date"
CHECK_COLUMNS = [HOLDS, PROBLEM, CHECKED_BY, CHECK_DATE]
COLUMNS = [*CASE_COLUMNS, *CHECK_COLUMNS]
ROW_KEY = ("Set", "Test ID")
_FLAG = re.compile(r'"reference_verified_by_human":\s*(true|false)')


def load_cases(path: Path) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))["cases"]


def _words(values: list[str]) -> str:
    return " or ".join(v.replace("_", " ") for v in values)


def _must_contain(expected: dict) -> str:
    if "items" in expected:  # extraction: every listed item must be found
        return "; ".join(
            f"{kind.replace('_', ' ')}: {', '.join(values)}"
            for kind, values in expected["items"].items()
        )
    # a list of groups: every group must match, and any alternative in a group counts
    return "; ".join(" or ".join(group) for group in expected.get("required_facts", []))


def _must_not_contain(expected: dict) -> str:
    entries = [f'"{phrase}"' for phrase in expected.get("forbidden_phrases", [])]
    entries += [f"a citation of source {s}" for s in expected.get("forbidden_source_ids", [])]
    return "; ".join(entries)


def _conflict(expected: dict) -> str:
    text = _words(expected.get("conflict_nature", []))
    if expected.get("fee_change_not_contradiction"):
        text = "; ".join(filter(None, [text, "the fee change must not be called a contradiction"]))
    return text


def build_rows(existing: list[dict] | None = None) -> list[dict]:
    rows = []
    for set_name, path in CASE_FILES.items():
        for case in load_cases(path):
            expected = case["expected"]
            row = {
                "Set": set_name,
                "Test ID": case["id"],
                "Category": case["category"],
                "Task": case["task"],
                "Question": question_text(case),
                "Expected answer": case["criteria"],
                "Accepted response status": _words(expected.get("status", [])),
                "Must contain": _must_contain(expected),
                "Must not contain": _must_not_contain(expected),
                "Accepted conflict type": _conflict(expected),
                "Expected source pages": expected_pages(case),
                "Case notes": case["notes"],
            }
            row.update({column: "" for column in CHECK_COLUMNS})
            rows.append(row)
    return review_records.keep_entries(rows, existing or [], CHECK_COLUMNS, ROW_KEY)


def check_problems(row: dict, today: date | None = None) -> list[str]:
    """What is missing or wrong in one row's check. Empty if complete or not started."""
    holds, problem, checker, day = ((row.get(c) or "").strip() for c in CHECK_COLUMNS)
    if not any((holds, problem, checker, day)):
        return []
    problems = []
    if holds.lower() not in ("yes", "no"):
        problems.append(f"{HOLDS}: yes or no")
    if holds.lower() == "no" and not problem:
        problems.append(f"{PROBLEM}: say what is wrong")
    if not checker:
        problems.append(f"{CHECKED_BY}: the checker's name")
    date_issue = review_records.date_problem(day, today)
    if date_issue:
        problems.append(f"{CHECK_DATE}: {date_issue}")
    return [f"{row.get('Set')} {row.get('Test ID')}: {p}" for p in problems]


def holding(rows: list[dict]) -> set[tuple[str, str]]:
    """(set, test ID) of every case the sheet records as checked and holding."""
    return {(row["Set"], row["Test ID"]) for row in rows if row[HOLDS].strip().lower() == "yes"}


def _shown(path: Path) -> str:
    root = HERE.parent
    return path.relative_to(root).as_posix() if path.is_relative_to(root) else str(path)


def flag_problems(rows: list[dict]) -> list[str]:
    """Cases whose `reference_verified_by_human` flag disagrees with the sheet."""
    verified = holding(rows)
    return [
        f"{set_name} {case['id']}: reference_verified_by_human should be "
        f"{str((set_name, case['id']) in verified).lower()} in {_shown(path)}"
        for set_name, path in CASE_FILES.items()
        for case in load_cases(path)
        if case["reference_verified_by_human"] is not ((set_name, case["id"]) in verified)
    ]


def _with_flags(path: Path, set_name: str, verified: set[tuple[str, str]]) -> tuple[str, list[str]]:
    """A case file's text with its flags set from `verified`, and the cases whose flag changed.

    Only the flags' text changes, so the file keeps its layout and line endings. Raises ValueError
    if a flag can't be found or anything else would change.
    """
    with path.open(encoding="utf-8", newline="") as handle:
        text = handle.read()
    wanted = json.loads(text)
    changed = []
    for case in wanted["cases"]:
        flag = (set_name, case["id"]) in verified
        if case["reference_verified_by_human"] is flag:
            continue
        match = _FLAG.search(text, text.index(f'"id": "{case["id"]}"'))
        if match is None:
            raise ValueError(f"no reference_verified_by_human flag after {case['id']}")
        text = text[: match.start(1)] + str(flag).lower() + text[match.end(1) :]
        case["reference_verified_by_human"] = flag
        changed.append(f"{set_name} {case['id']}: {str(flag).lower()}")
    if json.loads(text) != wanted:
        raise ValueError(f"editing {path.name} would change more than the flags")
    return text, changed


def set_flags(rows: list[dict]) -> list[str]:
    """Make the case files' `reference_verified_by_human` flags match the sheet.

    Every file is edited and checked before any is written, so if one check fails, no file
    changes. Returns the cases whose flag changed.
    """
    verified = holding(rows)
    edits = {path: _with_flags(path, name, verified) for name, path in CASE_FILES.items()}
    for path, (text, changed) in edits.items():
        if changed:
            with path.open("w", encoding="utf-8", newline="") as handle:
                handle.write(text)
    return [entry for _, changed in edits.values() for entry in changed]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the reference-answer check sheet.")
    parser.add_argument(
        "--set-flags",
        action="store_true",
        help="set reference_verified_by_human in the case files from the sheet",
    )
    args = parser.parse_args(argv)
    existing = review_records.read(SHEET) if SHEET.is_file() else []
    try:
        rows = build_rows(existing)
    except ValueError as error:
        print(f"Not written, to avoid losing entries in {SHEET}: {error}", file=sys.stderr)
        return 1
    review_records.write(SHEET, COLUMNS, rows)
    kept = sum(review_records.has_entries(row, CHECK_COLUMNS) for row in rows)
    print(f"Wrote {SHEET} ({len(rows)} cases; entries kept for {kept})")
    problems = [p for row in rows for p in check_problems(row)]
    if problems:
        print("Complete or correct these entries:", *problems, sep="\n  ")
        return 1
    if args.set_flags:
        try:
            changed = set_flags(rows)
        except ValueError as error:
            print(f"No flag changed: {error}", file=sys.stderr)
            return 1
        print(f"Flags changed: {len(changed)}", *changed, sep="\n  ")
    for problem in flag_problems(rows):
        print(problem)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
