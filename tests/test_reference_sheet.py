"""The reference-answer check sheet, and the `reference_verified_by_human` flags it backs."""

import json
import shutil
from datetime import date

import pytest

from evaluation import make_reference_sheet as sheet
from evaluation import review_records

CHECKED = {
    "Reference holds (yes/no)": "yes",
    "Checked by": "A. Reviewer",
    "Check date": "2026-12-01",
}
BLANK = dict.fromkeys(sheet.CHECK_COLUMNS, "")


def test_the_sheet_lists_all_50_cases_of_both_sets():
    rows = review_records.read(sheet.SHEET)
    assert list(rows[0]) == sheet.COLUMNS
    cases = [(s, c["id"]) for s, path in sheet.CASE_FILES.items() for c in sheet.load_cases(path)]
    assert [(row["Set"], row["Test ID"]) for row in rows] == cases
    assert len(cases) == 50


def test_the_committed_sheet_matches_a_fresh_build():
    committed = review_records.read(sheet.SHEET)
    # Every case column is exactly a fresh build: only the check entries may differ from it.
    assert committed == sheet.build_rows(committed)


def test_every_check_is_complete_and_the_flags_agree_with_the_sheet():
    rows = review_records.read(sheet.SHEET)
    assert [problem for row in rows for problem in sheet.check_problems(row)] == []
    assert sheet.flag_problems(rows) == []


@pytest.mark.parametrize(
    ("entry", "column"),
    [
        (CHECKED, None),
        (
            {**CHECKED, "Reference holds (yes/no)": "No", "Problem found": "Page 2 says $4,800."},
            None,
        ),
        ({**CHECKED, "Reference holds (yes/no)": "no"}, "Problem found"),
        ({**CHECKED, "Reference holds (yes/no)": "mostly"}, "Reference holds"),
        ({**CHECKED, "Checked by": ""}, "Checked by"),
        ({**CHECKED, "Check date": "Dec 1"}, "Check date"),
    ],
)
def test_check_rules(entry, column):
    row = {"Set": "benchmark", "Test ID": "DF-01", **BLANK, **entry}
    problems = sheet.check_problems(row, date(2026, 12, 10))
    assert [p.split(": ", 1)[1].startswith(column) for p in problems] == ([True] if column else [])


def test_rebuilding_keeps_entries_and_refuses_to_lose_one(tmp_path, monkeypatch):
    out = tmp_path / "check.csv"
    monkeypatch.setattr(sheet, "SHEET", out)
    assert sheet.main([]) == 0
    rows = review_records.read(out)
    rows[5].update({**CHECKED, "Reference holds (yes/no)": "no", "Problem found": "Wrong page."})
    rows[5]["Expected answer"] = "changed by a spreadsheet program"
    review_records.write(out, sheet.COLUMNS, rows)
    assert sheet.main([]) == 0
    rebuilt = review_records.read(out)
    assert rebuilt[5]["Problem found"] == "Wrong page."
    assert rebuilt[5]["Expected answer"] == sheet.build_rows()[5]["Expected answer"]
    rebuilt[5]["Test ID"] = "XX-99"  # an entry whose case no longer exists
    review_records.write(out, sheet.COLUMNS, rebuilt)
    before = out.read_bytes()
    assert sheet.main([]) == 1
    assert out.read_bytes() == before


def copy_case_files(tmp_path, monkeypatch):
    """Copies of the case files with every flag false, whatever the committed flags say."""
    files = {}
    for set_name, path in sheet.CASE_FILES.items():
        files[set_name] = tmp_path / set_name / path.name
        files[set_name].parent.mkdir()
        shutil.copyfile(path, files[set_name])
        with files[set_name].open(encoding="utf-8", newline="") as handle:
            text = handle.read()
        text = text.replace(
            '"reference_verified_by_human": true', '"reference_verified_by_human": false'
        )
        with files[set_name].open("w", encoding="utf-8", newline="") as handle:
            handle.write(text)
    monkeypatch.setattr(sheet, "CASE_FILES", files)
    return files


def test_set_flags_changes_only_the_flags(tmp_path, monkeypatch):
    files = copy_case_files(tmp_path, monkeypatch)
    original = {name: path.read_bytes() for name, path in files.items()}
    rows = sheet.build_rows()
    rows[0].update(CHECKED)
    rows[-1].update(CHECKED)
    rows[1].update({**CHECKED, "Reference holds (yes/no)": "no", "Problem found": "Wrong page."})
    first, last = rows[0]["Test ID"], rows[-1]["Test ID"]
    assert sheet.flag_problems(rows)  # the flags don't match yet
    assert sheet.set_flags(rows) == [f"benchmark {first}: true", f"generalization {last}: true"]
    assert sheet.flag_problems(rows) == []
    for name, path in files.items():
        old = original[name].decode("utf-8").splitlines()
        new = path.read_bytes().decode("utf-8").splitlines()
        changed = [(a, b) for a, b in zip(old, new, strict=True) if a != b]
        assert len(changed) == 1 and changed[0][0].replace("false", "true") == changed[0][1]
    rows[0].update(BLANK)
    rows[-1].update(BLANK)
    assert sheet.set_flags(rows) == [f"benchmark {first}: false", f"generalization {last}: false"]
    assert {name: path.read_bytes() for name, path in files.items()} == original


def test_set_flags_changes_no_file_if_any_check_fails(tmp_path, monkeypatch):
    files = copy_case_files(tmp_path, monkeypatch)
    # A hand-edited layout: the last generalization case lists its flag before its ID, so the
    # flag can't be found after the ID. The benchmark file comes first and could be edited.
    data = json.loads(files["generalization"].read_text(encoding="utf-8"))
    last = data["cases"][-1]
    data["cases"][-1] = {"reference_verified_by_human": last["reference_verified_by_human"], **last}
    files["generalization"].write_text(json.dumps(data, indent=2), encoding="utf-8")
    original = {name: path.read_bytes() for name, path in files.items()}
    rows = sheet.build_rows()
    rows[0].update(CHECKED)
    rows[-1].update(CHECKED)
    with pytest.raises(ValueError, match=last["id"]):
        sheet.set_flags(rows)
    assert {name: path.read_bytes() for name, path in files.items()} == original
