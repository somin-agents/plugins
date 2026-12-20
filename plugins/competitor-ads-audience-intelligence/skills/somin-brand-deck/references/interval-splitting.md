# Trend-window sizing

Split the analysis interval (`analysisStartDate` to `analysisEndDate`) into contiguous, non-overlapping windows for `studies-create`:

1. Start from monthly windows: count = round(days / 30), clamped to 3–12.
2. Each window must be at least 21 days (below that, tension clusters don't stabilise). If monthly windows are shorter, use count = floor(days / 21).
3. If fewer than 3 windows fit (about 60 days or less), skip the trend section: run one snapshot study and replace the trend slides with one "current state" slide. Whitespace still works, since it is snapshot-based.

Typical results: 90 days → 3 × 30 days; 180 → 6 × 30; 365 → 12 × about 30 (the usual case); 730 → 12 × about 60. More than 12 windows crowds the trend chart, so longer histories get wider windows.

**Calendar supply** (checked at the moments step): required triggers = publishWeeks × cadence; supply = pillars × moment types per pillar × 5. A 13-week quarter at 3 posts a week needs 39 triggers, so 3 types per pillar across 3 pillars. Half a year at 5 a week isn't feasible from 3 pillars: add pillars or lower the cadence.

The publishing interval and the analysis interval are independent: either may be longer.
