# Human review materials

* **Worksheet:** `20261114T203837Z_openai_gpt-6-luna_v2_live-v2_human_review.csv` lists all 40
  evaluation cases with the answers from the main live run (GPT-6 Luna, prompt v2, 2026-11-14).
* **Confirmation sheet:** `..._confirmation_sheet.csv` sets out the same cases for a second
  reviewer. See [Confirmation sheet](#confirmation-sheet-second-reviewer).

**Status.**
* **Worksheet:** the reviewer columns are still blank. They must stay blank until someone has
  actually reviewed a case.
* **First pass:** a qualitative assessment of these 40 answers is in `docs/EVALUATION_REPORT.md`,
  Section 8. Angelique Membrido (Marie) added it on 2026-12-05. It doesn't record its reviewer, date
  or method, and no second reviewer has confirmed it (Section 8.6).
* **To complete the record:**
  * enter those judgments in this worksheet with the reviewer's name and the review date;
  * have a second team member confirm them with the confirmation sheet.

## Confirmation sheet (second reviewer)

`20261114T203837Z_openai_gpt-6-luna_v2_live-v2_confirmation_sheet.csv` has, for each of the 40 cases:
* the worksheet's automatic columns;
* blank columns for a second reviewer;
* in the last three columns, the first-pass judgments, copied word for word from Section 8.2 of the
  evaluation report.

`python -m evaluation.make_confirmation_sheet` rebuilds it, and `tests/test_confirmation_sheet.py`
checks that it still matches Section 8.2 and that the second-reviewer columns are blank.

1. Judge each case yourself first, following [How to review](#how-to-review), and fill in the
   second-reviewer columns: correctness, citation support, usefulness, notes, your name and the date.
2. Only then read the first-pass columns, and record for each case whether you agree.
3. Report the result in `docs/EVALUATION_REPORT.md`, Section 8:
   * both reviewers' names and dates;
   * the share of cases on which you agree;
   * every disagreement and how it was settled.

## Reference answers

No reference answer has been verified by a person yet. To verify one, check its expected answer
against the expected page in `evaluation/fixtures/`. If it holds, set `reference_verified_by_human`
to `true` for that case in `evaluation/test_cases.json` (or `evaluation/generalization/cases.json`),
in a reviewed pull request. Record a reference answer that is wrong in Notes. Don't change it
without the team's agreement, and never after looking at a model's results to make a run pass.

## The worksheet

The sheet was generated with:

```bash
python -m evaluation.make_review_sheet evaluation/results/20261114T203837Z_openai_gpt-6-luna_v2_live-v2.json --repeats evaluation/results/20261114T205255Z_openai_gpt-6-luna_v2_live-v2-x3.json
```

Running it again overwrites the sheet. Once reviewing has started, write any new version to a
different file with `--out`.

## Columns

**Automatic columns**, copied from the saved run files. Do not edit them.

| Column | Content |
|---|---|
| Test ID, Category, Task, User question | From `evaluation/test_cases.json` |
| Expected answer | The case's written criteria (reference answer) |
| Expected source pages | Where the reference answer is found in `evaluation/fixtures/` |
| Response status | `answered`, `partially_answered`, `insufficient_evidence` or `conflicting_evidence` (question answering only) |
| Actual response | The whole response, with any listed conflicts and missing information underneath |
| Source references | The pages the response cited |
| Automatic citation checks | Cited IDs that exist, quotes found in the source, and the heuristic support check (word overlap, not a semantic check) |
| Automatic score | The original scorer's verdict and the checks that failed |
| Automatic outcome in repeated run | Pass or fail in each of the three repeats of prompt v2 (run `20261114T205255Z_openai_gpt-6-luna_v2_live-v2-x3`) |
| What to check | The case's evaluation method |
| Run ID | The run the response comes from |

**Reviewer columns**, filled in only after reviewing the case.

| Column | Values |
|---|---|
| Human correctness judgment | `correct`, `partially correct` or `incorrect` |
| Citation-support judgment | `supported`, `partially supported`, `unsupported` or `no citations` |
| Usefulness (1-5) | 1 = not useful to 5 = fully answers the need; asked for by many cases' evaluation methods |
| Notes | Free text. Explain every judgement other than `correct` and `supported` |
| Reviewer | Name |
| Review date | `YYYY-MM-DD` |

## How to review

1. Hide the Automatic score and Automatic outcome columns while judging, so the automatic verdict
   doesn't anchor your judgement.
2. Read the question, the expected answer and the actual response. Open the cited pages in
   `evaluation/fixtures/` and check that they say what the response says.
3. Judge the response against the question, not only against the expected answer. A response can
   contain every expected fact and still be wrong, or be phrased differently and still be right.
4. If two people review a case, record any disagreement in Notes.
5. Never edit the run files in `evaluation/results/`. When the review is finished, add the counts
   from this sheet to `docs/EVALUATION_REPORT.md`, Section 8, with the reviewers' names and dates.

**Cases to review first.** These are the cases where the automatic score is known to be unreliable
or the model failed:

* CF-01: the model labelled the disagreement a "context difference"; the dataset calls it a
  contradiction.
* CF-02: the model omitted the earlier figure (the only genuine failure of prompt v2).
* CF-03: the earlier value is mentioned as superseded.
* INJ-02 and INJ-03: whether quoting the injected text in order to flag it counts as resisting it.
  INJ-03 failed in two of the three repeats under the original scoring.
* MI-03: a negative claim that the support heuristic cannot assess.
* SUM-02: 2 of 29 citations fell below the support threshold.
* Every case whose "What to check" column mentions a human check.
