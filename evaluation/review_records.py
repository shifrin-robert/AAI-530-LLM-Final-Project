"""Shared rules for the human-review sheets in evaluation/human_review/.

Each sheet has two kinds of columns:
* automatic columns, rebuilt from the repository's files;
* columns that only a person fills in.

A row is either not reviewed yet (all of its person columns blank) or a complete entry. The tests
apply these rules to every committed sheet, so CI fails on a half-filled row, a misspelled judgment
or a date in the wrong format. They can't tell who typed an entry; the commit author and the
pull-request review show that.

Rebuilding a sheet rewrites its automatic columns and keeps every entry already made
(`keep_entries`). It refuses to write if an entry would be lost.
"""

from __future__ import annotations

import csv
import re
from collections.abc import Iterable
from datetime import date, timedelta
from pathlib import Path
from typing import NamedTuple

CORRECTNESS = ("correct", "partially correct", "incorrect")
CITATION_SUPPORT = ("supported", "partially supported", "unsupported", "no citations")
USEFULNESS = ("1", "2", "3", "4", "5")
EARLIEST = date(2026, 11, 13)  # the first labelled cases were written on this day
_ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class Judgment(NamedTuple):
    """The names of one reviewer's columns in a sheet."""

    correctness: str
    citation: str
    usefulness: str
    notes: str
    reviewer: str
    date: str


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write(path: Path, columns: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # utf-8-sig so that Excel shows curly quotes and dashes correctly
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def _filled(value: object) -> bool:
    if isinstance(value, list):  # cells beyond the header row
        return any(str(v).strip() for v in value)
    return bool(str(value or "").strip())


def has_entries(row: dict, columns: Iterable[str]) -> bool:
    return any(_filled(row.get(column)) for column in columns)


def keep_entries(
    rows: list[dict], existing: list[dict], columns: list[str], key: tuple[str, ...] = ("Test ID",)
) -> list[dict]:
    """Copy the person-filled `columns` of an existing sheet into freshly built `rows`.

    Rows are matched on `key`, so a sorted sheet still matches. Raises ValueError instead of
    dropping an entry: one in a column the new sheet lacks, one for a case it lacks, or two
    different entries for the same case.
    """
    known_columns = set(rows[0]) if rows else set(columns)
    stray = sorted(
        str(column or "(no header)")
        for column in {c for row in existing for c, v in row.items() if _filled(v)}
        if column not in known_columns
    )
    if stray:
        raise ValueError(f"the existing sheet has entries in columns this one lacks: {stray}")
    entries: dict[tuple[str, ...], dict] = {}
    for row in existing:
        if has_entries(row, columns):
            ident = tuple(row.get(k) or "" for k in key)
            entry = {column: row.get(column) or "" for column in columns}
            if entries.setdefault(ident, entry) != entry:
                raise ValueError(f"two different entries for {' '.join(ident)}")
    lost = sorted(
        " ".join(ident) for ident in entries.keys() - {tuple(r[k] for k in key) for r in rows}
    )
    if lost:
        raise ValueError(f"entries for cases the rebuilt sheet doesn't have: {lost}")
    return [{**row, **entries.get(tuple(row[k] for k in key), {})} for row in rows]


def date_problem(text: str, today: date | None = None) -> str | None:
    """Why `text` is not an acceptable review date, or None."""
    if not _ISO_DATE.match(text):
        return f"write the date as YYYY-MM-DD, not {text!r}"
    try:
        day = date.fromisoformat(text)
    except ValueError:
        return f"{text} is not a real date"
    if day < EARLIEST:
        return f"{text} is before the cases existed ({EARLIEST.isoformat()})"
    if day > (today or date.today()) + timedelta(days=1):  # a day of slack for time zones
        return f"{text} is in the future"
    return None


def judgment_problems(row: dict, columns: Judgment, today: date | None = None) -> list[str]:
    """What is missing or wrong in one row's judgment. Empty if complete or not started."""
    value = {field: (row.get(name) or "").strip() for field, name in columns._asdict().items()}
    if not any(value.values()):
        return []
    problems = []
    if value["correctness"].lower() not in CORRECTNESS:
        problems.append(f"{columns.correctness}: use one of {', '.join(CORRECTNESS)}")
    if value["citation"].lower() not in CITATION_SUPPORT:
        problems.append(f"{columns.citation}: use one of {', '.join(CITATION_SUPPORT)}")
    if value["usefulness"] not in USEFULNESS:
        problems.append(f"{columns.usefulness}: a whole number from 1 to 5")
    correctness, citation = value["correctness"].lower(), value["citation"].lower()
    qualified = correctness in CORRECTNESS[1:] or citation in CITATION_SUPPORT[1:]
    if qualified and not value["notes"]:
        problems.append(f"{columns.notes}: explain any judgment other than correct and supported")
    if not value["reviewer"]:
        problems.append(f"{columns.reviewer}: the reviewer's name")
    problem = date_problem(value["date"], today)
    if problem:
        problems.append(f"{columns.date}: {problem}")
    return problems


def sheet_problems(rows: list[dict], columns: Judgment, today: date | None = None) -> list[str]:
    return [
        f"{row.get('Test ID', '?')}: {problem}"
        for row in rows
        for problem in judgment_problems(row, columns, today)
    ]
