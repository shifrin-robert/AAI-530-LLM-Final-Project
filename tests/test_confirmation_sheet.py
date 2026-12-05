"""The confirmation sheet: Section 8.2's first-pass judgments, set out for a second reviewer."""

import csv
import json

import pytest

from evaluation import make_confirmation_sheet as sheet


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def judgments():
    return sheet.first_pass(sheet.REPORT.read_text(encoding="utf-8"))


def test_section_8_2_judges_every_benchmark_case_once():
    cases = json.loads((sheet.make_review_sheet.HERE / "test_cases.json").read_text("utf-8"))
    assert set(judgments()) == {case["id"] for case in cases["cases"]}


def test_the_committed_sheet_matches_a_fresh_build():
    rebuilt = sheet.build_rows(sheet.read_worksheet(), judgments())
    committed = read(sheet.SHEET)
    assert list(committed[0]) == sheet.COLUMNS
    assert committed == rebuilt


def test_the_second_review_is_blank_and_the_first_pass_is_copied_word_for_word():
    found = judgments()
    for row in read(sheet.SHEET):
        assert all(not row[column] for column in sheet.SECOND_REVIEW_COLUMNS), row["Test ID"]
        copied = tuple(row[column] for column in sheet.FIRST_PASS_COLUMNS)
        assert copied == found[row["Test ID"]]


def test_a_case_without_a_first_pass_judgment_is_refused():
    with pytest.raises(ValueError, match="DF-01"):
        sheet.build_rows([{"Test ID": "DF-01"}], {})
