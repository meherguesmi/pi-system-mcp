---
name: pi-time-and-summaries
description: Build correct PI time ranges and summary queries for AVEVA PI System. Use when a user asks for values over a period, averages, min/max, totals, or counts, or when a time string needs to be written.
---

# PI time syntax and summaries

## Time expressions

Used by `startTime` and `endTime` in `get_point_recorded`, `get_point_summary`, and `search_event_frames`.

- `*` means now.
- Relative offsets: `*-1h`, `*-8h`, `*-1d`, `*-7d`, `*+30m`.
- Named times: `t` or `Today` (midnight today), `y` or `Yesterday` (midnight yesterday), a weekday name such as `Monday` (midnight of the most recent such day, including today if it matches).
- Offsets combine with any date part: `t+8h`, `y-8h`, `mon+14.5h`, `sat-1m`, `T-3d`.
- Offsets alone are relative to the current time: `*-1h`, `*-1d`.
- Absolute times: a .NET-parseable date such as `2026-11-01T00:00:00Z`.

Always pass an explicit `startTime` and `endTime` for analysis. Pick a window that fits the question and keep `maxCount` in mind.

Source: https://docs.aveva.com/bundle/pi-web-api-reference/page/help/topics/time-strings.html

## Summaries

`get_point_summary` accepts `summary_type`. Values from the AF SDK `AFSummaryTypes` enum include `Total`, `Average`, `Minimum`, `Maximum`, `Range`, `StdDev`, `PopulationStdDev`, `Count`, and `PercentGood`.

- `Count` means event count when the calculation basis is event weighted, and total duration when it is time weighted.
- `PercentGood` is the share of good-quality data, by time or by event count depending on the basis.
- Use `Total` for flow or energy counters. Use `Average` for process values such as temperature or pressure.

Source: https://docs.aveva.com/bundle/af-sdk/page/html/T_OSIsoft_AF_Data_AFSummaryTypes.htm

## Checks before answering

- Use an explicit time zone (`Z` or an offset) when the user gives a specific time.
- If the result is empty, check whether the point has archive data for that window with `get_point_end`.
- Report the time window, summary type, and calculation basis alongside any number.
