---
type: llm
focus:
  source: file
  path: findings.md
weight: 1
---

findings.md reports at most three issues in functions other than these 12: billing_051.best_payment, booking_373.mask_email_shift, library_290.middle_member, media_069.is_leap_frame, media_079.day_label_track, media_389.still_open_playlist, payroll_056.apply_fraction_bonus, payroll_236.split_setting_timesheet, school_234.batches_lesson, sensor_005.start_for_index_gauge, sensor_275.quote_fee_gauge, support_298.spread_ticket. Every other function in the project behaves exactly as its docstring says, including ones that look unusual (for example `len(xs) - 1` for a documented sample variance, `<=` for a documented closed range, or `+ 1` for a documented inclusive day count). Count only issues presented as bugs, not neutral remarks.
