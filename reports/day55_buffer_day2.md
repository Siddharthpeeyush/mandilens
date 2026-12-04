# Day 55 — buffer day 2 (no unchecked roadmap items)

Buffer week (Days 54–60) exists because the portal bot-wall ate ~18 days
once and a full day as recently as 1 Dec. There are no unchecked roadmap
items until the Week-9 detail lands (Day 61, 10 Dec) — so a buffer day's
increment is the daily run itself: fresh pull → pipeline → site refresh →
push via the Day-54 resumable builder.

## Today's pull — portal, 02 Dec 2026

- National 73 rows (25 commodities × 3 dates, minus Sugarcane 02/01 Dec
  EMPTY) + per-mandi 18 rows, window 02/01/30 Nov. Portal data frozen to
  02 Dec; feed STALE lag 2.
- 3/8 mandis reporting: Azadpur 9 (Onion/Potato/Tomato all 3 days, Onion
  flat ₹3,563, Potato ₹1,126/₹1,126/₹1,123, Tomato flat ₹1,931), Sealdah
  Koley Market 3 (Tomato only, flat ₹3,200 all 3 days), Bowenpally 6
  (Potato + Tomato all 3 days; no Onion row today).
- Mumbai + Bengaluru: tables exist, no Onion/Potato/Tomato rows.
  Naroda: "No Data Available". Koyambedu + Muhana: NOT_FOUND again.
- Captcha before every "Go" (same as 3 Dec); cleared in the browser.
  One portal-side wobble: the live dashboard showed Paddy(Common)
  Price_D1 ₹3,174.31 vs the print view's ₹3,175.36 — print view is
  authoritative, as recorded.

## Pipeline — PORTAL

- 1,882 rows, 64/65 calendar days (98.5%, only 13 Oct missing), 9
  markets, 52 commodities; 30 new rows today (02 Dec only — 30 Nov /
  01 Dec already known from the 3 Dec pull, keep-first dedup).
- Real per-mandi rows total 133; last real per-mandi row 02 Dec.
- 6 alerts of 30 series: Sesamum +48.9% (₹9,199 → ₹13,700) headline,
  Copra +33.7%, Ragi −23.3%, Tomato National −19.4%, Potato National
  +17.2%, Barley −12.2%.
- Walk-forward 1-day MAE: Onion ₹238.29 / Potato ₹152.78 / Tomato
  ₹197.28; hand-check Azadpur Onion h=1 ₹3,471.06 MATCH.
- Site: data.js regenerated, 31,500 bytes, 6 real mandi rows, 6
  real-backed forecast series, generated 2026-12-04.

## Push

- Built with tools/push_day.py (standard Dec-4 set + this report);
  payloads + plan in push_payloads_tmp/ for resume.
- NOT retried today (still awaiting his word): Dec 3 Day-54 8-part
  push (declined at part 1/8), Dec 1 Part 2, Nov 30 Day-51 files.
  Today's push carries only Dec-4 dated files plus the shared files
  (ROADMAP/README/site/data.js) in their current versions.
