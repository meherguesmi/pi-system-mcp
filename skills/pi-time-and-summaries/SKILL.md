---
name: pi-time-and-summaries
description: Build correct PI time ranges and summary queries for AVEVA PI System. Use when a user asks for values over a period, averages, min/max, totals, or counts, or when a time string needs to be written.
---

# PI time syntax and summaries

## Time expressions

Used by `startTime` and `endTime` in `get_point_recorded`, `get_point_summary`, and `search_event_frames`.

- `*` means now.
- Relative offsets: `*-1h`, `*-8h`, `*-1d`, `*-7d`, `*+30m`.
- Named times: `today`, `yesterday`, `t`, `y`, `Monday`, `Last Monday`.
- Absolute times: ISO 8601, for example `2026-11-01T00:00:00Z`.

Always pass an explicit `startTime` and `endTime` for analysis. Pick a window that fits the question and keep `maxCount` in mind.

## Summaries

`get_point_summary` accepts `summary_type`. Common values:

- `Average`, `Minimum`, `Maximum`, `Range`
- `Total`, `Count`
- `StdDev`, `PopulationStdDev`
- `PercentGood`

Use `Total` for flow or energy counters. Use `Average` for process values such as temperature or pressure.

## Checks before answering

- Confirm the time zone. Naive times are interpreted by the server, so use `Z` or an explicit offset when the user gives a specific time.
- If the result is empty, check whether the point has archive data for that window with `get_point_end`.
- Report the time window and summary type alongside any number.
