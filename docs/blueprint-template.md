# Day 13 Observability Lab Report

> **Instruction**: Fill in all sections below. This report is designed to be parsed by an automated grading assistant. Ensure all tags (e.g., `[GROUP_NAME]`) are preserved.


## 5. Individual Contributions & Evidence

### [Mạc Văn Thanh - 2A202600638]
| Task                  | Bắt buộc |
| --------------------- | -------- |
| Correlation ID        | ✅        |
| Log Enrichment        | ✅        |
| PII Scrubbing         | ✅        |
| validate_logs.py pass | ✅        |
| Langfuse traces > 10  | ✅        |
| Metrics endpoint      | ✅        |
| Dashboard 6 panels    | ✅        |
| Alert Rules           | ✅        |
| Incident Injection    | ✅        |
| Blueprint Report      | ✅        |


## 6. Bonus Items (Optional)
- [BONUS_COST_OPTIMIZATION]: (Description + Evidence)
[200] req-6fd42e53 | qa | 650.2ms
[200] req-d58bee22 | qa | 651.9ms
[200] req-e79a2740 | qa | 656.3ms
[200] req-ed9c245a | qa | 657.9ms
[200] req-140e41db | summary | 822.6ms
[200] req-e89317df | qa | 803.3ms
[200] req-d16c8a51 | summary | 804.4ms
[200] req-4ac73056 | qa | 803.3ms
[200] req-57b58775 | qa | 802.9ms
[200] req-96db9497 | qa | 791.8ms
- [BONUS_AUDIT_LOGS]: (Description + Evidence)
{
  "traffic": 10,
  "latency_p50": 150,
  "latency_p95": 151,
  "latency_p99": 151,
  "avg_cost_usd": 0.0022,
  "total_cost_usd": 0.0218,
  "tokens_in_total": 340,
  "tokens_out_total": 1388,
  "error_breakdown": {},
  "quality_avg": 0.88
}
- [BONUS_CUSTOM_METRIC]: (Description + Evidence)
{
  "ts": "2026-06-15T12:30:00Z",
  "action": "chat_completed",
  "correlation_id": "req-01b3f12c",
  "quality_score": 0.8,
  "cost_usd": 0.002049
}
{
  "traffic": 10,
  "latency_p50": 150,
  "latency_p95": 151,
  "latency_p99": 151,
  "avg_cost_usd": 0.0022,
  "total_cost_usd": 0.0218,
  "tokens_in_total": 340,
  "tokens_out_total": 1388,
  "error_breakdown": {},
  "quality_avg": 0.88
}