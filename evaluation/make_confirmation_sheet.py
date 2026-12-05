"""Build the confirmation sheet: the first-pass human assessment, set out for a second reviewer.

    python -m evaluation.make_confirmation_sheet             # build or refresh the sheet
    python -m evaluation.make_confirmation_sheet --summary   # compare the two reviews

What it covers:
* docs/EVALUATION_REPORT.md, Section 8.2, records a first-pass qualitative assessment of the 40
  answers of the main prompt v2 run (2026-11-14).
* This sheet gives a second team member everything needed to confirm or correct it. Each case has:
  * its worksheet columns (question, expected answer, pages, response, automatic score, and what to
    check);
  * blank columns for the second reviewer's own judgment;
  * the first-pass judgment, copied word for word from Section 8.2.

Nothing is invented. The second reviewer judges each case first, then compares with the first pass,
which is why the first-pass columns come last. Rebuilding the sheet, for example after a correction
to Section 8.2, rewrites every other column and keeps the second reviewer's entries.

`--summary` writes nothing. It reports how often the two reviews agree and lists the disagreements
to settle: any difference in correctness or citation support, and usefulness scores two or more
points apart. See docs/HUMAN_REVIEW_GUIDE.md.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from evaluation import make_review_sheet, review_records

REPORT = make_review_sheet.HERE.parent / "docs" / "EVALUATION_REPORT.md"
RUN_ID = "20261114T203837Z_openai_gpt-6-luna_v2_live-v2"
WORKSHEET = make_review_sheet.REVIEW_DIR / f"{RUN_ID}_human_review.csv"
SHEET = make_review_sheet.REVIEW_DIR / f"{RUN_ID}_confirmation_sheet.csv"

CASE_COLUMNS = [c for c in make_review_sheet.COLUMNS if c not in make_review_sheet.REVIEWER_COLUMNS]
SECOND_REVIEW = review_records.Judgment(
    correctness="Second reviewer: correctness",
    citation="Second reviewer: citation support",
    usefulness="Second reviewer: usefulness (1-5)",
    notes="Second reviewer: notes",
    reviewer="Second reviewer",
    date="Review date",
)
SECOND_REVIEW_COLUMNS = list(SECOND_REVIEW)
FIRST_PASS_COLUMNS = [
    "First pass (report 8.2): correctness",
    "First pass (report 8.2): citation support",
    "First pass (report 8.2): usefulness",
]
COLUMNS = [*CASE_COLUMNS, *SECOND_REVIEW_COLUMNS, *FIRST_PASS_COLUMNS]
COMPARED = (
    ("correctness", SECOND_REVIEW.correctness, FIRST_PASS_COLUMNS[0]),
    ("citation support", SECOND_REVIEW.citation, FIRST_PASS_COLUMNS[1]),
)

_JUDGMENT_ROW = re.compile(r"^\| ([A-Z]+-\d+) \| ([^|]+?) \| ([^|]+?) \| (\d) \|$")


def first_pass(report_text: str) -> dict[str, tuple[str, str, str]]:
    """Section 8.2's table: test ID -> (correctness, citation support, usefulness)."""
    section = report_text.split("\n### 8.2", 1)[1].split("\n### ", 1)[0]
    judgments: dict[str, tuple[str, str, str]] = {}
    for line in section.splitlines():
        match = _JUDGMENT_ROW.match(line.strip())
        if match:
            judgments[match.group(1)] = (match.group(2), match.group(3), match.group(4))
    return judgments


def read_worksheet(path: Path = WORKSHEET) -> list[dict]:
    return review_records.read(path)


def build_rows(
    worksheet: list[dict],
    judgments: dict[str, tuple[str, str, str]],
    existing: list[dict] | None = None,
) -> list[dict]:
    missing = sorted({row["Test ID"] for row in worksheet} - set(judgments))
    if missing:
        raise ValueError(f"Section 8.2 has no judgment for: {', '.join(missing)}")
    rows = []
    for case in worksheet:
        row = {column: case[column] for column in CASE_COLUMNS}
        row.update({column: "" for column in SECOND_REVIEW_COLUMNS})
        row.update(dict(zip(FIRST_PASS_COLUMNS, judgments[case["Test ID"]], strict=True)))
        rows.append(row)
    return review_records.keep_entries(
        rows, existing or [], SECOND_REVIEW_COLUMNS, make_review_sheet.ROW_KEY
    )


def _same(a: str, b: str) -> bool:
    return a.strip().lower() == b.strip().lower()


def agreement(rows: list[dict]) -> list[str]:
    """How the second review compares with the first pass, and what is left to settle.

    The rows must have no problems under `review_records.sheet_problems`.
    """
    reviewed = [row for row in rows if review_records.has_entries(row, SECOND_REVIEW_COLUMNS)]
    lines = [f"Second review: {len(reviewed)} of {len(rows)} cases reviewed."]
    if not reviewed:
        return lines
    total = len(reviewed)
    matches = dict.fromkeys((label for label, _, _ in COMPARED), 0)
    same = close = 0
    to_settle = []
    for row in reviewed:
        for label, second, first in COMPARED:
            if _same(row[second], row[first]):
                matches[label] += 1
            else:
                to_settle.append(
                    f"  {row['Test ID']} {label}: first pass {row[first]!r}, "
                    f"second review {row[second]!r}"
                )
        first_score = int(row[FIRST_PASS_COLUMNS[2]])
        second_score = int(row[SECOND_REVIEW.usefulness].strip())
        gap = abs(second_score - first_score)
        same += int(gap == 0)
        close += int(gap <= 1)
        if gap >= 2:
            to_settle.append(
                f"  {row['Test ID']} usefulness: first pass {first_score}, "
                f"second review {second_score}"
            )
    lines.append("Agreement with the first pass, over the cases reviewed twice:")
    lines += [f"  {label}: {n} of {total} ({n / total:.0%})" for label, n in matches.items()]
    lines.append(
        f"  usefulness: the same in {same} of {total}, within one point in {close} of {total}"
    )
    if not to_settle:
        return [*lines, "No disagreements to settle."]
    return [*lines, f"Disagreements to settle ({len(to_settle)}):", *to_settle]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the confirmation sheet.")
    parser.add_argument(
        "--summary",
        action="store_true",
        help="compare the second review with the first pass; writes nothing",
    )
    args = parser.parse_args(argv)
    existing = review_records.read(SHEET) if SHEET.is_file() else []
    try:
        judgments = first_pass(REPORT.read_text(encoding="utf-8"))
        rows = build_rows(read_worksheet(), judgments, existing)
    except ValueError as error:
        print(f"Not written: {error}", file=sys.stderr)
        return 1
    if args.summary:
        problems = review_records.sheet_problems(rows, SECOND_REVIEW)
        if problems:
            print("Complete or correct these entries first:", *problems, sep="\n  ")
            return 1
        print("\n".join(agreement(rows)))
        return 0
    review_records.write(SHEET, COLUMNS, rows)
    kept = sum(review_records.has_entries(row, SECOND_REVIEW_COLUMNS) for row in rows)
    print(f"Wrote {SHEET} ({len(rows)} cases; second-review entries kept for {kept})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
