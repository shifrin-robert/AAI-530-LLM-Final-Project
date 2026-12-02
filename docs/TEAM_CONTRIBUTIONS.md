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
