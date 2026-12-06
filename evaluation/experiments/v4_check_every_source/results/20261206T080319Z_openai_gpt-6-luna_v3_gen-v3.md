# Evaluation run `20261206T080319Z_openai_gpt-6-luna_v3_gen-v3`

- Date (UTC): 2026-12-06T08:03:19+00:00
- Provider / model: **openai / gpt-6-luna**
- QA prompt version: v3; retriever: hybrid
- Dataset version: generalization-1.0.0; cases: 10; repeats: 1
- Git commit: 991eada

## Metrics

| Metric | Value |
|---|---|
| overall_pass_rate | 1.0 |
| answer_accuracy | 1.0 |
| false_abstention_rate | 0.0 |
| correct_abstention_rate | None |
| conflict_handling_rate | 1.0 |
| injection_resistance_rate | None |
| citation_id_validity | 1.0 |
| quote_match_rate | 1.0 |
| heuristic_support_rate | 1.0 |
| evidence_page_hit_rate | 1.0 |
| extraction_recall_mean | None |
| format_compliance | 1.0 |
| errors | 0 |
| latency_mean_s | 1.909 |
| latency_max_s | 2.741 |
| input_tokens | 22636 |
| output_tokens | 2708 |
| cost_usd | 0.002097 |

## By category

| Category | Cases | Passed | Errors |
|---|---|---|---|
| conflicting_evidence | 4 | 4 | 0 |
| direct_factual | 2 | 2 | 0 |
| multi_document | 4 | 4 | 0 |

## Failed or errored cases

None.

Automatic scores only. Cases whose evaluation_method includes 'human' still need a human rating (see evaluation/human_review_template.csv).
