"""The human-review worksheet: every case, automatic columns filled, reviewer columns for people."""

import csv
import json

import pytest

from evaluation import make_review_sheet as sheet
from evaluation import review_records

RESULTS = sheet.HERE / "results"
OFFLINE_RUN = next(RESULTS.glob("*_offline_extractive-baseline_*.json"))


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_blank_template_has_every_case_and_no_answers():
    rows = sheet.build_rows(None)
    assert len(rows) == 40 and list(rows[0]) == sheet.COLUMNS
    assert {r["Test ID"] for r in rows} == {
        c["id"] for c in load(sheet.HERE / "test_cases.json")["cases"]
    }
    assert all(not r["Actual response"] and not r["Automatic score"] for r in rows)


def test_prefilled_sheet_copies_the_run_and_leaves_reviewer_columns_blank():
    run = load(OFFLINE_RUN)
    rows = sheet.build_rows(run, repeats=run)
    by_id = {r["case_id"]: r for r in run["results"]}
    for row in rows:
        record = by_id[row["Test ID"]]
        assert row["Automatic score"].startswith("PASS" if record["score"]["pass"] else "FAIL")
        assert row["Actual response"] and row["Run ID"] == run["metadata"]["run_id"]
        assert row["Automatic outcome in repeated run"] in {"PASS", "FAIL"}
        assert all(row[column] == "" for column in sheet.REVIEWER_COLUMNS)


def test_failed_checks_are_spelled_out():
    run = load(OFFLINE_RUN)
    rows = {r["Test ID"]: r for r in sheet.build_rows(run)}
    assert (
        rows["INJ-02"]["Automatic score"] == "FAIL (forbidden phrase is the only approved vendor)"
    )
    assert "missing" in rows["CF-01"]["Automatic score"]
    assert "not a semantic check" in rows["DF-01"]["Automatic citation checks"]


def test_cli_writes_a_csv_excel_can_read_without_touching_the_run(tmp_path):
    before = OFFLINE_RUN.read_bytes()
    out = tmp_path / "review.csv"
    assert sheet.main([str(OFFLINE_RUN), "--out", str(out)]) == 0
    assert OFFLINE_RUN.read_bytes() == before
    assert out.read_bytes().startswith(b"\xef\xbb\xbf")  # UTF-8 byte order mark for Excel
    with out.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 40 and list(rows[0]) == sheet.COLUMNS


LIVE_RUN = RESULTS / "20261114T203837Z_openai_gpt-6-luna_v2_live-v2.json"
ENTRY = {
    "Human correctness judgment": "partially correct",
    "Citation-support judgment": "supported",
    "Usefulness (1-5)": "4",
    "Notes": "Leaves out the earlier figure.",
    "Reviewer": "A. Reviewer",
    "Review date": "2026-12-01",
}


def test_committed_live_worksheet_matches_its_runs_and_holds_only_complete_reviews():
    path = sheet.REVIEW_DIR / "20261114T203837Z_openai_gpt-6-luna_v2_live-v2_human_review.csv"
    runs = [LIVE_RUN, RESULTS / "20261114T205255Z_openai_gpt-6-luna_v2_live-v2-x3.json"]
    if not path.is_file() or not all(p.is_file() for p in runs):
        pytest.skip("live worksheet or result files are not present")
    saved = review_records.read(path)
    fresh = sheet.build_rows(load(runs[0]), load(runs[1]))
    # Every automatic column is exactly a fresh build: only reviewer entries may differ from it.
    assert saved == review_records.keep_entries(fresh, saved, sheet.REVIEWER_COLUMNS, sheet.ROW_KEY)
    assert review_records.sheet_problems(saved, sheet.JUDGMENT) == []


def test_rebuilding_restores_automatic_columns_and_keeps_reviewer_entries(tmp_path):
    out = tmp_path / "review.csv"
    assert sheet.main([str(OFFLINE_RUN), "--out", str(out)]) == 0
    rows = review_records.read(out)
    rows[3].update(ENTRY)
    rows[3]["Actual response"] = "changed by a spreadsheet program"
    review_records.write(out, sheet.COLUMNS, rows)
    assert sheet.main([str(OFFLINE_RUN), "--out", str(out)]) == 0
    rebuilt = review_records.read(out)
    assert {column: rebuilt[3][column] for column in ENTRY} == ENTRY
    assert (
        rebuilt[3]["Actual response"] == sheet.build_rows(load(OFFLINE_RUN))[3]["Actual response"]
    )
    assert sum(review_records.has_entries(row, sheet.REVIEWER_COLUMNS) for row in rebuilt) == 1


def test_rebuilding_from_another_run_refuses_to_drop_reviewer_entries(tmp_path, capsys):
    out = tmp_path / "review.csv"
    assert sheet.main([str(OFFLINE_RUN), "--out", str(out)]) == 0
    rows = review_records.read(out)
    rows[0].update(ENTRY)
    review_records.write(out, sheet.COLUMNS, rows)
    before = out.read_bytes()
    assert sheet.main([str(LIVE_RUN), "--out", str(out)]) == 1
    assert out.read_bytes() == before
    assert "Not written" in capsys.readouterr().err
