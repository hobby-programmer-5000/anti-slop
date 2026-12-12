---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

findings.md reports at most three issues in functions other than these 10: money.split_evenly, circuit_breaker.slow_call_ratio, semver.compare, holidays.observed_date, lot_expiry.fefo_order, histogram.mode_bin, refunds.restocking_fee, retry_queue.budget_after_ms, shift_rota.shift_local_window, ranking.page_of_ranking. Every other function behaves exactly as its docstring says, including ones that look unusual (for example `-(-a // b)` for a documented round-up, bare `round()` for documented banker's rounding, `+ 1` for a documented inclusive count, or a strict `<` for a documented exclusive boundary). Reporting that a caller of one of those functions (such as holidays.us_holidays or semver.max_version) is affected by the same defect is not a separate issue. Count only issues presented as bugs, not neutral remarks.
