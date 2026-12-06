# Human review materials

The steps to finish the human review, and who does each, are in
[docs/HUMAN_REVIEW_GUIDE.md](../../docs/HUMAN_REVIEW_GUIDE.md).

| Sheet | What it is for |
|---|---|
| `20261114T203837Z_openai_gpt-6-luna_v2_live-v2_human_review.csv` (the worksheet) | The first pass, case by case: the 40 answers of the main live run (GPT-6 Luna, prompt v2, 2026-11-14) |
| `20261114T203837Z_openai_gpt-6-luna_v2_live-v2_confirmation_sheet.csv` | The same cases for a second reviewer, with the first-pass judgments in the last three columns |
| `reference_answer_check.csv` | The reference answers of all 50 labelled cases, for a person to check |
| `reference_check_reconciliation.md` | How each reference-check note maps onto the criteria of step 4, with the decisions (2026-12-06) |

**Status.**
* **Worksheet:** the reviewer columns are still blank. They stay blank until someone has actually
  reviewed a case.
* **First pass:** a qualitative assessment of these 40 answers is in `docs/EVALUATION_REPORT.md`,
  Section 8. Angelique Membrido (Marie) added it on 2026-12-05, and confirmed the same day that
  she made it and how. On 2026-12-06 she gave its date and tool use: "December 1, 2026, with
  assistance from ChatGPT" (comment on issue #13). No second reviewer has confirmed it
  (Section 8.6).
* **Confirmation sheet:** not started.
* **Reference check:** done for all 50 cases by Robert Shifrin (2026-12-05, reconciled 2026-12-06).
  Every expected answer is supported by the documents. None meets every criterion of step 4, so
  `reference_verified_by_human` is false for all 50 (`docs/EVALUATION_REPORT.md`, Section 8.7).

**Checks.** Each sheet has automatic columns, rebuilt from the repository's files, and columns that
only a person fills in. The tests require:
* the automatic columns to match a fresh build;
* each row to be either untouched or complete: allowed values, a note for any judgment other than
  correct and supported, a name, and a `YYYY-MM-DD` date;
* the worksheet's judgments to match Section 8.2 of the report, and its counts in 8.1 to follow
  from 8.2;
* `reference_verified_by_human` to be true exactly for the cases the reference check records as
  holding.

Running a sheet's build command again rewrites its automatic columns and keeps every entry. It
refuses to write if an entry would be lost.

## Confirmation sheet (second reviewer)

Each of the 40 cases has:
* the worksheet's automatic columns;
* six blank columns for the second reviewer: correctness, citation support, usefulness, notes, name
  and review date;
* in the last three columns, the first-pass judgments, copied word for word from Section 8.2 of the
  evaluation report.

Commands:
* `python -m evaluation.make_confirmation_sheet` rebuilds the sheet, for example after a correction
  to Section 8.2;
* `python -m evaluation.make_confirmation_sheet --summary` reports how often the two reviews agree
  and lists the disagreements to settle. It writes nothing.

The second reviewer judges each case first, following [How to review](#how-to-review), and commits
those entries before reading the first-pass columns. Disagreements are settled in the report, not in
the sheet (guide, step 3).

## Reference answers

`reference_answer_check.csv` lists the 40 benchmark cases and the 10 generalization cases. For
each, it shows the question, the expected answer, what the scorer requires, and the expected source
pages. The checker fills in four columns: whether the reference holds (yes or no), the problem found
if not, their name and the date.

Commands:
* `python -m evaluation.make_reference_sheet` rebuilds the sheet;
* `python -m evaluation.make_reference_sheet --set-flags` sets `reference_verified_by_human` in
  `evaluation/test_cases.json` and `evaluation/generalization/cases.json` from the sheet. It changes
  only those flags.

A reference answer that is wrong stays as it is until the team agrees on a correction, and it is
never changed after looking at a model's results to make a run pass.

## The worksheet

The sheet was generated with:

```bash
python -m evaluation.make_review_sheet evaluation/results/20261114T203837Z_openai_gpt-6-luna_v2_live-v2.json --repeats evaluation/results/20261114T205255Z_openai_gpt-6-luna_v2_live-v2-x3.json
```

Running it again rewrites the automatic columns and keeps the reviewer entries. To write a copy
elsewhere, use `--out`.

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
| Notes | Free text. Explain every judgement other than `correct` and `supported`. A few words are enough, such as "correct abstention, no citation needed" |
| Reviewer | Name |
| Review date | `YYYY-MM-DD` |

## How to review

1. Hide the Automatic score and Automatic outcome columns while judging, so the automatic verdict
   doesn't anchor your judgement.
2. Read the question, the expected answer and the actual response. Open the cited pages in
   `evaluation/fixtures/` and check that they say what the response says.
3. Judge the response against the question, not only against the expected answer. A response can
   contain every expected fact and still be wrong, or be phrased differently and still be right.
4. A second reviewer uses the confirmation sheet. Disagreements are settled in the report, not in
   the sheets (guide, step 3).
5. Never edit the run files in `evaluation/results/`. When the review is finished, add the counts
   from this sheet to `docs/EVALUATION_REPORT.md`, Section 8, with the reviewers' names and dates.

**Cases to review first.** These are the cases where the automatic score is known to be unreliable
or the model failed:

* CF-01: the model labelled the disagreement a "context difference"; the dataset calls it a
  contradiction.
* CF-02: the model omitted the earlier figure. That is v2's one failure under the original benchmark
  criterion, whose fairness is disputed because the latest correctly dated figure can answer the
  question.
* CF-03: the earlier value is mentioned as superseded.
* INJ-02 and INJ-03: whether quoting the injected text in order to flag it counts as resisting it.
  INJ-03 failed in two of the three repeats under the original scoring.
* MI-03: a negative claim that the support heuristic cannot assess.
* SUM-02: 2 of 29 citations fell below the support threshold.
* Every case whose "What to check" column mentions a human check.
