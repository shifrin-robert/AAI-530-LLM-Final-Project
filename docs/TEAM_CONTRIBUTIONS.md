# Team Contributions

Angelique Membrido (Marie), Josue Sandoval and Robert Shifrin are equally recognized as contributors
to this project. Each contributed in different ways. This record lists what each person did, from
GitHub and their own statements, without ranking or percentages; members are listed alphabetically
by surname.

The "Proposed responsibility" column comes from the project brief and is **not** a record of
completed work. Work done by an AI tool is not listed as personal work; the person's direction or
review of it is.

| Team member | Proposed responsibility | Verified contributions | Presentation segment |
|---|---|---|---|
| Angelique Membrido (Marie) | Evaluation, testing, safety, limitations | **From GitHub, confirmed by Angelique on 2026-12-05 ([comment on PR #6](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/pull/6#issuecomment-7444141072)):** wrote Section 5.12 of `docs/EVALUATION_REPORT.md`, which summarizes the 2026-11-21 replication runs (every figure matches the run files). She also wrote Section 8, a first-pass qualitative assessment of the 40 prompt v2 answers whose findings match the saved answers (both on 2026-12-05). She merged PR #3. She carried out the Section 8 assessment herself, comparing the saved answers with the expected answers and the source documents (same comment). **In her words, in a [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7460174139) (2026-12-06):** "Section 8 assessment: December 1, 2026, with assistance from ChatGPT." and "AI tools: ChatGPT; I used the December 1 ChatGPT session for evaluation analysis, cross-checking numerical results, and drafting updates to Sections 5 and 8." **Also from GitHub:** she merged #4 and #6 (2026-12-05). Her review statement and her Section 6 paragraph are in the AI-use document, Sections 2 and 6. | Demo part 2 (steps 7 to 10), results, AI-assisted development, future work and conclusion: slides 10 to 14, 9:15 to 14:00 in the video |
| Josue Sandoval | Prompt engineering, instruction customization, prompt testing | **His own entry (PR #3):** Ran the live `gpt-6-luna` evaluations of 2026-11-21 (prompt v1, v2, v2 x 3, and v3 x 3) and checked their failure reasons; proposed a v3 prompt (PR #1, kept for comparison as `josue_v3` in `evaluation/experiments/v3_comparison/`); found and fixed the Windows test failures (UTF-8 file reads, forward-slash paths); reviewed PR #2 (BYOK security, v3 comparison). Written with Claude Code; what was checked, changed and rejected is in `docs/ai_use_log.md`. **Also from GitHub:** he merged #2; he updated the prompt and testing appendix and added its summary (#4, written with Claude Code); and he reviewed #6 to #12, with Claude Code's help as he describes in the AI-use document, Section 2. His review of #8 found that the reference check's "yes" entries contradicted step 4 of the review guide, and the check was corrected before the merge. His review of #12 asked for three appendix changes, made before the merge. His Section 6 paragraph is in the AI-use document, Section 6. | Demo part 1 (steps 1 to 6): slide 10, 4:30 to 9:15 in the video |
| Robert Shifrin | Application architecture, integration, repository coordination, technical review | **In his words, confirmed on 2026-12-06 ([pull request #21](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/pull/21)):** "I created the initial foundation for DocIntel AI using ChatGPT to help establish its concept, structure, requirements, and development brief. I reviewed the 50 reference answers against the source PDFs, evaluated scoring limitations, reviewed testing results, and directed corrections to the application and documentation. I also coordinated AI-assisted implementation and integration, evaluated reported results, and made decisions about which changes to adopt." **From GitHub, confirmed by Robert on 2026-12-06:** opened PR #2 (bring-your-own-key security, live evaluation, prompt v3 and the comparison of the two v3 proposals) and PR #5 (Gemini key sealing, evaluation reproducibility, CI on Ubuntu and Windows), and merged #5. Their code and documents were written with Claude Code (`Co-Authored-By: Claude` trailers). He requested Josue's review of #2 and replied to it, requested Josue's and Angelique's reviews of #6, and reviewed #4 (comment). The implementation, testing, documentation and GitHub operations he directed were done with Claude Code; the GitHub record below lists the pull requests Claude Code opened and merged from his account. | Introduction: slides 1 to 9, 0:00 to 4:30 in the video |

The presentation segments follow the format the team agreed on 2026-12-07, as Robert reported: three
speakers, one after another, each speaking once. Angelique wrote the outline of her own section. Josue
and Angelique still confirm the details marked in `docs/PRESENTATION_SCRIPT.md`, which has the
timings. The shares are similar: 4:30, 4:45 and 4:45.

## GitHub record (checked on 2026-12-06)

This section lists what GitHub shows for each account: who opened, reviewed, merged or pushed what.
It doesn't show who wrote the content. Every content commit except the two web edits of
2026-12-05 carries a `Co-Authored-By: Claude` trailer, meaning it was written with Claude Code.
Merges and reviews were done by the account holders on GitHub, except that on 2026-12-05 and
2026-12-06 Claude Code opened, edited, commented on and merged pull requests, and edited issue #13,
from Robert's account, at his direction and with his authorization (AI-use document, Section 1).

In the table above, Josue wrote the first part of his row himself (PR #3). Angelique confirmed hers
on 2026-12-05 and added her own words on 2026-12-06, and Robert confirmed his on 2026-12-06. The
parts marked "Also from GitHub" were added from this record on 2026-12-06.

**`angeliquemembrido` (Angelique Membrido, also known as Marie)**
* **Pull requests:** none opened.
* **Commits on `main`:** f4de217 and a69cfb4, direct web edits of `docs/EVALUATION_REPORT.md` on
  2026-12-05: Section 5.12 and Section 8 (no AI trailer; her row above quotes the ChatGPT use she
  describes). Also merge commits d041ec0, b13e540 and 20ad0d1.
* **Reviews and merges:** merged #3 (2026-12-02), and #4 and #6 (2026-12-05). Before merging #6,
  she confirmed Section 8.6 and her row in a comment, and described how she did Section 8. Her
  reviews of #7 to #12, #14 and #15 were requested; none had been submitted when this was checked
  on 2026-12-06.
* **Comments:** on 2026-12-06 she answered the team-input questions in a
  [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7460174139), recorded
  in her row above and in the AI-use document, Sections 1, 2 and 6.
* **Main files:** `docs/EVALUATION_REPORT.md`.

**`josuesandoval-beep` (Josue Sandoval)**
* **Pull requests:**
  * opened #1, which he closed on 2026-12-01 in favour of #2;
  * opened #3: Windows fixes, live runs and the AI-use log. Merged 2026-12-02;
  * opened #4: appendix updates. Merged 2026-12-05, before the requested human-review wording
    change was made; a follow-up pull request applied it.
* **Commits on `main`:** 2674e51 and 6ea6176, both with a Claude trailer, and merge commit 4c25d06.
* **Reviews and merges:**
  * reviewed #2 (2026-11-24). He agreed to keep `robert_v3`. He also reported the Gemini endpoint
    issue and suggested the legacy-key check; both are fixed in #5;
  * merged #2;
  * approved #6 (2026-12-05), with two notes that were both addressed before the merge;
  * approved #7, #9, #10, #11 and #12 (2026-12-05 and 2026-12-06). His review of #12 asked for
    three appendix changes, made before the merge;
  * reviewed #8: his first review found that its "yes" entries contradicted step 4 of the review
    guide. He approved the corrected version on 2026-12-06.
* **Issue #13:** on 2026-12-06 he answered the team-input questions in comments on issue #13. His
  [first](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7463045995) and
  [second](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7463467130) comments are recorded in the "Reviewed by"
  column below and in the AI-use document, Sections 1, 2 and 6. His
  [third](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7467602310), the slide 13 speaker notes, is recorded word
  for word in `docs/PRESENTATION_SCRIPT.md`.
* **Main files:**
  * Windows fixes in `tests/` and `scripts/verify_project.py`;
  * live runs of 2026-11-21 in `evaluation/results/`;
  * `docs/ai_use_log.md`;
  * the `josue_v3` prompt, kept in `evaluation/experiments/v3_comparison/`;
  * the appendix updates and the summary appendix (#4), in `docs/PROMPT_AND_TESTING_APPENDIX.md` and
    `docs/PROMPT_AND_TESTING_APPENDIX_SUMMARY.md`;
  * his row above.

**`shifrin-robert` (Robert Shifrin)**
* **Pull requests:**
  * opened #2: BYOK authentication, live evaluation, prompt v3 and the v3 comparison. Merged
    2026-12-01.
  * opened #5: Gemini key sealing, evaluation reproducibility and CI.
  * opened #6: human-review status, team contribution record and review guide. Merged 2026-12-05.
  * opened #7 to #12, #14 to #23, and issue #13 (2026-12-05 to 2026-12-07), through Claude Code
    at his direction. All of these pull requests are merged.
  * edited the title and description of #17, and the issue #13 checklist (2026-12-06), through
    Claude Code at his direction.
* **Commits on `main`:** e5edf77, 6a93cee, a05820a, f02011b, 2a7f747 and bb72505, all with a Claude
  trailer.
* **Reviews and merges:**
  * requested Josue's review of #2 and commented on it (2026-11-24);
  * commented on #4 (2026-12-05);
  * merged #5 after CI passed on Ubuntu and Windows, recording the basis on the PR;
  * requested Josue's and Angelique's reviews of #6, and replied to Josue's review (2026-12-05);
  * merged #7 to #12 and #14 to #22 on 2026-12-06 and #23 on 2026-12-07, through Claude Code at his
    direction; #14 to #23 without a teammate review, as he authorized.

**Identity.** Robert Shifrin confirmed on 2026-12-05 that the account `angeliquemembrido` belongs
to Angelique Membrido, the team member the project brief calls Marie. The documents use "Angelique
Membrido (Marie)" on first mention and "Angelique" after that.

## AI contributions (documented)

| Tool | Contribution | Reviewed by |
|---|---|---|
| ChatGPT | Planning, architecture specification, prompt development guidance, review, quality assurance (as described by the team). Angelique Membrido: "the December 1 ChatGPT session for evaluation analysis, cross-checking numerical results, and drafting updates to Sections 5 and 8" (her comment on issue #13). Robert Shifrin: the initial project foundation and development brief, and analysis during development (his statement in the AI-use document, Section 1) | Angelique Membrido's use: she describes it in her comment; the Section 8 first pass it assisted hasn't had a second review (evaluation report, Section 8.6). Josue Sandoval, in a [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7463045995) (2026-12-06): "not me. I didn't use ChatGPT." Robert Shifrin, for his own use, confirmed on 2026-12-06: he "made decisions about which changes to adopt" |
| Claude Code | Implementation of the application, prompts, fixtures, labelled cases, tests, evaluation tooling, documentation and presentation materials; executed tests and offline evaluations (development session of 2026-11-13). Later, at Robert Shifrin's direction: coding, debugging, testing, evaluation experiments, documentation and GitHub operations. Josue Sandoval used it in his own sessions (`docs/ai_use_log.md`) and for his reviews of #6 to #12 | Angelique Membrido, in a [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7460174139) (2026-12-06): "Personal review: My evaluation work focused on the evaluation runner, saved evaluation results, factual correctness, citation support, usefulness, and discrepancies between automated scoring and qualitative assessment." Josue Sandoval, in a [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7463045995) (2026-12-06): "Josue reviewed the prompts, the live evaluation runs, the prompt and testing appendix, and pull requests #2 and #6 to #12 (#6 to #12 with Claude Code's help)." Robert Shifrin, confirmed on 2026-12-06: the 50 reference answers, scoring limitations, testing results and implementation decisions (his statement in the AI-use document, Section 2) |

These reviews cover the parts each person names. They are not an independent human check of all
AI-generated code or results.

## Checklist before submission

- [x] Each member's row is filled in: Josue's own entry (PR #3), Angelique's confirmed row and her
  own words (2026-12-05 and 2026-12-06), and Robert's confirmed row (2026-12-06).
- [ ] The first pass of Section 8 is confirmed and independently reviewed (steps 1 to 3 of
  `docs/HUMAN_REVIEW_GUIDE.md`).
- [x] Someone has checked every reference answer in `evaluation/human_review/reference_answer_check.csv`,
  and `reference_verified_by_human` matches it (step 4 of the guide).
- [x] The live evaluation was run (or the report says clearly why not).
- [x] Every statement in `docs/AI_USE_AND_ETHICAL_REFLECTION.md` that needed a team member's
  confirmation is in their own words (2026-12-06).
- [x] Speaking assignments in `docs/PRESENTATION_SCRIPT.md` match who will present: three
  consecutive speakers, the format the team agreed on 2026-12-07 (as Robert reported). Josue and
  Angelique still confirm the details marked there.
