# Day 38 — Forecast confidence bands (prediction intervals)

## Method

Every stored 7-day forecast is scored against actual modal
prices (the Day-24 scorer, reused unchanged) and the SIGNED
residual r = actual − forecast is kept. Per commodity the
residuals are pooled across all origins and horizons; the 80%
prediction interval is the empirical 10th/90th percentile of
that pooled distribution. Because the pool mixes horizons 1–7,
each horizon h rescales the offsets by sqrt(h / h_bar), where
h_bar is the mean horizon of that commodity's pooled residuals
— the standard random-walk error-growth assumption, stated
here rather than hidden. Bands are floored at ₹0 (prices
cannot go negative). A commodity with fewer than 3 scored
residuals gets no empirical quantiles: its band is
±(walk-forward 1-day MAE × sqrt(h)) and is flagged
`mae_fallback` in the CSV.

## Residual base (all scored rows to date)

All 647 scored residuals rest on
real Agmarknet portal actuals (0 scored against seeded
sample-mode actuals — zero). Origins: 08–13 Nov 2026.

| Commodity | Scored residuals (n) | Mean horizon h_bar | q10 (₹/qtl) | q90 (₹/qtl) | Method |
|---|---|---|---|---|---|
| Onion | 96 | 3.89 | -189.35 | 917.13 | empirical_q10_q90 |
| Potato | 213 | 3.85 | -291.35 | 135.20 | empirical_q10_q90 |
| Tomato | 338 | 3.83 | -717.32 | 609.59 | empirical_q10_q90 |

## In-sample coverage (sanity check, not an out-of-sample claim)

Share of scored residuals falling inside their own horizon's
band. By construction the pooled band covers ~80% at the mean
horizon; per-horizon numbers will drift as more scored rows
arrive.

- Onion: 77.1% inside (n=96)
- Potato: 79.3% inside (n=213)
- Tomato: 84.9% inside (n=338)

## Today's bands (cross-mandi median, ₹/qtl)

| Commodity | 01 Dec | 02 Dec | 03 Dec | 04 Dec | 05 Dec | 06 Dec | 07 Dec |
|---|---|---|---|---|---|---|---|
| Onion | 2,374 (2,278–2,839) | 2,391 (2,255–3,049) | 2,399 (2,233–3,205) | 2,402 (2,209–3,332) | 2,406 (2,192–3,447) | 2,411 (2,175–3,550) | 2,415 (2,160–3,646) |
| Potato | 1,419 (1,271–1,488) | 1,477 (1,266–1,574) | 1,453 (1,196–1,573) | 1,441 (1,144–1,579) | 1,454 (1,122–1,609) | 1,448 (1,085–1,617) | 1,448 (1,055–1,630) |
| Tomato | 2,324 (1,958–2,636) | 2,316 (1,798–2,757) | 2,328 (1,693–2,868) | 2,326 (1,593–2,949) | 2,327 (1,507–3,024) | 2,323 (1,425–3,086) | 2,321 (1,351–3,145) |

## Hand check

- Azadpur Onion base 2026-11-08 h=1: forecast 3309.70 -> band [3213.64, 3774.98] (empirical q10 -189.35 / q90 917.13, h_bar 3.89, scale sqrt(1/3.89)=0.507); actual 4019.00 -> OUTSIDE

## Verification

- Banded CSV re-runs deterministically (same inputs, same
  quantiles); chart parses as valid SVG.
- The site sidecar (confidence_bands_YYYY-MM-DD.json) carries
  per-commodity, per-horizon lo/hi offsets so build_site.py
  can render the band under every forecast cell; the site's
  forecast note now states the residual count behind each band.

## Limits

- The residual base is THIN: a handful of scored rows per
  commodity, all from real portal actuals since 10 Nov — so
  the 80% label is an empirical-quantile statement on a small
  sample, not a calibrated interval. It widens honestly as
  scored rows accumulate (re-run daily via run_daily.py).
- sqrt(h) widening is an assumption, not a measurement: if
  multi-step errors grow faster than a random walk, the h=6–7
  bands understate the true spread. The coverage table above
  will expose that as scored rows arrive.
- Bands inherit the forecast's own limits (sample-fit history
  to 29 Oct + real rows from 10 Nov; sparse per-mandi actuals).

![Forecast with 80% bands](../charts/confidence_bands_2026-12-02.svg)
