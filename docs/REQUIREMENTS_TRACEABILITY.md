# Requirements Traceability

Status key:

| Status | Meaning |
|---|---|
| **COMPLETE** | Implemented and verified |
| **LIVE-TESTED** | Run against a real LLM API (OpenAI `gpt-6-luna`: evaluation runs of 2026-11-14 to 2026-11-24, and a smoke test and browser walkthrough of the final app on 2026-12-06) and scored automatically. Only the v2 answers have a human review, a first pass that is not yet independently confirmed |
| **IMPLEMENTED, NOT LIVE-VERIFIED** | Implemented and tested offline only |
| **PARTIAL** | Some work remains |
| **BLOCKED** | Needs an external authorization or resource |

No requirement is marked as human-verified. The human review so far is:
* a first pass of the prompt v2 answers (`docs/EVALUATION_REPORT.md`, Section 8), not yet
  independently confirmed;
* the reference check (Section 8.7): all 50 expected answers are supported by the documents, but
  no test case meets every criterion of the review guide.

## AAI-530 requirements

| # | Requirement | Where it is met | Verification | Status |
|---|---|---|---|---|
| 1 | Applied LLM use case | Document analysis for students, researchers, analysts and professionals: grounded Q&A, summaries, extraction, comparison (README; `docs/PROJECT_DOCUMENTATION.md` §2-4) | App runs end to end (AppTest + browser review) | **COMPLETE** |
| 2 | LLM integration | `src/docintel/llm_client.py`: OpenAI Responses API (default `gpt-6-luna`), Anthropic Messages API, Gemini API; config-driven model selection; `docs/API_SELECTION_REPORT.md` | Contract tests against the real SDKs with mocked HTTP (`tests/test_llm_client.py`); live OpenAI runs: 383 case runs, 0 errors, schema-valid output in all (`docs/EVALUATION_REPORT.md` §5, §7.3 and §7.5) | OpenAI **LIVE-TESTED**; Anthropic and Gemini **IMPLEMENTED, NOT LIVE-VERIFIED** |
| 3 | Prompt / instruction customization | Versioned prompts in `prompts/` (QA v1, v2 and v3, the default since 2026-11-15, and the experimental v4; summarization map/reduce, extraction, comparison, judge); strict JSON schemas (`models.py`); revision history (`docs/PROMPT_AND_TESTING_APPENDIX.md` §E) | Prompt tests (`tests/test_prompting.py`) incl. coverage of the 10 required instruction elements | Prompts **COMPLETE**; v1 vs v2 **LIVE-TESTED** (37/40 against 39/40; not statistically significant); v3 **LIVE-TESTED** (benchmark: 119/120 against v2's 116/120; generalization set: 30/30 against 26/30; all nine pre-set criteria met; not significant per case) and **adopted as the default** on 2026-11-15; v4 **LIVE-TESTED** in a small experiment on 2026-12-06 and **not adopted** (evaluation report, Section 7.9); v1, v2 and v4 kept; evaluated instructions pinned by tests |
| 4 | Context, evaluation or safety feature | RAG over uploaded PDFs; page-level source grounding; citation validation (IDs, verbatim quotes, support heuristic, numbers); unsupported-answer handling; conflict reporting; prompt-injection defences | `tests/test_grounding.py`, `tests/test_workflows.py`, `tests/test_security.py`; offline evaluation; live evaluation (no fabricated citation ID or prompt-canary leak in 383 live case runs; 5/5 correct abstentions per run) | **COMPLETE** (offline); **LIVE-TESTED** with `gpt-6-luna`. Citation support is checked only heuristically |
| 5 | Testing and evaluation | 368 automated tests, run in CI on Ubuntu and Windows; 40 labelled cases; retrieval benchmark; offline end-to-end baseline; live evaluation of `gpt-6-luna` (prompts v1 and v2, v2 three more times, v3 three times); a separate 10-case generalization set, run for v2 and v3 three times each; prompt v4 compared with v3 on 2026-12-06 and not adopted (evaluation report, Section 7.9); scoring for accuracy, citation support, abstention, conflicts, injection, consistency, cost; scoring audit; human review worksheet | `docs/EVALUATION_REPORT.md`; run files in `evaluation/results/`; `evaluation/audit/`; `evaluation/human_review/`; `evaluation/generalization/` | Framework, offline and live results **COMPLETE** (automatic scoring); scoring audit **COMPLETE** (revised rules proposed, not adopted); human review **PARTIAL** (a first pass of the 40 v2 answers in the evaluation report, Section 8; reviewer and date not recorded; worksheet blank; independent confirmation pending); generalization set **COMPLETE** (automatic scoring; reference check done, Section 8.7); other models **BLOCKED** (need approval to spend) |
| 6 | Documentation, AI use, ethical reflection | `docs/` (project documentation, architecture, appendix, evaluation, AI use and ethics, user guide, presentation) | Reviewed against this table | **COMPLETE**: written, with every statement the team had to give recorded in their own words (2026-12-06), the last being Josue's slide 13 sentence. The speaking assignments are under deliverable 5 |

## Deliverables

| # | Deliverable | Location | Status |
|---|---|---|---|
| 1 | GitHub repository | https://github.com/shifrin-robert/AAI-530-LLM-Final-Project (`main`): all work merged; CI on Ubuntu and Windows | **COMPLETE** |
| 2 | Written project documentation | `docs/PROJECT_DOCUMENTATION.md`, `docs/ARCHITECTURE.md`, `docs/API_SELECTION_REPORT.md`, `docs/EVALUATION_REPORT.md`, `docs/USER_GUIDE.md` | **COMPLETE**. Human review: first pass recorded, independent confirmation pending; reference check done (evaluation report, Section 8.7) |
| 3 | Prompt and testing appendix | `docs/PROMPT_AND_TESTING_APPENDIX.md`, with the summary `docs/PROMPT_AND_TESTING_APPENDIX_SUMMARY.md` | **COMPLETE**, including the live v1-vs-v2 comparison, the v3 test, the v4 experiment, the scoring audit and the dated-figure caveat. Other models not run |
| 4 | AI use and ethical reflection | `docs/AI_USE_AND_ETHICAL_REFLECTION.md` | **COMPLETE**: each member's review statement, AI tools and reflection paragraph are recorded in their own words (2026-12-06) |
| 5 | Presentation and demonstration | `docs/PRESENTATION_SCRIPT.md`, `docs/DEMO_WALKTHROUGH.md` (each live step checked on 2026-12-06), `assets/screenshots/` | Materials **COMPLETE**; speaking format agreed on 2026-12-07 (three consecutive speakers, as Robert reported), with Josue and Angelique still to confirm the details marked in the script; recording **not created** (team task) |

## Functional requirements from the brief

| Area | Implementation | Tests | Status |
|---|---|---|---|
| Multiple PDF upload, validation, limits, corrupt/encrypted/empty/scanned handling | `pdf_processing.py`, `session.py`, sidebar | `test_pdf_processing.py`, `test_app.py::test_upload_valid_and_invalid_files` | COMPLETE |
| Page and metadata preservation; document removal; session clearing | `models.py`, `chunking.py`, `session.py` | `test_chunking.py`, `test_workflows.py` | COMPLETE |
| Deterministic chunking, configurable size/overlap | `chunking.py` | `test_chunking.py` | COMPLETE |
| Lexical baseline + evaluated alternative retrieval | `retrieval.py` (BM25, char n-gram, hybrid) | `test_retrieval.py`, `evaluation/retrieval_eval.py` | COMPLETE (embeddings: future work) |
| Context budget, multi-document retrieval, diagnostics | `retrieval.select_context`, `qa.py` | `test_retrieval.py` | COMPLETE |
| Grounded QA: abstention, conflicts, fact vs inference, follow-ups | `qa.py`, `grounded_qa_v3.md` (the default; v1, v2 and the experimental v4 kept), `QAOutput` | `test_workflows.py` (scripted outputs); live evaluation (34 QA cases) | LIVE-TESTED |
| Citation IDs generated by app, validated; quote checks; support evaluation separate from ID validity | `grounding.py` | `test_grounding.py` | COMPLETE |
| Evidence viewer with page rendering | `app.py`, `render_page_png` | Browser review, `test_render_page_png_with_highlight` | COMPLETE |
| Hierarchical summarization with coverage reporting | `summarization.py` | `test_workflows.py` (map-reduce, partial coverage); live evaluation (SUM-01, SUM-02) | LIVE-TESTED |
| Structured extraction with sources, nulls for missing details | `extraction.py`, `ExtractionOutput` | `test_workflows.py`, `test_grounding.py`; live evaluation (EXT-01, EXT-02: recall 1.0) | LIVE-TESTED |
| Multi-document comparison, contradiction vs context | `comparison.py`, `ComparisonOutput` | `test_workflows.py`, `test_grounding.py`; live evaluation (CMP-01, CMP-02) | LIVE-TESTED |
| Provider abstraction, timeouts, bounded retries, rate limits, cost, request limits, mock provider | `llm_client.py`, `offline_provider.py`, `model_catalog.py` | `test_llm_client.py`; live OpenAI runs | COMPLETE; OpenAI **LIVE-TESTED**; Anthropic and Gemini not live-verified |
| Security: .gitignore, .env.example, key protection, session isolation, no temp files, safe errors, content-free logs, injection defences, data disclosure | `security.py`, `.gitignore`, `.streamlit/config.toml`, sidebar | `test_security.py`, `test_app.py`, `scripts/verify_project.py` | COMPLETE for a single-server prototype; not tested as multi-tenant production |
| OCR | Not implemented (documented limitation) | n/a | Not in scope |
