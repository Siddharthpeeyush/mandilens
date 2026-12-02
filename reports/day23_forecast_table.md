# Day 23 — 7-day price forecast table in the daily report

## Method (read this first)

The champion model from Weeks 2–3 — plain OLS on lag1/lag2/lag3
per commodity, pooled across the 8 mandis (Day 22: ridge
regularisation is a verified null, alpha=0; Day 18/19: OLS
beats MA3 and the random forest out-of-sample) — is refitted
on **all history known as of today** and run recursively:
day h=1 uses real lags from the latest prices, days h=2..7
feed the previous forecasts back in as lags. No future
information enters at any step. The portal's National rows
are an all-India aggregate with a 3-day series, so they never
clear the 3-lag requirement and are excluded — the forecasts
run on the 8 mandi series (latest actual date
30 Nov 2026), exactly like the earlier scoring days.

## Empirical error scale

Walk-forward: refit on history up to 7 days ago, then
one-step-ahead on the last 7 days, per commodity:

| Commodity | Walk-forward 1-day MAE (₹/qtl) | n |
|---|---|---|
| Onion | 222.43 | 8 |
| Potato | 147.30 | 13 |
| Tomato | 206.92 | 20 |

The table below shows **point forecasts**. A fair mental
band is ±(1-day MAE × horizon): error compounds because each
forecast day reuses the previous day's forecast as a lag.
The forecast also inherits whatever drift the last 3 days
carried — a 7-day OLS forecast cannot predict a shock.

## 7-day forecast table

### Onion — latest actual 30 Nov 2026

| Market | 01 Dec | 02 Dec | 03 Dec | 04 Dec | 05 Dec | 06 Dec | 07 Dec |
|---|---|---|---|---|---|---|---|
| Azadpur | 3,464 | 3,402 | 3,346 | 3,289 | 3,237 | 3,188 | 3,142 |
| Bowenpally | 2,988 | 2,996 | 2,947 | 2,917 | 2,890 | 2,863 | 2,838 |
| Koyambedu | 2,432 | 2,435 | 2,450 | 2,448 | 2,449 | 2,451 | 2,452 |
| Muhana | 2,129 | 2,148 | 2,173 | 2,191 | 2,209 | 2,226 | 2,241 |
| Naroda | 2,529 | 2,507 | 2,529 | 2,520 | 2,516 | 2,514 | 2,511 |
| Sealdah Koley Market | 2,317 | 2,346 | 2,348 | 2,356 | 2,364 | 2,370 | 2,377 |
| Vashi | 2,140 | 2,159 | 2,175 | 2,195 | 2,213 | 2,229 | 2,245 |
| Yeshwanthpur | 2,117 | 2,148 | 2,164 | 2,184 | 2,203 | 2,220 | 2,236 |

### Potato — latest actual 30 Nov 2026

| Market | 01 Dec | 02 Dec | 03 Dec | 04 Dec | 05 Dec | 06 Dec | 07 Dec |
|---|---|---|---|---|---|---|---|
| Azadpur | 1,200 | 1,233 | 1,258 | 1,292 | 1,317 | 1,335 | 1,354 |
| Bowenpally | 1,406 | 1,374 | 1,456 | 1,440 | 1,425 | 1,442 | 1,445 |
| Koyambedu | 1,605 | 1,557 | 1,618 | 1,571 | 1,538 | 1,541 | 1,528 |
| Muhana | 1,419 | 1,396 | 1,407 | 1,423 | 1,424 | 1,427 | 1,434 |
| Naroda | 1,557 | 1,492 | 1,527 | 1,517 | 1,494 | 1,494 | 1,491 |
| Sealdah Koley Market | 1,419 | 1,536 | 1,497 | 1,464 | 1,484 | 1,480 | 1,469 |
| Vashi | 1,445 | 1,482 | 1,415 | 1,436 | 1,454 | 1,443 | 1,445 |
| Yeshwanthpur | 1,414 | 1,471 | 1,451 | 1,442 | 1,454 | 1,454 | 1,451 |

### Tomato — latest actual 30 Nov 2026

| Market | 01 Dec | 02 Dec | 03 Dec | 04 Dec | 05 Dec | 06 Dec | 07 Dec |
|---|---|---|---|---|---|---|---|
| Azadpur | 1,990 | 2,016 | 2,038 | 2,066 | 2,087 | 2,107 | 2,125 |
| Bowenpally | 1,376 | 1,453 | 1,517 | 1,599 | 1,664 | 1,721 | 1,776 |
| Koyambedu | 2,485 | 2,398 | 2,493 | 2,444 | 2,419 | 2,422 | 2,407 |
| Muhana | 2,096 | 2,130 | 2,090 | 2,132 | 2,152 | 2,158 | 2,174 |
| Naroda | 2,720 | 2,610 | 2,651 | 2,604 | 2,565 | 2,550 | 2,525 |
| Sealdah Koley Market | 3,056 | 2,994 | 2,941 | 2,875 | 2,822 | 2,775 | 2,731 |
| Vashi | 2,478 | 2,458 | 2,423 | 2,422 | 2,411 | 2,399 | 2,391 |
| Yeshwanthpur | 2,170 | 2,234 | 2,233 | 2,230 | 2,243 | 2,248 | 2,251 |

## Verification

Hand-check on Azadpur Onion: recomputing h=1 and h=2 from the
coefficients by hand gives Rs 3464.36 and Rs 3402.34/qtl —
both **match** the module output exactly, so the recursion is
verified. Re-running the script produces a byte-identical CSV
(deterministic), and the chart parses as valid SVG.

## Reading the result

Prices are strongly autocorrelated day to day, so h=1
forecasts mostly say 'tomorrow looks like yesterday, pulled
slightly toward the last few days'. By h=7 the forecast has
converged toward the series' recent drift — treat day 5–7
values as directional, not precise. This table now ships in
every daily report via run_daily.py (forecast_table.py runs
right after analyze.py), so tomorrow's report will carry a
fresh 7-day table automatically. Day 24's rolling-MAE
dashboard will start tracking these forecasts against
realised prices as they arrive.

![7-day forecast](../charts/forecast_7day_2026-12-02.svg)
