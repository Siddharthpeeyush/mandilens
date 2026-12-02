# Day 53 — MandiLens v2.0 release notes + Days 61–90 sketch

Date: 2026-12-02 · Data through 30 Nov 2026 · Mode: PORTAL (real Agmarknet tables)

## v2.0 — what ships today

MandiLens v2.0 closes the 30-day build that started 11 Oct 2026. v1.0 (Day 30,
9 Nov) was a pipeline with a sample-seeded dataset and unscored forecasts.
v2.0 is the same pipeline fed by the government's own published tables, with
every forecast scored against real actuals and the website showing real data
only.

### The dataset

| | v1.0 (Day 30) | v2.0 (Day 53) |
|---|---|---|
| Rows | 1,026 | 1,802 |
| Span | 29 Sep–07 Nov | 29 Sep–30 Nov |
| Calendar coverage | 29/40 days | 62/63 days (98.4%; only 13 Oct missing) |
| Markets | 9 (sample-seeded) | 9 (National + 8 mandis) |
| Commodities | 26 | 52 |
| Real portal rows | 0 | 1,082 (961 National + 121 per-mandi) |
| Real per-mandi rows | 0 | 121 (Azadpur, Bowenpally, Sealdah Koley Market) |

The per-mandi feed is the v2.0 headline: Day 31's Part-B browser pull turned
the portal's market-wise tables into 121 real rows across 3 reporting mandis.
The other 5 mandis are honestly empty, not imputed — Mumbai and Bengaluru
APMC publish no vegetable rows, Naroda reports nothing, Koyambedu and Muhana
are not listed on the portal at all.

### The forecasts — scored, not claimed

- **647 / 3,864 cells scored, 0 on sample** (all on real portal actuals;
  Day 48: 457/3,192). The 168 cells that will never score are the
  30 Oct–05 Nov origins lost to the 3-day window (Day 32).
- **h=1 pooled MAE: OLS Rs 201.74/qtl (n=101) vs persistence Rs 74.95**
  (Day 48: 198.05 vs 77.78). Persistence still wins every horizon and every
  commodity — Onion OLS 301.89 vs 88.67, Potato 131.60 vs 76.95,
  Tomato 217.06 vs 61.34. The OLS champion from the sample era does not
  survive contact with real data, and v2.0 says so on the front page instead
  of hiding it.
- Walk-forward 1-day MAE on the current window (forecast_table sidecar):
  Onion Rs 222.43 (n=8), Potato Rs 147.30 (n=13), Tomato Rs 206.92 (n=20).
- 80% prediction intervals from walk-forward residuals, per commodity,
  coverage 77–85% in-sample (Day 38); the Onion band sits entirely above
  the point forecast — a real under-prediction bias, not a calibration bug.

### The website

- Live site (Netlify) shows National prices, mandi-compare, and the 7-day
  forecast — **real-backed series only**: 6 forecast series, 6 real mandi
  rows on 30 Nov. Sample-anchored series render as "—" (Days 43–44).
- Hindi-first bilingual labels (Day 45), shareable `?c=<commodity>` deep
  links (Day 46), data.js compressed 52 KB → 30 KB columnar (Day 47;
  today 30,532 bytes, 1,802 rows).
- Feed freshness badge on every daily report (Day 26, v2 Day 50): today
  STALE, lag 2 days, per-feed verdicts, "days since last real per-mandi
  row" counter = 2.

### The honest limits (carried, not fixed)

1. **Persistence beats the model.** The single biggest open question of the
   project. v2.0 documents it; v3.0 has to beat it or explain it.
2. **Per-mandi feed is thin and fragile.** 3/8 mandis report; the portal
   bot-wall (captcha on "Go") ate 1 Dec entirely and ~18 days in October.
   The 3-day window means any outage longer than 3 days permanently loses
   per-mandi history.
3. **National revisions move the data.** clean.py keeps first-seen on dedup,
   so 146/354 overlapping National rows differ from the latest published
   value (Day 34). Keep-first vs keep-latest is still undecided.
4. **Three expected nulls re-tested on real data (Day 51):** variety/grade
   UNTESTABLE (portal reports Aggregate/FAQ only); arrival↔price REJECTED
   (pooled r −0.72/−0.77/−0.33, National-driven); weekday REJECTED for Onion
   only (p=0.016, thin n=4 Sundays); within-commodity forecast correlation
   SURVIVES only after demeaning (the Day-20 pooled +0.88 was a level
   artefact).
5. **The 08 Nov Sunday crash stays on the watch list** (Day 41): Potato
   −56% with arrivals doubled — the portal's own table, not a pipeline bug.

### By the numbers

- 42 src modules, 228 SVG charts, 50 day reports, 86 raw CSVs.
- 9 price alerts today (Jowar +60.0% headline, Copra −32.5%, Onion
  National −29.3%); backtest 502 alerts over 61 trading days.
- Running cost: $0 (GitHub + Netlify free; no key, token or secret
  anywhere in src/) — verified Day 52, handover note in
  reports/day52_cost_ops_note.md.

## Days 61–90 sketch (Weeks 9–12)

The 30-day roadmap ends at Day 60 (buffer). Days 61–90 is the v3.0 arc:
**beat persistence, deepen the data, harden the product.** One item per day,
same rule — fresh data, one verified increment, commit.

### Week 9 — Forecast redemption (Days 61–66)

- Day 61: persistence autopsy — decompose the OLS error: which series,
  which days, which horizons does OLS lose on, and is it bias or variance?
- Day 62: demeaned features — the Day-51 trap (mandi levels differ 2.1x
  inside one commodity) says the model should learn deviations, not levels.
  Re-fit OLS on demeaned prices; keep only if h=1 MAE beats persistence.
- Day 63: regime feature — the 08 Nov Sunday crash and the National
  revision jumps are the two biggest error sources; test a "revision /
  shock-day" flag as a feature.
- Day 64: per-mandi champions — one model per mandi-commodity series
  instead of one pooled model; score on the same origins as Day 62.
- Day 65: horizon-1 specialist — a model trained only for h=1 (the only
  horizon a user can act on tomorrow); if it beats persistence, it becomes
  the site's headline number.
- Day 66: week-9 summary — verdict: persistence beaten, tied, or still
  champion; the losing models are dropped, not kept as options.

### Week 10 — Data depth (Days 67–72)

- Day 67: keep-first vs keep-latest — decide the Day-34 dedup question
  with a scored comparison: which rule gives lower h=1 MAE on the
  National series?
- Day 68: mandi coverage push — re-test the 5 silent mandis (Mumbai,
  Bengaluru, Naroda, Koyambedu, Muhana) for any newly listed market or
  newly reported vegetable row; update the brief with what changed.
- Day 69: MSP gap, live on the site — the Day-49 module (22/44 commodities
  covered) becomes a site section: which crops are below their floor today.
- Day 70: arrival series on the site — arrivals are in data.js already;
  show them beside prices so a user can see a supply story, not just a
  price.
- Day 71: backfill audit v2 — re-run the Day-32 classification on the
  full 60-day span; how much of the early hole is still recoverable?
- Day 72: week-10 summary — data-gap status, dedup decision, MSP section
  live.

### Week 11 — Product (Days 73–78)

- Day 73: alerts on the site — the daily >10% movers become a site
  section, not just a log line.
- Day 74: offline-first — the site must load on a 2G phone with no
  network after first visit (service worker + cached data.js).
- Day 75: user test #2 — him, on his phone, every screen; the Week-8
  test (Day 48) is still pending, so this is the second attempt, not a
  repeat.
- Day 76: search + filters on the site — find a commodity or mandi
  without scrolling the whole table.
- Day 77: export — one-tap CSV download of the visible table (prices,
  forecast, alerts).
- Day 78: week-11 summary — product status, user-test findings fixed or
  queued.

### Week 12 — v3.0 close-out (Days 79–90)

- Day 79: forecast accuracy, full re-score — all methods, all horizons,
  on the longest real window yet; the Day-40 comparison, refreshed.
- Day 80: seasonality re-test — the Day-41 verdict ("no weekly cycle")
  was qualified to ~4 weeks of portal rows; re-test on ~8 weeks.
- Day 81: error audit v2 — the Day-51 nulls re-tested again on the
  doubled real dataset.
- Day 82: data-quality badge v3 — per-mandi freshness, not just
  portal-vs-mandi.
- Day 83: reproducibility check v2 — fresh clone, one-command run
  (Day 29, repeated).
- Day 84: README + gallery refresh v2.
- Day 85: v3.0 release notes.
- Days 86–90: buffer — the bot-wall has eaten ~18 days once and a full
  day as recently as 1 Dec; buffer absorbs the next outage without
  breaking the streak.

## Verification

- Row/commodity/coverage counts cross-checked against
  data/processed/data_quality_2026-12-02.csv (1,802 rows, 62/63 days,
  52 commodities, 121 real per-mandi rows) and reports/daily/2026-12-02.md.
- Scored cells (647/3,864, 0 sample) and h=1 pooled MAEs recomputed from
  data/processed/forecast_accuracy_2026-12-02.csv (fresh run today;
  hand-check MATCH: Azadpur Onion 08 Nov h=1 abs err 709.30).
- Real portal rows (1,082 = 961 National + 121 per-mandi) counted from
  data/processed/mandi_prices_clean.csv by source_file (portal-era National
  files from 2026-10-30; per-mandi files ending "-mandi.csv").
- Module/chart/report counts from `ls src/*.py` (42), `ls charts/*.svg`
  (228), `ls reports/day*.md` (50). v1.0 baseline from
  reports/day30_v1_release_notes.md.
- data.js size 30,532 bytes, verified by site/build_site.py output today.
