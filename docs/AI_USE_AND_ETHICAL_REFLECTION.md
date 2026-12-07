# AI Use and Ethical Reflection

AAI-530 places this project at **Level 4 of the AI Assessment Scale (AIAS)**: AI assistance is
intentional, extensive and documented. This document records which AI tools did what, how their work
was checked, and the ethical risks of the application itself.

Statements about human activity, which the AI assistant cannot attest to, come from the team
members themselves. Each is quoted in their own words, with its source and date.

## 1. AI tools used and their roles

| Tool | Role in this project | Evidence |
|---|---|---|
| **ChatGPT** (OpenAI) | Planning, architectural specification, prompt development, technical review and quality assurance. The master development brief given to Claude Code was prepared with ChatGPT by Robert Shifrin, who describes his use below the table. The dates of his sessions and the passages adopted from them can't be verified, so they aren't listed. Angelique Membrido (Marie) described her own use in a [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7460174139) (2026-12-06): "AI tools: ChatGPT; I used the December 1 ChatGPT session for evaluation analysis, cross-checking numerical results, and drafting updates to Sections 5 and 8." Her web edits of 2026-12-05 changed Sections 5.12 and 8 of `docs/EVALUATION_REPORT.md`. Josue Sandoval, on this row, in a [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7463045995) (2026-12-06): "not applicable to me. I didn't use ChatGPT." | The brief itself; Robert's statement of 2026-12-06; Angelique's and Josue's comments on issue #13 |
| **Claude Code** (Anthropic; model Claude Opus 5.5) | Implementation: researched provider documentation, selected the architecture, wrote all application code, prompts, synthetic fixtures, labelled test cases, automated tests, evaluation tooling and documentation; ran the tests, benchmarks and offline evaluation; reviewed the UI in a browser and captured the screenshots | This repository; the development session (2026-11-13) |
| Web fetch of official provider pages (by Claude Code) | Verified model lists, prices, structured-output features, rate limits and data policies | URLs cited in `docs/API_SELECTION_REPORT.md` |
| Browser automation (built-in browser pane, Playwright) | Visual review of the running app; authentic screenshots in `assets/screenshots/` | Screenshots |
| GitHub operations by Claude Code, at Robert Shifrin's direction (2026-12-05 to 2026-12-07) | From Robert's account, with his authorization: opened pull requests #7 to #23 and issue #13; wrote and posted review requests, replies and a status update on issue #13, including the reply to Josue's review of #8, whose text Robert approved first; edited the title and description of #17 to report the MD-02 result and his decision to keep v3 as the default; edited the issue #13 checklist on 2026-12-06 to record the three members' answers and Josue's approvals of #8 and #12; merged #7 to #12 and #14 to #23 after checking each one's head commit, CI and reviews, #14 to #23 without a teammate review, as he authorized; ran a capped live smoke test and a browser walkthrough of the final app with the project's key (about $0.02) | The pull requests, their comments, edit histories and merge commits; issue #13 and its edit history; `docs/TEAM_CONTRIBUTIONS.md`, GitHub record |
| Prompt v4 experiment by Claude Code, at Robert Shifrin's request (2026-12-06) | Diagnosed why prompt v3 missed a go-live disagreement with all seven sample documents in scope; wrote prompt v4; compared it with v3 in capped live runs with the project's key ($0.046); read every answer against criteria written before the runs; repeated MD-02 before merging, which showed a completeness regression; ran a live smoke test of the app (about $0.001); opened pull request #17. Robert Shifrin then decided to keep v3 as the default and v4 as a selectable experimental prompt. No person has reviewed the answers | `evaluation/experiments/v4_check_every_source/`; evaluation report, Section 7.9 |
| Presentation slides by Claude Code, at Robert Shifrin's direction (2026-12-06 and 2026-12-07) | Built the slide deck for the recorded presentation, a Claude artifact in Robert's account, from `docs/PRESENTATION_SCRIPT.md`, with screenshots of the app; updated it as the documents changed, on 2026-12-06 added Josue's slide 13 sentence and the provisional speaking assignments; and on 2026-12-07 reordered it for three consecutive speakers and rewrote its speaker notes to fit (#23) | The deck and its version history; `docs/PRESENTATION_SCRIPT.md` |

No other AI tools were used by Claude Code. The AI tools each team member used:
* **Angelique Membrido:** her answer on issue #13 names only ChatGPT (quoted in the ChatGPT row
  above).
* **Josue Sandoval**, in a
  [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7463045995)
  (2026-12-06): "Claude Code (Claude Opus 5.5) only, the same tool already listed. I used no other
  AI tools."
* **Robert Shifrin**, in a statement he confirmed on 2026-12-06
  ([pull request #21](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/pull/21)): "I used
  ChatGPT and Claude Code. ChatGPT helped me establish the initial project foundation and
  development brief, analyze implementation decisions, interpret evaluation results, investigate
  prompt-engineering trade-offs, and prioritize improvements. Claude Code assisted with coding,
  debugging, testing, evaluation experiments, documentation, and GitHub operations under my
  direction and authorization."

## 2. How AI-generated work was checked

Claude Code operated under explicit rules: never fabricate results, citations, screenshots or test
outcomes; distinguish implemented from verified; do not spend money or push to GitHub without
authorization. The checks that were actually performed:

| Check | What it caught |
|---|---|
| 368 automated tests, all executed (`python -m pytest`, and in CI on Ubuntu and Windows) | Logic errors in extraction, chunking, retrieval, prompts, citation checks, providers and UI flows |
| Dataset integrity tests: every reference fact must appear on its expected page of the real PDFs | Protects against AI-drafted reference answers that the documents do not support; caught a hyphenation bug |
| Provider contract tests against the real SDKs with mocked HTTP | Caught an adapter importing a library the current SDK no longer uses (`httpx` vs `httpx2`) |
| Retrieval benchmark and offline end-to-end evaluation | Measured retrieval choices; revealed a ranking regression from boilerplate removal |
| Visual review of the running app in a browser | Caught partial highlights (PDF ligatures), LaTeX rendering of dollar amounts, layout overflow |
| Lint/format (Ruff) and a Python 3.10-grammar syntax check | Code quality; a syntax construct that would fail on Python 3.11 |
| Re-reading official provider pages, with a second verification pass for figures first seen in summarized page text | Corrected an initial "not found" for two Gemini prices |
| Staged live evaluation of `gpt-6-luna` under an authorized budget (203 case runs, $0.056 computed from token counts) | One failure under the original benchmark criterion: an earlier dated figure left out (CF-02). That criterion's fairness is disputed, because the latest correctly dated figure can answer the question. Also showed where automatic scores disagree with the cases' criteria |
| Prompt v3 test and a separate 10-case generalization set, with cases and pass criteria written before any model run (another $0.043 under separate authorizations) | v3 met the dated-figure criterion on new documents (v3: 30 of 30 case runs; v2: 26 of 30) without regressions. That shows better compliance with the existing scoring criterion, not necessarily better factual accuracy. These are automatic scores, not human verification |
| Scoring audit: original scores reproduced exactly from the saved answers; revised rules tested on made-up examples written separately from the fixtures | Two automatic rules stricter than the cases' own criteria (conflict handling; injection answers that quote the planted text in order to flag it) |
| Robert Shifrin's check of the 50 reference answers against the source PDFs, case by case (2026-12-05), and its reconciliation with step 4 of the review guide (2026-12-06). Claude Code assisted throughout. It had drafted all 50 reference answers. For each case it organized the source evidence: the expected answer, the source pages as the app's extractor reads them, which required facts appear on each page, and a rendered page image where the extracted text was out of order. It listed the claims to check and identified possible concerns about how the case is scored. It recorded each decision and note in `evaluation/human_review/reference_answer_check.csv` only after he confirmed it, leaving out sentences addressed to Claude Code rather than about the case and telling him each time. After Josue Sandoval's review of the pull request, it mapped each note onto the six criteria of step 4, ran the examples in the notes through the scorer's own text checks, and set out the 11 points the notes left open (`reference_check_reconciliation.md`). It then recorded his decisions and set the flags with `python -m evaluation.make_reference_sheet --set-flags`. Each decision, and the content of each note, is his: Claude Code made no decision and did not verify the answers independently | All 50 expected answers are supported by the evidence he reviewed. None of the 50 cases meets every criterion of step 4, so no reference is marked as verified. The main failure is scoring fairness, in all 50: text-fragment matching can pass a wrong answer or fail a correct one. Some cases also accept wrong statuses (8), leave out source pages (8) or are incomplete (4). His notes, many taking up concerns Claude Code raised, record these weaknesses, and also a PDF table whose extracted text comes out in the wrong order. The check judges the test cases and their scoring, not the model's answers: it is not an accuracy rate, and the saved scores are unchanged |

The full list of defects found and fixed is in `docs/PROMPT_AND_TESTING_APPENDIX.md`, Section I.

**Human review.** Each team member records, in their own words, what they personally reviewed. Do
not record reviews that did not happen.
* **Angelique Membrido (Marie)**, in a
  [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7460174139)
  (2026-12-06): "Personal review: My evaluation work focused on the evaluation runner, saved
  evaluation results, factual correctness, citation support, usefulness, and discrepancies between
  automated scoring and qualitative assessment."
* **Josue Sandoval**, in a
  [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7463045995)
  (2026-12-06): "Josue reviewed the prompts and ran the live prompt comparisons (2026-11-21). He
  also reviewed pull requests #2 and #6 to #12, using Claude Code to run the checks and draft the
  review text, and decided each outcome; his review of #8 led to the reference check being
  corrected."
* **Robert Shifrin**, in a statement he confirmed on 2026-12-06
  ([pull request #21](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/pull/21)): "I
  reviewed the 50 reference answers against the source PDFs, evaluated scoring limitations, reviewed
  testing results, and directed corrections to the application and documentation. I also coordinated
  AI-assisted implementation and integration, evaluated reported results, and made decisions about
  which changes to adopt." The implementation, testing, documentation and GitHub operations he
  directed were done with Claude Code (Section 1).

These statements cover what each person names. Together they are not an independent human check of
all the AI-generated code or results; most of the checks in the table above are automated.

What the repository showed on 2026-12-05 is evidence of review, not the members' own statements:
* **Josue Sandoval:**
  * an AI-use log for his sessions, `docs/ai_use_log.md`;
  * his GitHub review of PR #2.
* **Angelique Membrido (GitHub `angeliquemembrido`):** a first-pass review of the v2 answers in
  `docs/EVALUATION_REPORT.md` Section 8. In a comment on PR #6 she confirmed that she did it herself
  and described her method. On 2026-12-06, in her comment on issue #13, she gave its date and tool
  use: "Section 8 assessment: December 1, 2026, with assistance from ChatGPT."
* **Robert Shifrin:** his GitHub review requests and pull-request descriptions.

## 3. Limits of AI assistance in this project

* **Circular validation.** The same assistant wrote the system and the test cases. The cases were
  aimed at known weaknesses and the baseline fails 17 of 40, but the team should add independent
  cases before drawing conclusions. The assistant also wrote the scoring audit's revised rules after
  it had read the live answers. They are proposals for the team to review, and every outcome they
  change is listed.
* **Possible vendor bias.** The provider comparison was drafted by an Anthropic model. It relies only
  on cited official figures, discloses the conflict, and leaves the final choice to a measured
  benchmark; the provisional choice is an OpenAI model.
* **Partly verified live behavior.** One model (`gpt-6-luna`) was measured on 40 synthetic cases,
  with automatic scoring only. Its behaviour on real documents, other models' behaviour, and any
  human judgement of the answers are still unverified.
* **Knowledge currency.** Model names and prices change quickly; they were read from official pages on
  2026-11-13 and must be re-checked.

## 4. Ethical risks of the application and how they are handled

| Risk | Mitigations implemented | Remaining risk |
|---|---|---|
| **Hallucinated answers** | Retrieval-grounded prompts; abstention status; schema-constrained output; numbers in answers that appear in no source are flagged; offline mode labelled as non-AI | Models can still misread or over-generalize from real passages |
| **Unsupported or fabricated citations** | IDs are generated by the app and validated; verbatim quotes are checked against the cited passage; a heuristic support score; the UI never says "verified", only what was checked | A real quote can still be used to support a wrong claim (offline example MI-01); the support check is lexical, not semantic |
| **Privacy and confidential documents** | Processing in memory only; nothing written to disk; no cross-session caches; logs contain no document text, questions or keys; clear-session control; uploads capped in size and number | Hosted models receive the question and passages; users may upload documents they are not allowed to share |
| **API data transmission** | Sidebar disclosure naming the provider; OpenAI requests sent with `store=false`; the report documents each provider's retention and training policy; free Gemini tier flagged as unsuitable for confidential data | Provider-side retention (e.g. 30-day abuse monitoring) is outside the app's control |
| **Prompt injection** | Instruction hierarchy; documents marked untrusted; delimiter neutralization; heuristic flagging shown to both the model and the user; fabricated-ID and canary detection; adversarial test fixture | Heuristics miss novel phrasings; no defence is complete; the offline baseline itself quoted an injected instruction (INJ-02) |
| **Bias** | Answers restricted to the documents; synthetic, neutral fixtures | The model can reflect biases in documents or its training when summarizing; tokenization and stemming are English-centric; non-English documents are untested |
| **Accessibility** | Text labels on every status color; alt text on page images; keyboard-operable native Streamlit widgets; high-contrast palette; plain-language messages | No formal WCAG audit or screen-reader testing has been done |
| **Transparency** | Every answer shows its sources, quote checks and diagnostics (model, prompt version, retrieval, tokens, cost); offline mode is labelled; About tab explains the method and limits | Users may still over-trust a fluent answer |
| **Copyright** | Only synthetic sample documents are distributed; uploads are never stored or redistributed; quotes are short | Users are responsible for their right to process uploaded documents |
| **Misuse** | Scope limited to analyzing uploaded documents; prompt instructs declining off-task requests; request budget per session | Could be used to extract personal data from documents a user should not have; no authentication in this prototype |
| **Consequential decisions** | Persistent disclaimer; prompt forbids legal/medical/financial conclusions beyond the documents; inference vs fact labelling; conflicts shown instead of resolved | Final responsibility rests with the human reviewer |

## 5. Human oversight

DocIntel is designed as a reading aid, not a decision-maker: it shows where an answer comes from so a
person can check it quickly. The intended workflow is ask, inspect the highlighted evidence, open the
cited page, then decide. The evaluation framework likewise reserves usefulness and faithfulness
judgements for human reviewers.

## 6. Reflection

Suggested questions for a short team reflection:

1. Where did AI assistance save the most time, and where did it need the most correction?
2. Which AI-generated artifact did you trust least, and how did you check it?
3. What did the offline baseline's failures (near-miss answers with valid citations, quoting an
   injected instruction) teach you about "grounded" systems?
4. Would you deploy this for real documents? What would have to change first?

Each team member wrote one paragraph, in their own words. No paragraph names question 1 or
question 3.

**Angelique Membrido (Marie)**, in a [comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7460174139) (2026-12-06). Her comment
doesn't say which of the questions above it answers.

> Section 6 reflection: The evaluation demonstrated that automated scoring and valid citations do
> not necessarily guarantee factual correctness or completeness. AI-assisted evaluation was useful
> for identifying discrepancies, but human oversight remains important, particularly when
> interpreting ambiguous questions, conflicting information, and temporal relationships.

**Josue Sandoval**, answering question 2, in a
[comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7463467130)
(2026-12-06):

> The artifact I trusted least was the set of 50 labelled test cases that Claude Code wrote,
> especially their reference answers and scoring rules. They looked reliable because an automated
> test confirmed that every required fact appeared on its expected PDF page, but that test didn't
> check whether the scoring was fair. Robert checked each case against the source PDFs; I compared
> his notes with the review guide's six criteria and tested sample answers against the scorer, with
> Claude Code's help. A follow-up check of 66 examples confirmed the scoring problems, and all 50
> cases failed at least one criterion, so all were marked "no" even though their facts were
> verified. As a result, v3's gains on CF-02, GEN-01 and GEN-02 are now described as partly
> reflecting closer compliance with the scoring criterion, not necessarily greater accuracy.

**Robert Shifrin**, answering question 4, in a statement he confirmed on 2026-12-06
([pull request #21](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/pull/21)):

> The most important lesson was that an AI-generated answer can appear reliable because it includes
> valid citations while still missing important information. The conflict-detection and
> evaluation-scoring problems showed why human review and controlled testing are necessary before
> trusting the system with consequential documents.
