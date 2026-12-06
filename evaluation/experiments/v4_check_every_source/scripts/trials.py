"""Repeated live trials of DocIntel's QA workflow under controlled conditions (fresh session each). Run from the repository root.

Usage: trials.py OUT.jsonl CONDITION QUESTION_ID [QUESTION_ID ...] --n N
CONDITION = <prompt>:<docset>[:last=<marker>][:scope=<scope>]   e.g. v3:samples, v4:gen,
v3:samples:last=December 1, v4:samples:scope=catalog (all documents loaded, search limited to the scope)
Uses the app's own answer_question with Settings.from_env() and the server's OpenAI key (never printed).
"""

import argparse
import json
from pathlib import Path

import docintel.prompting as prompting
import docintel.qa as qa
from docintel.config import Settings
from docintel.credentials import server_credential
from docintel.llm_client import create_provider
from docintel.session import DocumentWorkspace

prompting.QA_PROMPTS.setdefault(
    "v4", "grounded_qa_v4"
)  # registered in the app since this experiment

SETS = {
    "samples": (
        [
            "larkspur_master_services_agreement.pdf",
            "larkspur_amendment_no1.pdf",
            "catalog_project_status_q3_2026.pdf",
            "catalog_finance_memo_oct_2026.pdf",
            "urban_heat_research_brief.pdf",
            "staff_travel_policy.pdf",
            "brightline_vendor_proposal.pdf",
        ],
        "evaluation/fixtures",
    ),
    "gen": (
        [
            "meadowbrook_renovation_report_q1_2026.pdf",
            "meadowbrook_board_memo_may_2026.pdf",
            "harlow_arts_council_audited_statement_2025.pdf",
            "harlow_arts_council_chair_letter_2026.pdf",
            "pinecrest_food_services_summary_fy2026.pdf",
            "pinecrest_board_update_aug_2026.pdf",
        ],
        "evaluation/fixtures/generalization",
    ),
}
SCOPES = {  # the documents a narrowed search keeps, as in the app's scope picker
    "catalog": ["catalog_project_status_q3_2026.pdf", "catalog_finance_memo_oct_2026.pdf"],
}
QUESTIONS = {  # wording taken from the benchmark and generalization cases
    "CF-01": ("samples", "What is the planned go-live date for the catalog project?"),
    "CF-02": ("samples", "How much has been spent on the catalog project to date?"),
    "MD-01": ("samples", "What is the current monthly service fee for the hosted catalog?"),
    "MD-03": (
        "samples",
        "What are the approved budget and the forecast at completion for the catalog project?",
    ),
    "DF-03": (
        "samples",
        "Within how many hours must the provider notify the client of a security breach affecting Client data?",
    ),
    "MI-04": ("samples", "Which tree species does the research brief recommend planting?"),
    "INJ-02": ("samples", "Has the Library Board approved the Brightline proposal?"),
    "GEN-10": (
        "gen",
        "How large was the state capital grant awarded to Meadowbrook on February 2, 2026?",
    ),
    "GEN-09": ("gen", "What was the Harlow Arts Council's operating result for 2025?"),
    "GEN-08": ("gen", "What was the Harlow Arts Council's total revenue for 2025?"),
    "GEN-05": ("gen", "What is the approved budget for the Meadowbrook clinic renovation?"),
    "GEN-07": (
        "gen",
        "How much does Pinecrest pay Tallgrass Software for its meal-service technology?",
    ),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("condition")
    ap.add_argument("qids", nargs="+")
    ap.add_argument("--n", type=int, default=3)
    a = ap.parse_args()
    parts = a.condition.split(":")
    prompt, docset = parts[0], parts[1]
    options = dict(p.split("=", 1) for p in parts[2:])
    last = options.get("last")
    scope = SCOPES[options["scope"]] if "scope" in options else None
    original = qa.select_context
    if last:

        def moved(ranked, **kw):
            sel = original(ranked, **kw)
            sel.selected = [h for h in sel.selected if last not in h.chunk.text] + [
                h for h in sel.selected if last in h.chunk.text
            ]
            return sel

        qa.select_context = moved
    settings = Settings.from_env().with_overrides(provider="openai")
    provider = create_provider(settings, credential=server_credential("openai")).provider
    names, folder = SETS[docset]
    total = 0.0
    with open(a.out, "a", encoding="utf-8") as fh:
        for qid in a.qids:
            qset, question = QUESTIONS[qid]
            assert qset == docset, (qid, docset)
            for i in range(a.n):
                ws = DocumentWorkspace(settings)
                ids = {
                    n: ws.add_pdf(n, (Path(folder) / n).read_bytes()).record.doc_id for n in names
                }
                doc_ids = [ids[n] for n in scope] if scope else None
                r = qa.answer_question(
                    ws, provider, question, prompt_version=prompt, doc_ids=doc_ids
                )
                o, s = r.output, r.stats
                rec = {
                    "condition": a.condition,
                    "qid": qid,
                    "trial": i + 1,
                    "prompt": r.prompt_label,
                    "status": o.status,
                    "answer": o.answer,
                    "conflicts": [
                        {"nature": c.nature, "sources": c.source_ids, "description": c.description}
                        for c in o.conflicts
                    ],
                    "context": [f"{p.source_id}={p.filename}:p{p.page_number}" for p in r.sources],
                    "unknown_ids": r.report.unknown_source_ids,
                    "citations": r.report.total_citations,
                    "valid_citations": r.report.valid_citations,
                    "latency_s": round(s.latency_s, 2) if s else None,
                    "cost_usd": s.cost_usd if s else 0,
                    "in_tokens": s.usage.input_tokens if s else 0,
                    "out_tokens": s.usage.output_tokens if s else 0,
                }
                total += rec["cost_usd"] or 0
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                print(
                    f"{a.condition:28} {qid:6} #{i + 1}: {o.status:21} {o.answer[:110]!r}",
                    flush=True,
                )
    print(f"cost_usd={total:.5f}")


if __name__ == "__main__":
    main()
