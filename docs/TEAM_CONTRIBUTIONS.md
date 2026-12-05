# Team Contributions (editable record)

This file must reflect what actually happened. The "Proposed responsibility" column comes from the
project brief and is **not** a record of completed work. Each member should fill in "Verified
contributions" with specific, checkable items (files, commits, reviews, sessions) before submission.
Do not list work that was done by an AI tool as personal work; list your review of it instead.

| Team member | Proposed responsibility | Verified contributions (fill in) | Presentation segment (proposed) |
|---|---|---|---|
| Robert | Application architecture, integration, repository coordination, technical review | | Introduction: problem, users, architecture, API choice; demo driver |
| Josue | Prompt engineering, instruction customization, prompt testing | Ran the live `gpt-6-luna` evaluations of 2026-11-21 (prompt v1, v2, v2 x 3, and v3 x 3) and checked their failure reasons; proposed a v3 prompt (PR #1, kept for comparison as `josue_v3` in `evaluation/experiments/v3_comparison/`); found and fixed the Windows test failures (UTF-8 file reads, forward-slash paths); reviewed PR #2 (BYOK security, v3 comparison). Written with Claude Code; what was checked, changed and rejected is in `docs/ai_use_log.md` | Prompt customization; prompt v1 vs v2 experiment; Q&A demo segment |
| Marie | Evaluation, testing, safety, limitations | | Evaluation method and results; safety demo; limitations and responsible use |

## GitHub record (checked on 2026-12-05)

This section lists what GitHub shows for each account: who opened, reviewed, merged or pushed what.
It doesn't show who wrote the content. Every content commit except the two web edits of
2026-12-05 carries a `Co-Authored-By: Claude` trailer, meaning it was written with Claude Code.
Merges and reviews were done by the account holders on GitHub. Each member still confirms their
own row in the table above.

**`shifrin-robert` (Robert Shifrin)**
* **Pull requests:**
  * opened #2: BYOK authentication, live evaluation, prompt v3 and the v3 comparison. Merged
    2026-12-01.
  * opened #5: Gemini key sealing, evaluation reproducibility and CI.
* **Commits on `main`:** e5edf77, 6a93cee, a05820a, f02011b, 2a7f747 and bb72505, all with a Claude
  trailer.
* **Reviews and merges:**
  * requested Josue's review of #2 and commented on it (2026-11-24);
  * commented on #4 (2026-12-05).

**`josuesandoval-beep` (Josue Sandoval)**
* **Pull requests:**
  * opened #1, which he closed on 2026-12-01 in favour of #2;
  * opened #3: Windows fixes, live runs and the AI-use log. Merged 2026-12-02;
  * opened #4: appendix updates. Open.
* **Commits on `main`:** 2674e51 and 6ea6176, both with a Claude trailer, and merge commit 4c25d06.
* **Reviews and merges:**
  * reviewed #2 (2026-11-24). He agreed to keep `robert_v3`. He also reported the Gemini endpoint
    issue and suggested the legacy-key check; both are fixed in #5;
  * merged #2.
* **Main files:**
  * Windows fixes in `tests/` and `scripts/verify_project.py`;
  * live runs of 2026-11-21 in `evaluation/results/`;
  * `docs/ai_use_log.md`;
  * the `josue_v3` prompt, kept in `evaluation/experiments/v3_comparison/`;
  * his row above.

**`angeliquemembrido` (no name shown on GitHub)**
* **Pull requests:** none opened.
* **Commits on `main`:** f4de217 and a69cfb4, direct web edits of `docs/EVALUATION_REPORT.md` on
  2026-12-05: Section 5.12 and Section 8 (no AI trailer). Also merge commit d041ec0.
* **Reviews and merges:** merged #3.
* **Main files:** `docs/EVALUATION_REPORT.md`.

**[TEAM TO CONFIRM]** The project brief lists Marie for evaluation, testing, safety and limitations.
The account `angeliquemembrido` did the evaluation-report work above, and `docs/ai_use_log.md` and
PR #1 refer to "Angelique". Confirm whether this is Marie's account or a fourth team member, then
fill in that person's row above, including how Section 8's review was done.

## AI contributions (documented)

| Tool | Contribution | Reviewed by (fill in) |
|---|---|---|
| ChatGPT | Planning, architecture specification, prompt development guidance, review, quality assurance (as described by the team) | |
| Claude Code | Implementation of the application, prompts, fixtures, labelled cases, tests, evaluation tooling, documentation and presentation materials; executed tests and offline evaluations (development session of 2026-11-13) | |

## Checklist before submission

- [ ] Each member has filled in verified contributions.
- [ ] Someone has reviewed every labelled test case and set `reference_verified_by_human` to `true`.
- [ ] The live evaluation was run (or the report says clearly why not).
- [ ] The [TEAM TO CONFIRM] items in `docs/AI_USE_AND_ETHICAL_REFLECTION.md` are resolved.
- [ ] Speaking assignments in `docs/PRESENTATION_SCRIPT.md` match who will present.
