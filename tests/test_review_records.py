"""Rules for the human-review sheets: complete entries pass; half-filled or misspelled ones fail."""

from datetime import date

import pytest

from evaluation import review_records as records

COLUMNS = records.Judgment("C", "S", "U", "N", "R", "D")
TODAY = date(2026, 12, 10)


def row(**values):
    return {"Test ID": "DF-01", **dict.fromkeys(COLUMNS, ""), **values}


def complete(**changes):
    values = {"C": "correct", "S": "supported", "U": "5", "R": "A. Reviewer", "D": "2026-12-09"}
    return row(**{**values, **changes})


def failing_columns(entry):
    return [problem.split(":")[0] for problem in records.judgment_problems(entry, COLUMNS, TODAY)]


def test_a_blank_row_is_not_reviewed_yet():
    assert failing_columns(row()) == []


def test_a_complete_row_passes_in_any_capitals():
    assert failing_columns(complete(C="Correct", S="SUPPORTED")) == []
    assert failing_columns(complete(C="partially correct", N="Leaves out the date.")) == []


def test_a_half_filled_row_names_every_missing_column():
    assert failing_columns(row(C="correct")) == ["S", "U", "R", "D"]
    assert failing_columns(row(C="incorrect")) == ["S", "U", "N", "R", "D"]


@pytest.mark.parametrize(
    ("changes", "column"),
    [
        ({"C": "mostly correct"}, "C"),
        ({"S": "supportive"}, "S"),
        ({"U": "4.5"}, "U"),
        ({"U": "6"}, "U"),
        ({"C": "partially correct"}, "N"),  # anything but correct and supported needs a note
        ({"S": "no citations"}, "N"),
        ({"R": " "}, "R"),
        ({"D": "12/09/2026"}, "D"),  # what a spreadsheet program may turn a date into
        ({"D": "2026-02-30"}, "D"),
        ({"D": "2026-11-01"}, "D"),  # before the cases existed
        ({"D": "2026-12-12"}, "D"),  # in the future
    ],
)
def test_each_rule(changes, column):
    assert failing_columns(complete(**changes)) == [column]


def test_one_day_ahead_is_allowed_for_time_zones():
    assert records.date_problem("2026-12-11", TODAY) is None


def test_problems_name_the_case():
    assert records.sheet_problems([row(), row(C="correct")], COLUMNS, TODAY)[0].startswith(
        "DF-01: S"
    )


def test_keep_entries_matches_rows_by_case_even_after_sorting():
    fresh = [{"Test ID": "A", "Auto": "new a", "E": ""}, {"Test ID": "B", "Auto": "new b", "E": ""}]
    existing = [
        {"Test ID": "B", "Auto": "old b", "E": "entry b", "Retired blank column": ""},
        {"Test ID": "A", "Auto": "old a", "E": "", "Retired blank column": ""},
    ]
    assert records.keep_entries(fresh, existing, ["E"]) == [
        {"Test ID": "A", "Auto": "new a", "E": ""},
        {"Test ID": "B", "Auto": "new b", "E": "entry b"},
    ]


@pytest.mark.parametrize(
    ("existing", "message"),
    [
        ([{"Test ID": "C", "E": "entry"}], "doesn't have"),
        ([{"Test ID": "A", "E": "x"}, {"Test ID": "A", "E": "y"}], "two different entries"),
        ([{"Test ID": "A", "E": "", "Retired column": "entry"}], "columns this one lacks"),
        ([{"Test ID": "A", "E": "", None: ["cell past the header"]}], "columns this one lacks"),
    ],
)
def test_keep_entries_never_drops_an_entry(existing, message):
    with pytest.raises(ValueError, match=message):
        records.keep_entries([{"Test ID": "A", "E": ""}], existing, ["E"])
