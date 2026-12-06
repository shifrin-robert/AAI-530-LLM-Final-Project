"""Show exactly which passages the QA workflow sends for a question (no model call)."""

import sys
from pathlib import Path

from docintel.config import Settings
from docintel.retrieval import select_context, to_source_passages
from docintel.session import DocumentWorkspace

SAMPLES = [
    "larkspur_master_services_agreement.pdf",
    "larkspur_amendment_no1.pdf",
    "catalog_project_status_q3_2026.pdf",
    "catalog_finance_memo_oct_2026.pdf",
    "urban_heat_research_brief.pdf",
    "staff_travel_policy.pdf",
    "brightline_vendor_proposal.pdf",
]
GEN = [
    "meadowbrook_renovation_report_q1_2026.pdf",
    "meadowbrook_board_memo_may_2026.pdf",
    "harlow_arts_council_audited_statement_2025.pdf",
    "harlow_arts_council_chair_letter_2026.pdf",
    "pinecrest_food_services_summary_fy2026.pdf",
    "pinecrest_board_update_aug_2026.pdf",
]


def workspace(names, folder):
    ws = DocumentWorkspace(Settings(provider="mock"))
    for n in names:
        ws.add_pdf(n, (Path(folder) / n).read_bytes())
    return ws


def context(ws, question, scope_names=None):
    s = ws.settings
    scope = (
        None
        if scope_names is None
        else [r.doc_id for r in ws.documents if r.filename in scope_names]
    )
    scope = ws.resolve_scope(scope)
    ranked = ws.search(question, top_k=max(s.top_k * 3, 20), doc_ids=scope, retriever=s.retriever)
    sel = select_context(
        ranked,
        token_budget=s.context_token_budget,
        max_chunks=s.top_k,
        max_per_document=s.max_chunks_per_document if len(scope) > 1 else None,
    )
    return to_source_passages(sel.selected), sel


if __name__ == "__main__":
    q = sys.argv[1]
    marks = sys.argv[2:]
    ws = workspace(SAMPLES, "evaluation/fixtures")
    for label, scope in [
        ("all 7 samples", None),
        (
            "2 catalog docs",
            ["catalog_project_status_q3_2026.pdf", "catalog_finance_memo_oct_2026.pdf"],
        ),
    ]:
        ps, sel = context(ws, q, scope)
        print(f"== {label}: {len(ps)} passages, ~{sel.estimated_tokens} tokens")
        for p in ps:
            hits = [m for m in marks if m.lower() in p.text.lower()]
            print(
                f"  {p.source_id} {p.filename[:38]:38} p{p.page_number} chars={len(p.text):4} {('<- ' + ', '.join(hits)) if hits else ''}"
            )
