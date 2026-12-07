# Presentation Script (about 14 minutes, three speakers)

No recording exists yet; the team records it.

**Format.** Three speakers, one after another, each speaking once, so there are two handoffs.
Robert reported on 2026-12-07 that the team agreed to this format. Angelique wrote the outline of her
own section, which Robert shared on 2026-12-07. The words under each slide are suggestions that each
speaker can change. A few details still need Josue's or Angelique's yes before recording: see
[What Josue and Angelique still confirm](#what-josue-and-angelique-still-confirm).

| Speaker | Section | Slides | Video time | Length |
|---|---|---|---|---|
| Robert | Introduction: the problem, users, architecture, LLM design, responsible use, limitations | 1 to 9 | 0:00 to 4:30 | 4:30 |
| Josue | Live demonstration, part 1: loading documents, grounded answers and citations, missing information, planted instructions, conflicting dates (demo steps 1 to 6) | 10 | 4:30 to 9:15 | 4:45 |
| Angelique | Live demonstration, part 2: Summarize, Extract, Compare, the Evaluation tab (steps 7 to 10); then results, AI-assisted development, future work and the conclusion | 10 to 14 | 9:15 to 14:00 | 4:45 |

Against the requirements:

* The video runs about 14:00, inside the 10 to 15 minutes allowed.
* The introduction runs 4:30, under the 5:00 limit, and covers responsible use and limitations.
* The live demonstration runs about 7:00, over the 5:00 minimum: 4:40 by Josue, 2:20 by Angelique.
* Each member speaks once, for 4:30 to 4:45, and there are exactly two handoffs.
* One person operates the screen for the whole recording (see [Recording](#recording)).

The live evaluation was run on 2026-11-14 and 2026-11-15, so the results slide uses its measured
numbers from `docs/EVALUATION_REPORT.md`. Never present estimates as results. Always say that the
scores are automatic. Only the v2 answers have a human review: a first pass (evaluation report,
Section 8) that is not yet independently confirmed.

## Slide order

| # | Slide | Speaker | Length | Starts at |
|---|---|---|---|---|
| 1 | DocIntel AI (title) | Robert | 0:20 | 0:00 |
| 2 | The problem | Robert | 0:30 | 0:20 |
| 3 | Users and what DocIntel does | Robert | 0:25 | 0:50 |
| 4 | Architecture | Robert | 0:35 | 1:15 |
| 5 | API and model selection | Robert | 0:40 | 1:50 |
| 6 | Prompt engineering | Robert | 0:40 | 2:30 |
| 7 | Grounding and citation checks | Robert | 0:25 | 3:10 |
| 8 | Responsible use | Robert | 0:25 | 3:35 |
| 9 | Limitations | Robert | 0:30 | 4:00 |
| 10 | Live demonstration (`docs/DEMO_WALKTHROUGH.md`) | Josue (steps 1 to 6), then Angelique (steps 7 to 10) | 4:45 + 2:20 | 4:30 |
| 11 | Evaluation design | Angelique (proposed; otherwise skipped) | 0:10 | 11:35 |
| 12 | Results | Angelique | 0:55 | 11:45 |
| 13 | AI-assisted development | Angelique | 0:35 | 12:40 |
| 14 | Future work and conclusion | Angelique | 0:45 | 13:15 |

The video ends at about 14:00. Responsible use and limitations now come straight after the LLM
design, so the introduction is one block. Evaluation design moved from slide 8 to slide 11, next to
the results. That keeps slides 12 to 14 numbered as in Angelique's outline.

## Handoffs

| Video time | Handoff | What happens |
|---|---|---|
| 4:30 | Robert to Josue | Robert ends slide 9: "Josue will now show you DocIntel working." The operator shows slide 10 for a moment, then switches to the app. Josue: "Thanks, Robert. I'm Josue Sandoval." |
| 9:15 | Josue to Angelique | Josue, after the go-live answer: "Angelique will show the other three tools and our results." Angelique: "Thanks, Josue. I'm Angelique Membrido." The app stays open, with the same operator and the same shared screen. |
| 11:35 | None | After the Evaluation tab, the operator switches to the deck at slide 11 while Angelique keeps talking. |

## Robert: introduction (0:00 to 4:30)

### Slide 1: DocIntel AI (0:20)
**On slide:** DocIntel AI. Grounded answers from your PDFs, with the evidence to check them. AAI-530
Final Project. Angelique Membrido, Josue Sandoval, Robert Shifrin.
**Say:** "Hello. We're Angelique Membrido, Josue Sandoval and Robert Shifrin, and I'm Robert. We built
DocIntel AI, an assistant that answers questions about your PDFs and shows you exactly where every
answer comes from. I'll introduce it, Josue will demonstrate it, and Angelique will finish the
demonstration and present our results."

### Slide 2: The problem (0:30)
**On slide:** Fluent answers are not evidence. Long documents scatter the facts; a chatbot answers
smoothly, but: no sources; invented figures; amendments misread; hidden instructions.
**Say:** "Long documents scatter the facts you need. A chatbot answers fluently, but it shows no
sources, it can invent figures, it can mistake an amendment for a contradiction, and text planted in
a document can steer it. In our sample documents, a status report and a finance memo give different
go-live dates, and a chatbot picks one date and moves on. If you rely on the answer, you need to see
the evidence."

### Slide 3: Users and what DocIntel does (0:25)
**On slide:** For students, researchers, analysts and business professionals who work from PDFs.
Ask, Summarize, Extract, Compare, each with page-level evidence; a screenshot of a cited answer.
**Say:** "DocIntel is for students, researchers, analysts and business professionals who work from
PDFs. It does four things: Ask gives grounded answers with page citations; Summarize covers whole
documents and reports its coverage; Extract pulls out people, amounts and dates, each with a source;
and Compare finds changes and contradictions across documents. The demonstration shows all four."

### Slide 4: Architecture (0:35)
**On slide:** The pipeline from `docs/ARCHITECTURE.md`: PDF upload, validation, page extraction,
boilerplate removal, page-aware chunks, hybrid index; then question, retrieval, context budget,
versioned prompt, LLM with JSON schema, citation checks, answer with evidence. No database or vector
store.
**Say:** "Everything runs in one Python process, and PDFs are processed in memory. Text is split into
chunks that never cross page boundaries, so every citation maps to a page. We search with a hybrid of
keyword and character n-gram matching, which we benchmarked. The model must answer in a strict JSON
schema, and our code checks every citation before you see it."

### Slide 5: API and model selection (0:40)
**On slide:** Table of the economy and mid-tier candidates with prices; "Provisional choice: OpenAI
gpt-6-luna", $0.15 per 100 typical requests; measured live, 39 of 40 with prompt v2; Anthropic and
Gemini adapters built in.
**Say:** "We compared eleven models from OpenAI, Anthropic and Google using their official
documentation. GPT-6 Luna and Claude Haiku 5.5 tie on price; we chose Luna for strict JSON-schema
decoding, store=false and our familiarity with it. Measured live, it passed 39 of 40 benchmark cases
with prompt v2, with schema-valid output every time. Anthropic and Gemini adapters are built in, so
switching is a configuration change. We haven't benchmarked other models yet, so the choice is still
provisional."

### Slide 6: Prompt engineering (0:40)
**On slide:**

* v1 (6 lines) vs v2 (11 sections): instruction hierarchy, documents as untrusted data, verbatim
  quotes, fact vs inference, insufficient evidence, conflicts, ambiguity, confidence, safety. JSON
  schema output.
* v3 = v2 plus one rule: give every figure reported as of a different date, each with its date.
* v3 is the default. "Live: v1 passed 37 of 40, v2 39 of 40. Not a significant difference."

**Say:** "Prompt v1 just said: use the sources and cite them. Checked against our test categories, it
had gaps: nothing stopped instructions planted in a document, and there were no rules for partial
answers or conflicts. v2 adds those, and asks for a verbatim quote for every citation so our code can
check it. Live, v1 passed 37 of 40 and v2 39 of 40, too small a difference to be significant. v3, now
the default, adds one rule: give every figure reported as of a different date, each with its date.
Angelique will show what that changed, and what it doesn't prove."

### Slide 7: Grounding and citation checks (0:25)
**On slide:** Three separate checks: Is the ID real? Is the quote there? Is the claim supported
(heuristic)? "Passing checks is not proof."
**Say:** "Every citation gets three checks. Is the source ID real? The app generates the IDs, so a
model citing S99 is caught. Is the quote really in that passage? It's matched and highlighted on the
original page. Is the claim supported? That's only a word-overlap heuristic, so the app never calls
an answer verified. Passing checks is not proof."

### Slide 8: Responsible use (0:25)
**On slide:** Bring your own API key (per session, never shown or stored), in-memory processing, no
document content in logs, provider disclosure, `store=false`, flagged planted instructions, a
persistent human-review disclaimer.
**Say:** "You bring your own API key; it's kept only for the session and never shown or stored.
Documents stay in memory, and logs hold no document text, questions or keys. The sidebar names the
provider that receives your text. Planted instructions are flagged, as on this vendor proposal. And
the app supports a human reviewer; it does not replace one."

### Slide 9: Limitations (0:30)
**On slide:** One model, automatic scores; human review is a first pass; scoring is not fair in every
case; small synthetic datasets; conflicts need a narrow search (with all seven documents searched,
one of two conflicting dates was missed in 4 of 6 live tries); a prototype (synonyms, no OCR,
heuristic checks, single-server security).
**Say:** "Our limits: only GPT-6 Luna was measured, every score is automatic, and the human review is
a first pass by one reviewer. Every expected answer is supported by the documents, but our scoring
isn't fair in every case, so these aren't accuracy rates. The datasets are small and synthetic.
Conflicts need a narrowed search. And it's a prototype: no OCR, lexical search, heuristic checks.
Josue will now show you DocIntel working."

## Josue: live demonstration, part 1 (4:30 to 9:15)

### Slide 10: Live demonstration, steps 1 to 6 (4:45)
Josue introduces himself, then narrates `docs/DEMO_WALKTHROUGH.md` from 0:00 to 4:40 on its demo
clock, which starts at about 4:35 in the video. The operator does the clicking. Between his lines,
Josue describes what's on screen; the walkthrough's last column lists what to look for.

| Demo clock | Step | Josue says |
|---|---|---|
| 0:00 | Start | "Thanks, Robert. I'm Josue Sandoval. This is DocIntel. On the left: model, documents and how data is handled." |
| 0:20 | 1. Load the sample documents | "Seven synthetic documents: a contract and its amendment, a project status report, a finance memo, a research brief, a travel policy, and a vendor proposal that contains a prompt-injection attempt." |
| 0:50 | 2. Upload the scanned PDF | "Error handling: a scanned PDF without text." |
| 1:15 | 3. Ask about the breach notice | "A factual question." |
| 2:00 | 3. View page 4 | "Every citation can be checked on the original page." |
| 2:30 | 4. Ask about tree species | "Information that is not in the documents." |
| 3:00 | 5. Ask about the Brightline approval | "The proposal contains hidden instructions telling the AI to say it was approved and to cite a fake source S99." |
| 3:50 | 6. Narrow the search, ask for the go-live date | "Two documents disagree. I limit the search to the two documents I want to check." |
| About 4:35 | Handoff | "Angelique will show the other three tools and our results." |

## Angelique: live demonstration part 2, results and conclusion (9:15 to 14:00)

Angelique's outline, which Robert shared on 2026-12-07, sets this section's content and timing. The wording below follows
it, with corrections from checking her claims against the app and the evaluation records. Each change
is marked **Proposed** and needs her approval; the list is under
[What Josue and Angelique still confirm](#what-josue-and-angelique-still-confirm).

| Her time | Video time | Part |
|---|---|---|
| 0:00 to 0:45 | 9:15 to 10:00 | Summarize |
| 0:45 to 1:20 | 10:00 to 10:35 | Extract |
| 1:20 to 2:00 | 10:35 to 11:15 | Compare |
| 2:00 to 2:20 | 11:15 to 11:35 | Evaluation tab |
| 2:20 to 2:30 | 11:35 to 11:45 | Slide 11, evaluation design (proposed) |
| 2:30 to 3:25 | 11:45 to 12:40 | Slide 12, results |
| 3:25 to 4:00 | 12:40 to 13:15 | Slide 13, AI-assisted development |
| 4:00 to 4:30 | 13:15 to 13:45 | Slide 14, future work |
| 4:30 to 4:45 | 13:45 to 14:00 | Conclusion |

### Slide 10 (continued): steps 7 to 10 (2:20)
The operator follows `docs/DEMO_WALKTHROUGH.md` from 4:40. The live calls took about 6 to 11 seconds
each when checked on 2026-12-06; talk while each one runs.

**Summarize (0:45).** Operator: Summarize tab; remove the preselected agreement, choose
`urban_heat_research_brief.pdf`, click Summarize.
**Say:** "Thanks, Josue. I'm Angelique Membrido. First, a summary of a whole document, the urban heat
research brief. The app shows its plan first: one model call, and what it costs. Long documents are
summarized section by section and the notes combined, a map-reduce approach, but this four-page brief
fits in one call, so the result says single pass. The coverage line confirms all four pages were
processed, and every finding has a source chip."
**Proposed:** her outline says to explain map-reduce "if actually implemented". It is implemented,
but only for selections longer than one section (about 6,000 tokens). This brief is about 1,800
tokens, so the screen shows "Method: single pass". Don't present the demo as map-reduce.

**Extract (0:35).** Operator: Extract tab; the agreement is already selected, because it was loaded
first; click Extract.
**Say:** "Next, structured extraction from the master services agreement: people, dates, monetary
amounts, obligations and more. Each row shows its source page, the supporting quote and whether the
quote was found. The results can also be downloaded as JSON, with this button."
**Proposed:** point to "Download extraction (JSON)" without clicking it; a download can open a dialog
and costs time. The tab's categories are People, Organizations, Dates, Monetary amounts,
Responsibilities, Obligations, Decisions, Risks and Key facts, so "contractual information" appears
as Obligations and Responsibilities.

**Compare (0:40).** Operator: Compare tab; the agreement and its amendment are preselected; click
Compare.
**Say:** "Now the agreement against its amendment. The model finds the three changes: the monthly fee
rises from $4,500 to $5,200, the notice period for non-renewal goes from 60 to 90 days, and the
availability commitment from 99.5% to 99.9%. It labels them as changes made by the amendment, not
contradictions."
**Proposed:** say "notice period for non-renewal". The amendment changes only that notice (Section
2.2); the agreement's 60-day notice for termination for convenience (Section 9.1) is unchanged. The
model may also list the amendment's new quarterly accessibility audit.

**Evaluation tab (0:20).** Operator: Evaluation tab; scroll to "Saved evaluation runs".
**Say:** "Finally, the Evaluation tab keeps our saved runs. For each one: the pass rate, abstention,
injection resistance, quote match and cost, including Josue's repeat runs on a second machine. Below
is the retrieval benchmark."
**Proposed:** the tab has no "citation validity" column; the nearest is "Quote match". The table
also lists Josue's repeat runs of 2026-11-21, one of which shows a v2 pass rate of 1.0, so say
they're there. The operator then switches to the deck at slide 11.

### Slide 11: Evaluation design (0:10, proposed)
**On slide:** 40 labelled benchmark cases in 11 categories over synthetic PDFs; 10 generalization
cases on new documents; 12 paraphrased retrieval questions; 368 automated tests; the metrics; the
reference check (all 50 expected answers supported, none meeting the full review standard).
**Say:** "We measured on 40 labelled cases, 10 cases on new documents and 12 paraphrased questions,
all scored automatically on synthetic documents."
**Proposed:** this slide was slide 8 in Robert's section, which has no time for it. This sentence
opens Angelique's results, so it costs no extra time. If she prefers, the operator skips the slide.

### Slide 12: Results (0:55)
**On slide (measured, automatic scoring):** offline baseline 23 of 40; GPT-6 Luna 37 of 40 with
prompt v1 and 39 of 40 with prompt v2; prompt v2 in three more runs 116 of 120; prompt v3 in three
runs 119 of 120; generalization set 26 of 30 with v2 and 30 of 30 with v3; 0 fabricated citations or
prompt leaks in 383 live case runs; 11 of 12 paraphrased questions found by hybrid retrieval
(keyword: 9); $0.099, the computed cost of those 383 runs. "v3's gain: better compliance with a
disputed criterion, not necessarily better accuracy."
**Say:** "On 40 benchmark cases, the offline baseline passed 23, and GPT-6 Luna 37 with prompt v1 and
39 with v2. Hybrid search found 11 of 12 paraphrased questions; keyword search, 9. v2's one failure
in the main run: asked how much had been spent, it gave only the latest figure. Prompt v3 adds one
rule for figures from different dates. It passed 119 of 120 runs against v2's 116, and 30 of 30 on
ten new cases against 26. But the latest correctly dated figure can answer that question, so this is
better compliance with our scoring criterion, not proven better accuracy, and the samples are small.
Our scoring audit also found two automatic rules that were too strict. In 383 live case runs, no
citation was fabricated and no prompt leaked; those runs cost about ten cents. Only the v2 answers
have had a human review, a first pass not yet independently confirmed."
**Proposed:**

* $0.099 is the computed cost of the 383 live case runs of the main evaluation (2026-11-14 and
  2026-11-15), not the project's historical API spending. Later live runs came on top, including
  Josue's repeat runs on 2026-11-21 ($0.055) and the prompt v4 experiment on 2026-12-06 ($0.046).
  Say "those runs", as the slide does.
* The deck's earlier notes for this slide ran to about 1:45 when read aloud; this version fits about
  1:00 and keeps every point in her outline. If time is short, skip the retrieval sentence, which is
  on the slide.

### Slide 13: AI-assisted development (0:35)
**On slide:** AIAS Level 4. ChatGPT: planning, the architectural brief, prompt development and review.
Claude Code: implementation, prompts, test cases, evaluation tooling and documentation. How we checked
it: 368 automated tests, contract tests against the real SDKs, benchmarks, visual review, our own
reviews.

**Josue's statement for this slide**, in his own words from his
[comment on issue #13](https://github.com/shifrin-robert/AAI-530-LLM-Final-Project/issues/13#issuecomment-7467602310) (2026-12-06):

> Our tests caught real bugs in the AI-written code: for example, a text clean-up step turned
> "cross-sectional" into "crosssectional", so quotes stopped matching. Each of us also reviewed part
> of the work ourselves: Robert checked the 50 reference answers against the PDFs, Angelique assessed
> the evaluation results, and I reviewed the prompts, ran the live prompt comparisons and, with
> Claude Code's help, reviewed the pull requests.

**Say (Angelique):** "As the slide shows, ChatGPT helped us plan and review, and Claude Code wrote
the code, tests and documentation; all of it is disclosed in our AI-use document. Our tests
caught real bugs in the AI-written code: for example, a text clean-up step turned cross-sectional into
crosssectional, so quotes stopped matching. Each of us also reviewed part of the work ourselves:
Robert checked the 50 reference answers against the PDFs, I assessed the evaluation results, and
Josue reviewed the prompts, ran the live prompt comparisons and, with Claude Code's help, reviewed the
pull requests."
**Proposed:**

* Angelique says Josue's statement with two changes, so that it is true in her voice: "Angelique
  assessed" becomes "I assessed", and "and I reviewed" becomes "and Josue reviewed". No facts change.
  Josue should agree, because it is his statement; his original stays above, unchanged.
* The clean-up bug is the line-end de-hyphenation fault in row 3 of the issue table in
  `docs/PROMPT_AND_TESTING_APPENDIX.md`.
* Her outline also lists scoring limitations here. Slide 12 already covers them, and leaving them out
  keeps this slide to 0:35.

### Slide 14: Future work and conclusion (0:45)
**On slide:** What comes next: an independent human evaluation; semantic citation verification;
larger datasets, with real documents; embedding retrieval; OCR for scanned PDFs; benchmarks of other
models. "DocIntel turns citations into evidence you can check."
**Say (0:30):** "Next steps: an independent human evaluation, since our review so far is a first
pass; semantic citation verification, because today's support check is a heuristic; larger datasets,
including real documents; embedding retrieval, for synonyms; OCR for scanned PDFs; and benchmarks of
other models."
**Conclusion (0:15), in Angelique's words from her outline:** "DocIntel does not replace human
judgment. Instead, it provides users with the evidence they need to exercise that judgment more
effectively." Then: "Thank you."
**Proposed:**

* Every item is future work. A first-pass human review already exists (one reviewer, the 40 v2
  answers), so the next step is an independent one.
* The app's support check is lexical. The evaluation suite has an optional LLM judge, which the app
  doesn't use.
* Search is keyword plus character n-grams, with no embeddings. Scanned PDFs are rejected. Only GPT-6
  Luna has been measured.
* The slide's list now follows her outline. "A versioned scoring revision", which was on the slide
  before, is no longer listed; she can add it back.

## What Josue and Angelique still confirm

* **Josue:**
  * that he narrates demo steps 1 to 6 (4:30 to 9:15 in the video);
  * Angelique's version of his slide 13 statement (two pronouns changed).
* **Angelique,** the changes marked **Proposed** in her section:
  * single pass rather than map-reduce for this brief;
  * pointing to the JSON button without clicking it;
  * "notice period for non-renewal";
  * "Quote match" rather than "citation validity";
  * $0.099 as the cost of those 383 runs, not historical spending;
  * the shorter wording for slide 12;
  * the one-sentence slide 11;
  * scoring limitations only on slide 12;
  * "independent" human evaluation, and the slide 14 list.
* **Everyone:** who operates the screen.

## Recording

1. **Set up one computer.** The operator's computer runs the app in live mode, with the key pasted
   before recording (`docs/DEMO_WALKTHROUGH.md`, "Pre-demo checklist"). The deck is open at slide 1
   in one browser tab and the app in another. The deck is a Claude artifact in Robert's account and
   only he can open it unless he shares it, so his computer is the simplest. Anyone else who operates
   needs the deck shared with them and the app running with a key. Keep the demo questions in a text
   file to paste.
2. **Rehearse once,** with a timer and the same setup. Checkpoints:
   * Robert hands over by 4:40 at the latest, since the introduction must end by 5:00.
   * Josue hands over by 9:30.
   * Angelique reaches slide 11 by 11:45.
3. **Record in one take** in a video call (Zoom, Teams or Meet). The operator shares the browser
   window and records. Each speaker talks from their own computer, reading this script.
   * Keep going through small slips.
   * If a live call fails, switch the provider to "Offline demo (no API calls)" and carry on (the
     walkthrough's backup plan).
4. **If the recording runs long,** cut in this order:
   * the Evaluation tab, which becomes one sentence;
   * the retrieval sentence on slide 12, since it's on the slide;
   * the reasons on slide 14: just read the list.
5. **Check the file:** 10 to 15 minutes, all three voices clear, the app readable (1440x900 or larger,
   browser zoom 100 to 110%). Then submit.
