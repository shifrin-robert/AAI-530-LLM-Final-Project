# DocIntel AI

Ask questions about your PDFs and see the exact passages behind every answer.

DocIntel AI is a document intelligence assistant built for AAI-530 (Large Language Model Engineering).
Upload PDFs, then ask questions, summarize, extract structured information and compare documents.
Every answer cites passages from your documents, and the app independently checks each citation and
highlights the quoted words in the source, down to the original PDF page.

![Answer with highlighted evidence](assets/screenshots/01_ask_answer_with_evidence.png)

*Screenshots in this README were captured from the running app in **offline demo mode** (no API key),
where answers are sentences copied by a keyword method, not written by an AI model. They show the
interface, citations and checks, not LLM answer quality.*

## The problem

Contracts, reports, policies and research papers are long, and the facts people need are scattered
across pages and documents. A general chatbot answers fluently but does not show its sources, may
invent figures, cannot tell an amended term from a contradiction, and can be steered by instructions
hidden in a document. DocIntel keeps every answer tied to checkable evidence and says when the
documents do not contain an answer.

**Intended users:** students, researchers, analysts and business professionals who need to
understand long documents and verify what they will act on.

## Features

* **Grounded Q&A** with follow-up questions: answers only from your documents, with page-level
  citations, a status (answered, partly answered, not found, sources disagree), conflicts labelled as
  real contradictions or context differences, and facts separated from inferences.
* **Evidence panel:** cited passages with the quoted words highlighted; one click renders the original
  PDF page with the quote highlighted.
* **Citation checks:** every cited source ID must have been provided, every quote is matched against
  its passage, and a support heuristic checks the claim's terms and numbers. The app reports these
  checks honestly and never calls an answer "verified".
* **Summaries** (executive, detailed, findings, dates, action items, obligations, risks) using
  section-by-section map-reduce for long documents, with a page-coverage report.
* **Structured extraction** of people, organizations, dates, amounts, responsibilities, obligations,
  decisions, risks and key facts, each with source and quote; JSON download.
* **Comparison** of two to four documents: conflicts, numerical discrepancies, important changes,
  deadline differences, one-sided content and similarities.
* **Safety:** documents are treated as untrusted data; instruction-like text is flagged; fabricated
  citations and prompt leaks are detected; uploads are validated; no document leaves the session
  except the passages sent to the chosen model provider.
* **Model choice:** OpenAI (default), Anthropic or Google Gemini via configuration, plus an offline
  mode that needs no key.
* **Evaluation suite:** 40 labelled cases, a retrieval benchmark, a cost-guarded live evaluation
  with GPT-6 Luna (scored automatically), a scoring audit, a separate 10-case generalization set and
  a human review worksheet. The default question-answering prompt is v3.

| Prompt-injection document, flagged | Cited page with highlight |
|---|---|
| ![Injection flagged](assets/screenshots/03_injection_flagged_source.png) | ![Cited page](assets/screenshots/02_cited_page_highlight.png) |
| **Summary with coverage report** | **Structured extraction** |
| ![Summary](assets/screenshots/04_summary.png) | ![Extraction](assets/screenshots/05_extraction.png) |

## How it works

```text
PDF -> validate -> extract text per page (PyMuPDF, in memory) -> remove repeated headers/footers
    -> page-aware chunks -> hybrid search index (BM25 + character n-grams)
question -> retrieve top passages within a token budget -> versioned prompt with passages as
    untrusted <source id="S1" page="2"> blocks -> LLM returns schema-validated JSON with verbatim
    quotes -> citation checks -> answer + highlighted evidence
```

No database, vector store or agent framework: one Python package (`src/docintel`) and a Streamlit UI.
Details: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Model and API selection

| | |
|---|---|
| Provisional default | OpenAI `gpt-6-luna` (Responses API, strict JSON schema, `store=false`, reasoning effort `low`) |
| Price | USD 0.10 input / 0.50 output per million tokens; about **$0.15 per 100 typical requests** |
| Alternatives implemented | Anthropic `claude-haiku-5-5`, Google `gemini-3.1-flash-lite`, offline extractive baseline |
| Status | Chosen from official documentation (2026-11-13); **not yet benchmarked live** |

The comparison of 11 models, prices, data policies and the decision rule is in
[docs/API_SELECTION_REPORT.md](docs/API_SELECTION_REPORT.md).

## Installation

Requires Python 3.11 or newer (developed and tested on Python 3.14.4, macOS).

```bash
git clone https://github.com/shifrin-robert/AAI-530-LLM-Final-Project.git
cd AAI-530-LLM-Final-Project
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

On Windows, activate with `.venv\Scripts\activate`. Optional providers:
`pip install -e ".[anthropic,gemini]"`. To reproduce the exact tested environment instead:
`pip install -r requirements-lock.txt` followed by `pip install -e . --no-deps`.

## API keys: bring your own

DocIntel does not come with an API key. Each user enters their own key in the app, and **all usage is
billed to the account that owns the key**. Without a key, the app runs in offline demo mode.

1. **Get a key** from one provider (only one is needed):

   | Provider | Create a key at | Usage is billed to |
   |---|---|---|
   | OpenAI (default) | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) | Your OpenAI organization |
   | Anthropic | [platform.claude.com/settings/keys](https://platform.claude.com/settings/keys) | Your Claude Console organization |
   | Google Gemini | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) | The Google Cloud project linked to the key |

   Set a spend limit before you start. The
   [live evaluation guide](docs/LIVE_EVALUATION_GUIDE.md) shows how for OpenAI. Gemini's free tier
   isn't billed, but Google may use free-tier inputs to improve its products, so use it only with
   documents you are allowed to share.
2. **Enter the key in the app.** Run the app, choose the provider and model in the sidebar, paste the
   key into **Your ... API key** and select **Use this key**.
3. **Check it (optional).** **Check key** sends one model-information request. It generates no text,
   so it uses no tokens, but it counts toward the provider's rate limits.
4. **Remove it** with **Remove key**, **Clear everything**, or by closing the tab.

How keys are handled:

* **Where the key lives:** only in your browser session's memory on the server, used only for the
  provider you entered it for.
* **Where it never goes:** disk, `.env`, logs, URLs, browser storage and evaluation results. Other
  users of the same app can't see or use it, and the app never shows it again.
* **What the sidebar shows:** the active provider and model and whose key is in use, never the key
  itself.
* **Server keys are ignored by default.** In the default mode (`DOCINTEL_KEY_MODE=byok`), the app
  never uses keys found on the server, so a deployment can't spend the developer's credit by accident.
* **Deployment requirements:** keys travel from the browser to the server, so a hosted deployment
  must use HTTPS. Keys stay in server memory while the session is open, so use only a deployment
  whose operator you trust.

**Running it only for yourself (owner mode).** On your own computer you can skip pasting the key: put
it in `.env` and turn on owner mode.

```bash
cp .env.example .env
```

```text
DOCINTEL_KEY_MODE=owner
OPENAI_API_KEY=your-key-here
```

In owner mode, every session without its own key uses this key, billed to you.
* Use it only on your own computer, or for a private deployment whose users you have authorized to
  spend on your account. Never use it for a shared or public deployment.
* `.env` is git-ignored; never commit keys.
* The command-line evaluation runner also reads keys from `.env`, and only calls a paid API with
  `--allow-paid`.

All other settings are documented in [.env.example](.env.example).

## Run the app

```bash
streamlit run app.py
```

Then open http://localhost:8501 and click **Load sample documents** to try every feature with the
synthetic documents. Without a key the answers come from offline demo mode; enter your key in the
sidebar to use a hosted model. See the [user guide](docs/USER_GUIDE.md).

## Tests and checks

```bash
python -m pytest
```

All 368 tests run offline in a few seconds: no network access, API keys or charges. Provider adapters
are tested against the real SDKs with mocked HTTP; the UI is tested headlessly with Streamlit's
AppTest.

GitHub Actions (`.github/workflows/ci.yml`) runs the suite and the project audit below on Ubuntu and
Windows:
* when it runs: every pull request and every push to `main`;
* what it adds: a Linux startup check of the app in offline demo mode;
* what it doesn't need: API keys. None are configured, so it never calls a paid API.

```bash
python scripts/verify_project.py
```

The audit script runs linting, format checks, the tests, a secret scan and a check that no
`.env` files or non-synthetic PDFs would be committed.

## Evaluation

```bash
python -m evaluation.retrieval_eval
```

```bash
python -m evaluation.evaluation_runner --provider mock
```

These two run offline and for free. Live runs need a key and explicit permission to spend.
Set up the key and a hard spend limit with the
[live evaluation guide](docs/LIVE_EVALUATION_GUIDE.md) first:

```bash
python -m evaluation.evaluation_runner --provider openai --model gpt-6-luna --allow-paid --max-cost-usd 1
```

Results are written to `evaluation/results/` and reported in
[docs/EVALUATION_REPORT.md](docs/EVALUATION_REPORT.md). The live evaluation ran on 2026-11-14 and
2026-11-15 with GPT-6 Luna and cost $0.099 in total, computed from the token counts the API returned.

| Benchmark run (40 labelled cases) | Passed | Kind of result |
|---|---|---|
| Offline extractive baseline (not an LLM) | 23 / 40 | Measured offline, automatic scoring |
| GPT-6 Luna, prompt v1 | 37 / 40 | Live, automatic scoring |
| GPT-6 Luna, prompt v2 (the previous default) | 39 / 40 | Live, automatic scoring |
| GPT-6 Luna, prompt v2, three repeats | 116 / 120 | Live, automatic scoring |
| GPT-6 Luna, prompt v3 (the default), three runs | 119 / 120 | Live, automatic scoring |

| Generalization set (10 new cases, 3 runs per prompt) | Prompt v2 | Prompt v3 |
|---|---|---|
| All case runs | 26 / 30 | 30 / 30 |
| Spending reported on two dates (2 cases) | 2 / 6 | 6 / 6 |
| Current and historical figures, revised budgets, compatible figures, contradictions (8 cases) | 24 / 24 | 24 / 24 |

These are automatic scores on synthetic test documents written for this project. They are not
human judgements, and they don't measure accuracy on arbitrary documents: a 30/30 here means only
that every automatic check passed on these 10 cases.

* **Citation support** is a word-overlap heuristic, not a semantic check.
* **Human review:** a first-pass qualitative review of the 40 prompt v2 answers of 2026-11-14 is in
  the evaluation report, Section 8 (added on 2026-12-05). It is not yet independently confirmed:
  * Angelique has confirmed that she made it and how, and that she made it on December 1, 2026,
    with assistance from ChatGPT (her comment on issue #13);
  * the worksheet in `evaluation/human_review/` is still blank.

  The steps to finish it are in [docs/HUMAN_REVIEW_GUIDE.md](docs/HUMAN_REVIEW_GUIDE.md).

  Every other answer is scored automatically only: v1, v3, the replication runs and the
  generalization set.
* **Reference check:** all 50 expected answers are supported by the source documents, but none of
  the 50 test cases meets every criterion of the review guide, mainly because answers are scored by
  text-fragment matching. That judges the test cases, not the model's accuracy (evaluation report,
  Section 8.7).
* **Prompts:** v1 and v2 do not differ significantly on 40 cases.
* **Scoring audit** (`python -m evaluation.scoring_audit`): it found two automatic rules stricter
  than the cases' own criteria, for conflicts and for quoted injections. It re-scores the saved
  answers with proposed revisions without changing any result file.
* **Prompt v3 is the default** (since 2026-11-15). It is v2 plus one rule for figures reported as
  of different dates.
  * It passed CF-02 in 3 of 3 runs, and the same kind of case on new documents (2 of 6 runs with
    v2, 6 of 6 with v3). CF-02 was v2's one remaining failure under the original benchmark
    criterion. That criterion's fairness is disputed, because the latest correctly dated spending
    figure can answer the question. v3's gain therefore shows better compliance with the existing
    scoring criterion, not necessarily better factual accuracy.
  * No case did worse, and all nine adoption criteria set before the runs were met.
  * The differences are not statistically significant on samples this small, and repeated runs of
    the same cases are not independent.
  * v1, v2 and the experimental v4 remain selectable in the app and the runner.
  * A local `.env` copied from an older `.env.example` may still set
    `DOCINTEL_QA_PROMPT_VERSION=v2`. Change it to `v3` or remove the line.
* **Prompt v4 was tested and not adopted** (2026-12-06). It is v3 plus one rule: before answering,
  check every source for other values of what the question asks.
  * With all seven sample documents in scope, it gave both conflicting go-live dates in 10 of 10
    tries, against 4 of 10 for v3 (Fisher's exact test p = 0.011).
  * On MD-02, a contract question, it said that notice of non-renewal must be written in only 2 of
    10 tries, against 10 of 10 for v3 (p = 0.0007): a completeness regression.
  * Both results come from a small, targeted experiment: one model, one day, 10 tries per
    question. They do not show that either prompt is better overall.
  * v3 stays the default, and v4 stays selectable as an experimental prompt. The answers were read
    by Claude Code, not a person
    ([experiment](evaluation/experiments/v4_check_every_source/README.md);
    [evaluation report, Section 7.9](docs/EVALUATION_REPORT.md)).

## Repository structure

```text
app.py                       Streamlit interface
src/docintel/                Application package
  config.py                  Settings from environment variables and .env
  credentials.py             Bring your own key: per-session key store, key precedence
  model_catalog.py           Model IDs and verified prices
  models.py                  Data records and strict LLM output schemas
  pdf_processing.py          Validation, extraction, normalization, page rendering
  chunking.py                Page-aware deterministic chunking
  retrieval.py               BM25, character n-grams, hybrid, context selection
  prompting.py               Versioned prompt loading and rendering
  llm_client.py              Provider interface, OpenAI/Anthropic/Gemini adapters, retries, cost
  offline_provider.py        Offline extractive baseline
  grounding.py               Citation validation
  qa.py, summarization.py, extraction.py, comparison.py   Task workflows
  session.py, security.py, workflow_utils.py
prompts/                     Versioned prompt templates (QA v1, v2, v3 (default) and v4 (experimental), summary, extraction, comparison)
tests/                       368 automated tests (offline)
evaluation/                  Fixtures, labelled cases, runners, scoring, scoring audit, results, review worksheet,
                             generalization set
scripts/                     Cost estimate and project audit
.github/workflows/ci.yml     CI: tests and project audit on Ubuntu and Windows
docs/                        Documentation, appendix, evaluation, ethics, presentation materials
assets/screenshots/          Screenshots of the running app (offline demo mode)
```

## Documentation

| Document | Contents |
|---|---|
| [Project documentation](docs/PROJECT_DOCUMENTATION.md) | Full write-up (problem to conclusion) |
| [Architecture](docs/ARCHITECTURE.md) | Pipeline, modules, design decisions |
| [API selection report](docs/API_SELECTION_REPORT.md) | Providers, models, prices, data handling, decision |
| [Prompt and testing appendix](docs/PROMPT_AND_TESTING_APPENDIX.md) | Prompts, versions, schemas, cases, outputs, iterations |
| [Evaluation report](docs/EVALUATION_REPORT.md) | Method, offline and live results, scoring audit, human review status |
| [Live evaluation guide](docs/LIVE_EVALUATION_GUIDE.md) | API key, spend limits and staged live runs |
| [BYOK security review](docs/BYOK_SECURITY_REVIEW.md) | How API keys could leak, what prevents it, tests, limits |
| [AI use and ethical reflection](docs/AI_USE_AND_ETHICAL_REFLECTION.md) | AI tools, verification, risks |
| [User guide](docs/USER_GUIDE.md) | How to use every feature |
| [Presentation script](docs/PRESENTATION_SCRIPT.md), [demo walkthrough](docs/DEMO_WALKTHROUGH.md) | Recorded presentation materials |
| [Requirements traceability](docs/REQUIREMENTS_TRACEABILITY.md) | Course requirements mapped to evidence |
| [Team contributions](docs/TEAM_CONTRIBUTIONS.md) | Editable contribution record |
| [Human review guide](docs/HUMAN_REVIEW_GUIDE.md) | What is left of the human review, who does each step, and the fields the team must confirm |

## Known limitations

* Live LLM behavior is measured for one model (`gpt-6-luna`) on 50 synthetic cases, scored
  automatically. Only the v2 answers have a human review, and it is a first pass, not yet
  confirmed. Prompt v3's gain on dated figures rests on three
  similar cases (CF-02, GEN-01, GEN-02).
* The automatic scores are unchanged, but a team member's check found none of the 50 test cases
  fully fair to the model: text-fragment matching can pass a wrong figure that contains the right
  one, or fail correct wording (evaluation report, Section 8.7).
* Lexical retrieval misses pure synonyms; embeddings are the planned next step.
* No OCR for scanned pages; complex tables may extract imperfectly.
* The citation support check is a heuristic, and the injection filter cannot catch every attack.
* Conflict detection was measured with each test case's own documents in scope. In a live check with
  all seven sample documents in scope, the model gave only one of the two conflicting go-live dates in
  4 of 6 tries, although the passage with the other date was retrieved and sent to it. Limit the
  search to the documents concerned ([evaluation report, Section 7.8](docs/EVALUATION_REPORT.md)).
  The experimental prompt v4 fixed this case but was not adopted, because it left out a contract
  condition in another (Section 7.9).
* Small synthetic evaluation set; results will not transfer directly to long real documents.
* A single-server prototype: no authentication or multi-tenant hardening. Per-session key isolation
  is tested, but users' keys sit in the server's memory, so users must trust the operator.

## Security and privacy

Uploaded files stay in the browser session's memory and are never written to disk, cached across
sessions, logged or committed. With a hosted model, the question and the retrieved passages are sent
to the provider shown in the sidebar (OpenAI requests use `store=false`). Do not upload confidential
documents unless your organization allows that provider. API keys follow the bring-your-own-key
rules above. The review of how keys could leak, and the tests that guard against it, are in
[docs/BYOK_SECURITY_REVIEW.md](docs/BYOK_SECURITY_REVIEW.md). Shared caches, global objects, the process
environment and SDK client construction are all covered. Only synthetic sample documents are
included in this repository.

## AI-use disclosure

This project is at AIAS Level 4. ChatGPT supported planning, specification and review; Claude Code
(Anthropic) implemented the application, tests, evaluation tooling and documentation under human
direction. Details and the team's verification record:
[docs/AI_USE_AND_ETHICAL_REFLECTION.md](docs/AI_USE_AND_ETHICAL_REFLECTION.md).

## Team

The three members are equally recognized contributors. These are their proposed responsibilities,
listed alphabetically by surname; the verified record is in
[docs/TEAM_CONTRIBUTIONS.md](docs/TEAM_CONTRIBUTIONS.md).

* **Angelique Membrido, also known as Marie:** evaluation, testing, safety and limitations.
* **Josue Sandoval:** prompt engineering and testing.
* **Robert Shifrin:** architecture, integration and repository coordination.

## Future improvements

Confirm the human review (fill in the worksheet, add a second reviewer); extend the generalization set with team-written cases and real
documents; benchmark other models; add embedding
retrieval; optional OCR; semantic citation checking; a larger independent evaluation set; prompt caching and streaming; authentication
for multi-user deployment.
