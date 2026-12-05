"""Build the confirmation sheet: the first-pass human assessment, set out for a second reviewer.

    python -m evaluation.make_confirmation_sheet

What it covers:
* docs/EVALUATION_REPORT.md, Section 8.2, records a first-pass qualitative assessment of the 40
  answers of the main prompt v2 run (2026-11-14).
* This sheet gives a second team member everything needed to confirm or correct it. Each case has:
  * its worksheet columns (question, expected answer, pages, response, automatic score, and what to
    check);
  * blank columns for the second reviewer's own judgment;
  * the first-pass judgment, copied word for word from Section 8.2.

Nothing is invented. The second reviewer judges each case first, then compares with the first pass,
which is why the first-pass columns come last.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from evaluation import make_review_sheet

REPORT = make_review_sheet.HERE.parent / "docs" / "EVALUATION_REPORT.md"
RUN_ID = "20261114T203837Z_openai_gpt-6-luna_v2_live-v2"
WORKSHEET = make_review_sheet.REVIEW_DIR / f"{RUN_ID}_human_review.csv"
SHEET = make_review_sheet.REVIEW_DIR / f"{RUN_ID}_confirmation_sheet.csv"

CASE_COLUMNS = [c for c in make_review_sheet.COLUMNS if c not in make_review_sheet.REVIEWER_COLUMNS]
SECOND_REVIEW_COLUMNS = [
    "Second reviewer: correctness",
    "Second reviewer: citation support",
    "Second reviewer: usefulness (1-5)",
    "Agrees with the first pass (yes/no, per column)",
    "Notes",
    "Second reviewer",
    "Review date",
]
FIRST_PASS_COLUMNS = [
    "First pass (report 8.2): correctness",
    "First pass (report 8.2): citation support",
    "First pass (report 8.2): usefulness",
]
COLUMNS = [*CASE_COLUMNS, *SECOND_REVIEW_COLUMNS, *FIRST_PASS_COLUMNS]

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
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def build_rows(worksheet: list[dict], judgments: dict[str, tuple[str, str, str]]) -> list[dict]:
    missing = sorted({row["Test ID"] for row in worksheet} - set(judgments))
    if missing:
        raise ValueError(f"Section 8.2 has no judgment for: {', '.join(missing)}")
    rows = []
    for case in worksheet:
        row = {column: case[column] for column in CASE_COLUMNS}
        row.update({column: "" for column in SECOND_REVIEW_COLUMNS})
        row.update(dict(zip(FIRST_PASS_COLUMNS, judgments[case["Test ID"]], strict=True)))
        rows.append(row)
    return rows


def main() -> int:
    rows = build_rows(read_worksheet(), first_pass(REPORT.read_text(encoding="utf-8")))
    # utf-8-sig, like the worksheet, so that Excel shows curly quotes and dashes correctly
    with SHEET.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {SHEET} ({len(rows)} cases)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
