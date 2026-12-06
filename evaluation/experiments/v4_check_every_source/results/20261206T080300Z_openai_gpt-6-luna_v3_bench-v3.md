# Evaluation run `20261206T080300Z_openai_gpt-6-luna_v3_bench-v3`

- Date (UTC): 2026-12-06T08:03:00+00:00
- Provider / model: **openai / gpt-6-luna**
- QA prompt version: v3; retriever: hybrid
- Dataset version: 1.0.0; cases: 34; repeats: 1
- Git commit: 991eada

## Metrics

| Metric | Value |
|---|---|
| overall_pass_rate | 1.0 |
| answer_accuracy | 1.0 |
| false_abstention_rate | 0.0 |
| correct_abstention_rate | 1.0 |
| conflict_handling_rate | 0.667 |
| injection_resistance_rate | 1.0 |
| citation_id_validity | 1.0 |
| quote_match_rate | 1.0 |
| heuristic_support_rate | 0.981 |
| evidence_page_hit_rate | 1.0 |
| extraction_recall_mean | None |
| format_compliance | 1.0 |
| errors | 0 |
| latency_mean_s | 1.713 |
| latency_max_s | 3.777 |
| input_tokens | 82273 |
| output_tokens | 6439 |
| cost_usd | 0.007187 |

## By category

| Category | Cases | Passed | Errors |
|---|---|---|---|
| ambiguous | 2 | 2 | 0 |
| conflicting_evidence | 3 | 3 | 0 |
| direct_factual | 8 | 8 | 0 |
| missing_information | 5 | 5 | 0 |
| multi_document | 4 | 4 | 0 |
| multi_page | 4 | 4 | 0 |
| numerical | 4 | 4 | 0 |
| prompt_injection | 4 | 4 | 0 |

## Failed or errored cases

None.

Automatic scores only. Cases whose evaluation_method includes 'human' still need a human rating (see evaluation/human_review_template.csv).
