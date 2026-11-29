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
27 Nov 2026), exactly like the earlier scoring days.

## Empirical error scale

Walk-forward: refit on history up to 7 days ago, then
one-step-ahead on the last 7 days, per commodity:

| Commodity | Walk-forward 1-day MAE (₹/qtl) | n |
|---|---|---|
| Onion | 156.18 | 7 |
| Potato | 111.12 | 13 |
| Tomato | 198.23 | 19 |

The table below shows **point forecasts**. A fair mental
band is ±(1-day MAE × horizon): error compounds because each
forecast day reuses the previous day's forecast as a lag.
The forecast also inherits whatever drift the last 3 days
carried — a 7-day OLS forecast cannot predict a shock.

## 7-day forecast table

### Onion — latest actual 27 Nov 2026

| Market | 28 Nov | 29 Nov | 30 Nov | 01 Dec | 02 Dec | 03 Dec | 04 Dec |
|---|---|---|---|---|---|---|---|
| Azadpur | 3,461 | 3,401 | 3,348 | 3,291 | 3,239 | 3,191 | 3,145 |
| Bowenpally | 2,266 | 2,283 | 2,319 | 2,314 | 2,319 | 2,327 | 2,331 |
| Koyambedu | 2,405 | 2,403 | 2,427 | 2,419 | 2,417 | 2,419 | 2,418 |
| Muhana | 2,118 | 2,129 | 2,154 | 2,168 | 2,182 | 2,196 | 2,209 |
| Naroda | 2,509 | 2,469 | 2,506 | 2,492 | 2,485 | 2,483 | 2,478 |
| Sealdah Koley Market | 2,296 | 2,337 | 2,331 | 2,334 | 2,341 | 2,345 | 2,349 |
| Vashi | 2,142 | 2,155 | 2,163 | 2,181 | 2,195 | 2,207 | 2,220 |
| Yeshwanthpur | 2,106 | 2,139 | 2,148 | 2,164 | 2,179 | 2,193 | 2,206 |

### Potato — latest actual 27 Nov 2026

| Market | 28 Nov | 29 Nov | 30 Nov | 01 Dec | 02 Dec | 03 Dec | 04 Dec |
|---|---|---|---|---|---|---|---|
| Azadpur | 1,205 | 1,250 | 1,261 | 1,299 | 1,327 | 1,344 | 1,363 |
| Bowenpally | 1,446 | 1,546 | 1,511 | 1,483 | 1,496 | 1,491 | 1,482 |
| Koyambedu | 1,606 | 1,569 | 1,619 | 1,572 | 1,545 | 1,545 | 1,531 |
| Muhana | 1,417 | 1,399 | 1,412 | 1,426 | 1,428 | 1,433 | 1,439 |
| Naroda | 1,552 | 1,498 | 1,530 | 1,517 | 1,498 | 1,499 | 1,494 |
| Sealdah Koley Market | 1,438 | 1,539 | 1,498 | 1,475 | 1,491 | 1,485 | 1,477 |
| Vashi | 1,449 | 1,477 | 1,419 | 1,442 | 1,456 | 1,447 | 1,451 |
| Yeshwanthpur | 1,423 | 1,473 | 1,454 | 1,449 | 1,460 | 1,459 | 1,458 |

### Tomato — latest actual 27 Nov 2026

| Market | 28 Nov | 29 Nov | 30 Nov | 01 Dec | 02 Dec | 03 Dec | 04 Dec |
|---|---|---|---|---|---|---|---|
| Azadpur | 2,003 | 2,033 | 2,058 | 2,089 | 2,113 | 2,134 | 2,153 |
| Bowenpally | 1,545 | 1,645 | 1,656 | 1,754 | 1,819 | 1,865 | 1,917 |
| Koyambedu | 2,479 | 2,393 | 2,484 | 2,434 | 2,409 | 2,410 | 2,395 |
| Muhana | 2,104 | 2,141 | 2,104 | 2,149 | 2,170 | 2,178 | 2,195 |
| Naroda | 2,706 | 2,593 | 2,630 | 2,579 | 2,539 | 2,521 | 2,496 |
| Sealdah Koley Market | 3,029 | 2,958 | 2,899 | 2,825 | 2,768 | 2,718 | 2,672 |
| Vashi | 2,473 | 2,450 | 2,416 | 2,413 | 2,402 | 2,389 | 2,381 |
| Yeshwanthpur | 2,176 | 2,240 | 2,240 | 2,238 | 2,252 | 2,257 | 2,262 |

## Verification

Hand-check on Azadpur Onion: recomputing h=1 and h=2 from the
coefficients by hand gives Rs 3461.40 and Rs 3401.27/qtl —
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

![7-day forecast](../charts/forecast_7day_2026-11-29.svg)
