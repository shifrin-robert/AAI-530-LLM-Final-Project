# Human review: how to finish it

This guide lists what is left of the human review, who does each step and exactly how. It
describes the repository on 2026-12-05, after PRs #4 and #6 were merged.

## Where things stand

| Item | Status on 2026-12-06 |
|---|---|
| First-pass assessment of the 40 prompt v2 answers (`docs/EVALUATION_REPORT.md`, Section 8) | Added by Angelique on 2026-12-05. She confirmed the same day that she made it, and how (comment on PR #6). On 2026-12-06 she gave its date and tool use: "December 1, 2026, with assistance from ChatGPT" (comment on issue #13) |
| Worksheet: the case-by-case record of the first pass | Blank |
| Independent review by a second team member | Not started |
| Reference answers checked by a person | 50 of 50 (2026-12-05, reconciled 2026-12-06). All are supported by the documents; none meets every criterion of step 4 |
| Fields left for the team to confirm or complete | None in step 5: the last, Josue's slide 13 sentence, was answered on 2026-12-06, and row 6 of the traceability table is complete. One checklist item stays open: the independent review of Section 8. The speaking format was agreed on 2026-12-07; Josue and Angelique still confirm the details marked in `docs/PRESENTATION_SCRIPT.md` |

## Who does what

| Step | Who | Starts | Done when |
|---|---|---|---|
| 1. Confirm the first pass | Angelique | now | the worksheet is filled in and Section 8 says who, when, how and with which tools |
| 2. Independent review | Josue (proposed) | now | the confirmation sheet is filled in |
| 3. Settle disagreements | Angelique and Josue; the third member decides what they can't settle | after steps 1 and 2 are merged | Section 8.7 of the report lists every disagreement and its outcome |
| 4. Check the reference answers | Robert (proposed) | now | all 50 rows are filled in and the flags match |
| 5. Fields to confirm | the person named for each | now | the search in step 5 finds nothing |
| 6. Update the status statements | Robert | after steps 1 to 4 | no document still calls the review an unconfirmed first pass |

The names for steps 2 and 4 are proposals. The team can swap them, but the second reviewer must not
be Angelique, who wrote the first pass.

**Before you start.** PR #6, which added this guide, the sheets and the checks used below, was
merged on 2026-12-05, together with PR #4. Every step can start now.

## Rules for every step

* **Enter only what you did yourself**, and commit it from your own GitHub account, so the history
  shows who entered it. The tests check that an entry is complete and well formed. They can't check
  who made it.
* **Never change** the run files (`evaluation/results/`), the audit files (`evaluation/audit/`) or
  a sheet's automatic columns.
* **Don't guess.** If you don't remember a date or how something was done, write "not recorded".
* **Notes.** Every judgment other than correct and supported needs a note. A few words are enough,
  for example "correct abstention, no citation needed" for an answer that rightly cites nothing.
* **Spreadsheets.** Save as CSV UTF-8 (Excel: File > Save As > CSV UTF-8; Google Sheets: File >
  Download > CSV). Type dates as `YYYY-MM-DD`, and format the date column as text first:
  spreadsheet programs may otherwise change them to 12/10/2026.
* **After saving, run the checks:**

  ```bash
  python -m pytest tests/test_review_sheet.py tests/test_confirmation_sheet.py tests/test_reference_sheet.py
  ```

  A failure names the case and what is missing. If it says an automatic column changed (spreadsheet
  programs sometimes do this), run the sheet's build command again, given in each step. It rewrites
  the automatic columns and keeps your entries.
* **Pull requests.** Work on a new branch from `main`, run `python -m pytest` and
  `python scripts/verify_project.py`, then open a pull request. Another member reviews it.

## 1. Angelique: confirm the first-pass assessment

Worksheet: `evaluation/human_review/20261114T203837Z_openai_gpt-6-luna_v2_live-v2_human_review.csv`.
Build command: the one in `evaluation/human_review/README.md`, "The worksheet".

1. **Record how the assessment was done.** Angelique's comment on PR #6 already gives the reviewer
   and the method, and her comment on issue #13 (2026-12-06) the date and tool use; Section 8.6
   records both. Add this block to `docs/EVALUATION_REPORT.md` right after the opening paragraph
   of Section 8, and fill it in:

   ```markdown
   **How this assessment was done** (recorded by Angelique Membrido on YYYY-MM-DD)
   * Reviewer: who judged the answers.
   * Dates: when the assessment was made; when the re-check of step 2 was done.
   * Material: which of the worksheet, the run file and the source PDFs were used.
   * Source pages: the cases checked against their PDF pages (all 40, or which).
   * Tools: none, or each tool and what it did (for example, drafting text or computing totals).
   * Changes: none, or each judgment the re-check changed, and why.
   ```

2. **Re-check every case against its source pages, and fill in the worksheet.** For each of the 40
   rows:
   * hide "Automatic score" and "Automatic outcome in repeated run";
   * read the question, the expected answer and the actual response;
   * open the pages listed under "Source references" (PDFs in `evaluation/fixtures/`) and check
     that they say what the response says;
   * fill in the six reviewer columns: correctness, citation support, usefulness, notes, your name
     and the date of the re-check. The allowed values are in `evaluation/human_review/README.md`.
     Write a note for every judgment other than correct and supported.
3. **Keep Section 8 consistent.** The tests require the worksheet's judgments to equal Section
   8.2, and the counts in 8.1 to follow from 8.2. If the re-check changes a judgment:
   * change 8.2 and 8.1 to match, and list the change under "Changes";
   * run `python -m evaluation.make_confirmation_sheet`, which updates the first-pass columns of
     the confirmation sheet and keeps any second-review entries.
4. In `docs/TEAM_CONTRIBUTIONS.md`, answer the [TO CONFIRM] left in your row: when the assessment
   was done, and whether any tool helped. Done on 2026-12-06: her answer on issue #13 is recorded
   in her row.

## 2. Josue: independent review

Confirmation sheet:
`evaluation/human_review/20261114T203837Z_openai_gpt-6-luna_v2_live-v2_confirmation_sheet.csv`.
Build command: `python -m evaluation.make_confirmation_sheet`.

The last three columns hold the first-pass judgments, copied from Section 8.2. Your columns come
before them so that you judge each case first.

1. Before you open the sheet, write down whether you have already read Section 8.2. You report this
   in step 3; it isn't a reason to stop.
2. Hide "Automatic score", "Automatic outcome in repeated run" and the three "First pass" columns.
3. Review all 40 cases if you can. If time runs short, review at least the cases under "Cases to
   review first" in `evaluation/human_review/README.md`, plus AMB-02 and EXT-02. Step 3 reports
   which cases were reviewed twice.
4. For each case, read the question, the expected answer and the actual response, open the cited
   pages in `evaluation/fixtures/`, and fill in the six "Second reviewer" columns. Write a note for
   every judgment other than correct and supported.
5. **Commit your entries before you unhide the first-pass columns.** The commit shows that your
   judgments came first. Don't change them afterwards: the sheet keeps each reviewer's own
   judgment, and step 3 records the settled results in the report.
6. Run `python -m evaluation.make_confirmation_sheet --summary`. It reports how often the two
   reviews agree and lists the disagreements to settle.

## 3. Angelique and Josue: settle disagreements

**What counts as a disagreement.**
* **Correctness and citation support:** any difference.
* **Usefulness:** a difference of two or more points. One-point differences count only in the
  agreement figure; report the mean of the two scores.

The summary of step 2 lists every disagreement.

1. For each disagreement, look at the source page together (in a meeting or in pull-request
   comments), and each explain your judgment.
2. Agree on a result. If you can't, the third team member decides after reading both
   explanations. If the disagreement comes from a wrong or unclear reference answer, also record it
   in step 4.
3. Don't edit either sheet to match the result. The agreement figure measures the two independent
   judgments.
4. Add Section 8.7 to the report, after 8.6. Sections 8.1 to 8.5 stay as the record of the first
   pass.

   ```markdown
   ### 8.7 Independent confirmation

   * **Reviewers:** Angelique Membrido (first pass, dates) and Josue Sandoval (second review,
     dates). The second reviewer had / had not read Section 8.2 before reviewing.
   * **Cases reviewed twice:** 40 of 40 (or which).
   * **Agreement**, from `python -m evaluation.make_confirmation_sheet --summary`: correctness
     N of M; citation support N of M; usefulness the same in N of M and within one point in N of M.

   | Case | Judgment | First pass | Second review | Result | How settled, by whom, date |
   |---|---|---|---|---|---|

   **Confirmed results:** the counts of Section 8.1, recomputed with the settled judgments.
   ```

## 4. Robert: check the 50 reference answers

Sheet: `evaluation/human_review/reference_answer_check.csv`. Build command:
`python -m evaluation.make_reference_sheet`.

The sheet covers the 40 benchmark cases (PDFs in `evaluation/fixtures/`) and the 10 generalization
cases (PDFs in `evaluation/fixtures/generalization/`). Claude Code wrote every reference answer. A
test already checks that each required fact appears on its expected page. A person has to judge
whether each reference is right and fair.

1. For each row, open the expected source pages and check that:
   * **it is right:** the expected answer is what the documents say (figures, dates, names);
   * **it is complete:** it covers what the question asks, and asks for nothing the documents
     don't support;
   * **the status is right:** the accepted response statuses match whether the documents answer
     the question, leave it open, or disagree;
   * **it is fair to the model:** a correct answer can't fail "Must contain" or "Must not
     contain", and a wrong one can't pass them;
   * **the pages are right:** the expected pages are the right ones, and none is missing;
   * **the conflict type is right**, where one is given. CF-01 is the known open question: the
     dataset accepts "direct contradiction or unclear", and the model called it a context
     difference (report, Section 7.4).
2. Fill in "Reference holds" (yes or no), "Problem found" (required for no), your name and the date.
3. Run `python -m evaluation.make_reference_sheet --set-flags`. It sets
   `reference_verified_by_human` to true for each "yes" and false for every other case, in
   `evaluation/test_cases.json` and `evaluation/generalization/cases.json`. Nothing else in those
   files changes. If an entry is incomplete, it lists the problem and sets nothing. The provenance
   file of the 2026-11-24 v3 comparison keeps the checksum of the generalization cases as they were
   for that run; Git keeps that version.
4. **A "no" leaves the case unchanged.** The team agrees any correction in a separate pull request,
   which explains it in the report. Saved runs and their scores are never changed, and a reference
   answer is never changed to make a model's answer pass.
5. **Optional, in the same pass.** The proposed revised scoring uses relationship labels
   (`evaluation/source_relationships.json` and `evaluation/generalization/relationships.json`).
   They are also unreviewed. If you check them:
   * replace each file's "status" line with who checked it and when;
   * run `python -m evaluation.scoring_audit` and
     `python -m evaluation.scoring_audit --dataset generalization`, because the audit files quote
     that line. Nothing else in them should change unless a label changed.

## 5. Fields the team must confirm

On 2026-12-05 these fields were marked [TEAM TO CONFIRM], [TEAM TO COMPLETE] or [TO CONFIRM], said
"for … to confirm", or were left to fill in. PR #4 adds none.

| File | Where | What is needed | Who |
|---|---|---|---|
| `docs/AI_USE_AND_ETHICAL_REFLECTION.md` | Section 1, ChatGPT row | Which ChatGPT sessions and outputs were used, and what was adopted | Whoever used ChatGPT. Done 2026-12-06: Robert prepared the master brief with ChatGPT, and its session dates and adopted passages can't be verified; Angelique's use is recorded; Josue didn't use ChatGPT |
| same | Section 1, after the table | Any other AI tools the team used, for slides or proofreading for example | Each member. Done 2026-12-06 |
| same | Section 2, "Human review" | What each member personally reviewed, replacing the example sentence | Each member, one sentence each. Done 2026-12-06 |
| same | Section 6, Reflection ([TEAM TO COMPLETE]) | A short paragraph for each of the four questions | The team. Done 2026-12-06: one paragraph from each member (Josue: question 2; Robert: question 4; Angelique's names no question) |
| `docs/PRESENTATION_SCRIPT.md` | Slide 13 notes | What the team personally reviewed, once Section 2 above is settled | Josue. Done 2026-12-06: recorded word for word |
| `docs/TEAM_CONTRIBUTIONS.md` | Robert's row | Confirm or correct the text from GitHub | Robert. Confirmed 2026-12-06 |
| same | Angelique's row | Answer its [TO CONFIRM]: when the assessment was done, and whether any tool helped (step 1) | Angelique. Done 2026-12-06 (issue #13) |
| same | "AI contributions" table, "Reviewed by" | Who reviewed the work of ChatGPT and of Claude Code | The team. Done 2026-12-06 |
| `docs/REQUIREMENTS_TRACEABILITY.md` | Row 6 | Change PARTIAL to done once every item above is resolved | Robert, last. Done 2026-12-06: every item above is resolved |
| `docs/TEAM_CONTRIBUTIONS.md` | "Checklist before submission" | Tick each item only when it is done | Robert, last. Items done so far ticked on 2026-12-06 |

The two lines that explained the marker, at the top of the AI-use document and in the team
record's checklist, were updated on 2026-12-06. To see what is left:

```bash
git grep -n -E "TEAM TO|TO CONFIRM|(Robert|Angelique|Josue) to confirm" -- docs ":(exclude)docs/HUMAN_REVIEW_GUIDE.md"
```

Two more open items have no marker:
* the details of the speaking assignments in `docs/PRESENTATION_SCRIPT.md`: the team agreed on three
  consecutive speakers on 2026-12-07, and Josue and Angelique still confirm the details marked there;
* the presentation recording: nothing in the repository shows one yet.

## 6. Robert: update the status statements

Once steps 1 to 4 are merged, many documents still describe the review as an unconfirmed first
pass. Change each one to say what was done, by whom and when, and what is still missing. To find
them:

```bash
git grep -n -i -E "first pass|not yet (independently )?confirmed|still blank|not yet reviewed|human-verified|human verification|human judgement" -- "*.md" ":(exclude)docs/HUMAN_REVIEW_GUIDE.md" ":(exclude)evaluation/audit" ":(exclude)evaluation/experiments"
```

The search leaves out the generated audit files, which are never edited by hand. On 2026-12-05 the
statements were in:
* `README.md`;
* the evaluation report, in several sections;
* the project documentation;
* the requirements traceability;
* the presentation script;
* the API selection report;
* the live evaluation guide;
* the AI-use document, Sections 2 and 3;
* the prompt and testing appendix (also changed by PR #4);
* the READMEs in `evaluation/human_review/` and `evaluation/generalization/`.
