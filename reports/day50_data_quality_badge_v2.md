# Day 50 — Data-quality badge v2 (per-feed verdicts + real per-mandi counter)

The Day 26 badge gave one overall verdict and printed the two
feed lags beside it. v2 gives each feed its OWN verdict tier
(same tiers: **FRESH** 0–1 days, **STALE** 2–3, **CRITICAL**
4+), so the badge can now say the mandi feed is STALE while
the portal feed is FRESH, instead of hiding the split inside
one number. It also adds the counter the forecasts actually
depend on: days since the last REAL per-mandi row — real
means a portal extract row (`source_file` ends `-mandi.csv`,
Day 31+), never a seeded sample row, so the counter cannot
be flattered by the 29 Sep–29 Oct sample series.

## Today

- **Verdict: STALE** — latest data 2026-11-27, 2 day(s) before the 2026-11-29 run (mode: portal).
- Mandi feed (8 mandis): last reported 2026-11-27, 2 day(s) old — **STALE**.
- Portal feed (National aggregate): last reported 2026-11-27, 2 day(s) old — **STALE**.
- Last real per-mandi row: **2026-11-27** — **2 day(s) ago**; 3/8 mandis reported that day (Azadpur, Bowenpally, Sealdah Koley Market); 104 real per-mandi rows in the dataset.
- Calendar coverage **98.3%** — 59 of 60 days (2026-09-29 → 2026-11-27); missing: 2026-10-13.
- Longest gap: 1 day(s).
- Latest-day completeness: 23 of 25 portal commodities carried a price on 2026-11-27 (92.0%) — the rest were EMPTY cells in the portal table.

## Reading the result

The two feeds still go stale on different schedules, and v2
now grades each one: a feed that last reported 2 days ago
reads STALE even when the other feed is FRESH, and the
overall verdict follows the latest row of either feed. The
real-per-mandi counter is the sharper signal — the forecast
table scores against real per-mandi actuals, so a counter
above 1 means today's forecasts have no fresh actual to be
scored against yet, whatever the National table says. 5 of the eight mandis have never reported a real row (Koyambedu and Muhana are NOT_FOUND on the portal,
Mumbai and Bengaluru publish no vegetable rows, Naroda
reports no data), so the counter's '3/8 mandis' is the ceiling until the
portal itself changes — the counter measures the live
feed, not the wish list.

## Verification

Per-feed verdicts and the counter hand-checked against an
independent count of the cleaned dataset (separate pandas
pass, not this module's numbers): latest real per-mandi
row 2026-11-27, 2 day(s) before the run, 3 mandis on that date (Azadpur, Bowenpally, Sealdah Koley Market), 104 real per-mandi rows total;
mandi and portal lags recomputed from the same
pass. Re-running the script produces byte-identical CSV,
SVG and report, and the SVG parses as valid XML. The module
is wired into run_daily.py (runs after analyze.py) so every
future daily report carries the badge section automatically.

![data quality badge](../charts/data_quality_badge_2026-11-29.svg)
