"""The confirmation sheet: Section 8.2's first-pass judgments, set out for a second reviewer."""

import json
import re

import pytest

from evaluation import make_confirmation_sheet as sheet
from evaluation import make_review_sheet, review_records

REPORT_TEXT = sheet.REPORT.read_text(encoding="utf-8")


def judgments():
    return sheet.first_pass(REPORT_TEXT)


def test_section_8_2_judges_every_benchmark_case_once():
    cases = json.loads((make_review_sheet.HERE / "test_cases.json").read_text("utf-8"))
    assert set(judgments()) == {case["id"] for case in cases["cases"]}


def test_section_8_1_counts_follow_from_section_8_2():
    found = list(judgments().values())
    table = REPORT_TEXT.split("\n### 8.1", 1)[1].split("\n### ", 1)[0]
    reported = dict(re.findall(r"^\| ([^|]+?) \| ([^|]+?) \|$", table, re.MULTILINE))
    total = len(found)
    assert reported["Cases assessed"] == f"{total}/40"
    for metric, column, value in [
        ("Fully correct", 0, "correct"),
        ("Partially correct", 0, "partially correct"),
        ("Incorrect", 0, "incorrect"),
        ("Supported citations", 1, "supported"),
        ("Partially supported citations", 1, "partially supported"),
        ("Unsupported citations", 1, "unsupported"),
        ("No citations", 1, "no citations"),
    ]:
        count = sum(judgment[column].lower() == value for judgment in found)
        if count or metric in reported:
            assert reported[metric] == f"{count}/{total} ({count / total:.1%})", metric
    mean = sum(int(judgment[2]) for judgment in found) / total
    assert reported["Average usefulness"] == f"{mean:.2f}/5"


def test_the_committed_sheet_matches_a_fresh_build():
    committed = review_records.read(sheet.SHEET)
    assert list(committed[0]) == sheet.COLUMNS
    # Every column but the second reviewer's entries is exactly a fresh build.
    assert committed == sheet.build_rows(sheet.read_worksheet(), judgments(), committed)


def test_any_second_review_is_complete_and_the_first_pass_is_copied_word_for_word():
    found = judgments()
    rows = review_records.read(sheet.SHEET)
    assert review_records.sheet_problems(rows, sheet.SECOND_REVIEW) == []
    for row in rows:
        assert tuple(row[column] for column in sheet.FIRST_PASS_COLUMNS) == found[row["Test ID"]]


def test_worksheet_entries_match_section_8_2():
    """The worksheet holds the first pass case by case, so its judgments must be Section 8.2's."""
    found = judgments()
    columns = make_review_sheet.JUDGMENT
    for row in sheet.read_worksheet():
        if review_records.has_entries(row, make_review_sheet.REVIEWER_COLUMNS):
            entered = [row[columns.correctness], row[columns.citation], row[columns.usefulness]]
            expected = [value.lower() for value in found[row["Test ID"]]]
            assert [value.strip().lower() for value in entered] == expected, row["Test ID"]


def fill(row, correctness, citation, usefulness):
    row.update(
        {
            sheet.SECOND_REVIEW.correctness: correctness,
            sheet.SECOND_REVIEW.citation: citation,
            sheet.SECOND_REVIEW.usefulness: usefulness,
            sheet.SECOND_REVIEW.notes: "Checked against the cited page.",
            sheet.SECOND_REVIEW.reviewer: "A. Reviewer",
            sheet.SECOND_REVIEW.date: "2026-12-01",
        }
    )


def test_rebuilding_keeps_the_second_review_and_refreshes_the_first_pass():
    worksheet = sheet.read_worksheet()
    existing = sheet.build_rows(worksheet, judgments())
    fill(existing[0], "correct", "supported", "5")
    case = existing[0]["Test ID"]
    corrected = {**judgments(), case: ("Partially correct", "Supported", "4")}
    rows = sheet.build_rows(worksheet, corrected, existing)
    assert rows[0][sheet.SECOND_REVIEW.reviewer] == "A. Reviewer"
    assert [rows[0][c] for c in sheet.FIRST_PASS_COLUMNS] == ["Partially correct", "Supported", "4"]


def test_the_summary_reports_agreement_and_lists_every_disagreement():
    worksheet = sheet.read_worksheet()
    rows = sheet.build_rows(
        worksheet, {row["Test ID"]: ("Correct", "Supported", "5") for row in worksheet}
    )
    fill(rows[0], "correct", "supported", "5")
    fill(rows[1], "partially correct", "supported", "4")
    fill(rows[2], "correct", "partially supported", "3")
    fill(rows[3], "Correct", "Supported", "5")
    assert review_records.sheet_problems(rows, sheet.SECOND_REVIEW) == []
    b, c = rows[1]["Test ID"], rows[2]["Test ID"]
    assert sheet.agreement(rows) == [
        "Second review: 4 of 40 cases reviewed.",
        "Agreement with the first pass, over the cases reviewed twice:",
        "  correctness: 3 of 4 (75%)",
        "  citation support: 3 of 4 (75%)",
        "  usefulness: the same in 2 of 4, within one point in 3 of 4",
        "Disagreements to settle (3):",
        f"  {b} correctness: first pass 'Correct', second review 'partially correct'",
        f"  {c} citation support: first pass 'Supported', second review 'partially supported'",
        f"  {c} usefulness: first pass 5, second review 3",
    ]


def test_a_case_without_a_first_pass_judgment_is_refused():
    with pytest.raises(ValueError, match="DF-01"):
        sheet.build_rows([{"Test ID": "DF-01"}], {})
