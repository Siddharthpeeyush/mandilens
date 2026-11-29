# Day 49 — MSP coverage extension: the gap module goes live on real data

Question: now that the portal feed carries mandated crops, does the
Day-10 MSP gap machinery produce real gaps — market price vs the
notified support price — instead of 'gap undefined'?

## The verified answer first

**Yes — 22 of 44 National commodities now have a notified MSP and a real gap.** Tur/Arhar enters through the portal's own
spellings ("Red gram", "Red Gram (Tur/Arhar)",
"Red Gram/Arhar/Tur(Whole)" — new aliases in `src/msp_data.py`);
Wheat was already covered. Every gap below is computed on real
portal National rows only (first portal pull 30 Oct 2026 onwards —
the seeded sample covered only Onion/Potato/Tomato in 8 mandis, so no
sample row can enter this table).

## Gap results — real portal rows (Rs/quintal, per mandi-day)

| Commodity | Mandated crop | MSP | Mandi-days | Median gap (Rs) | Median gap (%) | Days below MSP |
|---|---|---|---|---|---|---|
| Bajra | Bajra | 2,900.0 | 6 | -364 | -12.6% | 100% |
| Barley | Barley | 2,150.0 | 4 | +590 | +27.5% | 0% |
| Black Gram | Urad | 8,200.0 | 6 | -463 | -5.6% | 83% |
| Copra | Copra (Milling) | 11,582.0 | 32 | +12,451 | +107.5% | 0% |
| Cotton | Cotton (Medium Staple) | 8,267.0 | 32 | +810 | +9.8% | 0% |
| Green Gram | Moong | 8,780.0 | 6 | -341 | -3.9% | 100% |
| Groundnut | Groundnut | 7,517.0 | 32 | -239 | -3.2% | 84% |
| Jowar | Jowar (Hybrid) | 4,023.0 | 3 | -52 | -1.3% | 67% |
| Jute | Jute | 5,650.0 | 1 | -5,350 | -94.7% | 100% |
| Lentil | Lentil (Masur) | 7,000.0 | 6 | +1,284 | +18.3% | 0% |
| Lentil (Masur) | Lentil (Masur) | 7,000.0 | 2 | +2,236 | +31.9% | 0% |
| Maize | Maize | 2,410.0 | 32 | +334 | +13.9% | 0% |
| Mustard | Rapeseed & Mustard | 6,200.0 | 32 | +2,281 | +36.8% | 0% |
| Ragi | Ragi | 5,205.0 | 3 | -1,369 | -26.3% | 100% |
| Red Gram | Tur / Arhar | 8,450.0 | 6 | +1,208 | +14.3% | 0% |
| Red Gram (Tur/Arhar) | Tur / Arhar | 8,450.0 | 3 | +698 | +8.3% | 33% |
| Red Gram/Arhar/Tur(Whole) | Tur / Arhar | 8,450.0 | 31 | +1,176 | +13.9% | 3% |
| Safflower | Safflower | 6,540.0 | 24 | -343 | -5.2% | 92% |
| Sesamum | Sesamum | 10,346.0 | 9 | +4,046 | +39.1% | 11% |
| Soyabean | Soybean (Yellow) | 5,708.0 | 32 | +1,218 | +21.3% | 0% |
| Sunflower | Sunflower Seed | 8,343.0 | 9 | -452 | -5.4% | 100% |
| Wheat | Wheat | 2,585.0 | 32 | +257 | +9.9% | 0% |

**Tur/Arhar pooled across its 3 portal spellings:** 40 mandi-days, median gap Rs +1,177/qtl (+13.9%), 5% of days below the Rs 8,450 floor. The three spellings are the same crop under three portal labels — pooled here, listed separately above.

## What the gaps mean

- **Bajra** (MSP Rs 2,900.0): median Rs -364/qtl (-12.6%) — below its floor on 100% of days.
- **Barley** (MSP Rs 2,150.0): median Rs +590/qtl (+27.5%) — trading comfortably above its floor.
- **Black Gram** (MSP Rs 8,200.0): median Rs -463/qtl (-5.6%) — below its floor on 83% of days.
- **Copra** (MSP Rs 11,582.0): median Rs +12,451/qtl (+107.5%) — trading comfortably above its floor.
- **Cotton** (MSP Rs 8,267.0): median Rs +810/qtl (+9.8%) — trading comfortably above its floor.
- **Green Gram** (MSP Rs 8,780.0): median Rs -341/qtl (-3.9%) — below its floor on 100% of days.
- **Groundnut** (MSP Rs 7,517.0): median Rs -239/qtl (-3.2%) — below its floor on 84% of days.
- **Jowar** (MSP Rs 4,023.0): median Rs -52/qtl (-1.3%) — below its floor on 67% of days.
- **Jute** (MSP Rs 5,650.0): median Rs -5,350/qtl (-94.7%) — below its floor on 100% of days.
- **Lentil** (MSP Rs 7,000.0): median Rs +1,284/qtl (+18.3%) — trading comfortably above its floor.
- **Lentil (Masur)** (MSP Rs 7,000.0): median Rs +2,236/qtl (+31.9%) — trading comfortably above its floor.
- **Maize** (MSP Rs 2,410.0): median Rs +334/qtl (+13.9%) — trading comfortably above its floor.
- **Mustard** (MSP Rs 6,200.0): median Rs +2,281/qtl (+36.8%) — trading comfortably above its floor.
- **Ragi** (MSP Rs 5,205.0): median Rs -1,369/qtl (-26.3%) — below its floor on 100% of days.
- **Red Gram** (MSP Rs 8,450.0): median Rs +1,208/qtl (+14.3%) — trading comfortably above its floor.
- **Red Gram (Tur/Arhar)** (MSP Rs 8,450.0): median Rs +698/qtl (+8.3%) — below its floor on 33% of days.
- **Red Gram/Arhar/Tur(Whole)** (MSP Rs 8,450.0): median Rs +1,176/qtl (+13.9%) — below its floor on 3% of days.
- **Safflower** (MSP Rs 6,540.0): median Rs -343/qtl (-5.2%) — below its floor on 92% of days.
- **Sesamum** (MSP Rs 10,346.0): median Rs +4,046/qtl (+39.1%) — below its floor on 11% of days.
- **Soyabean** (MSP Rs 5,708.0): median Rs +1,218/qtl (+21.3%) — trading comfortably above its floor.
- **Sunflower** (MSP Rs 8,343.0): median Rs -452/qtl (-5.4%) — below its floor on 100% of days.
- **Wheat** (MSP Rs 2,585.0): median Rs +257/qtl (+9.9%) — trading comfortably above its floor.

## Portal MSP vs curated PIB table — cross-check

The portal publishes its own MSP column (`msp_rs`). It agrees with
the curated PIB table for every covered commodity except one:

| Commodity | Curated MSP (PIB) | Portal MSP | Match? |
|---|---|---|---|
| Bajra | 2,900.0 | 2,900 | YES |
| Barley | 2,150.0 | 2,150 | YES |
| Black Gram | 8,200.0 | 8,200 | YES |
| Copra | 11,582.0 | 12,100 | NO — see note |
| Cotton | 8,267.0 | 8,267 | YES |
| Green Gram | 8,780.0 | 8,780 | YES |
| Groundnut | 7,517.0 | 7,517 | YES |
| Jowar | 4,023.0 | 4,023 | YES |
| Jute | 5,650.0 | 5,650 | YES |
| Lentil | 7,000.0 | 7,000 | YES |
| Lentil (Masur) | 7,000.0 | 7,000 | YES |
| Maize | 2,410.0 | 2,410 | YES |
| Mustard | 6,200.0 | 6,200 | YES |
| Ragi | 5,205.0 | 5,205 | YES |
| Red Gram | 8,450.0 | 8,450 | YES |
| Red Gram (Tur/Arhar) | 8,450.0 | 8,450 | YES |
| Red Gram/Arhar/Tur(Whole) | 8,450.0 | 8,450 | YES |
| Safflower | 6,540.0 | 6,540 | YES |
| Sesamum | 10,346.0 | 10,346 | YES |
| Soyabean | 5,708.0 | 5,708 | YES |
| Sunflower | 8,343.0 | 8,343 | YES |
| Wheat | 2,585.0 | 2,585 | YES |

**Copra: portal says Rs 12,100, curated table says Rs 11,582.** The
curated value is the 2025 commercial-crop listing from the PIB Rabi
release; the portal's 12,100 is presumably the 2026-27 revision.
The gap above uses the curated 11,582, so Copra's median gap is
overstated by Rs 518/qtl until the curated table is re-verified
against the current PIB release — flagged here, not silently fixed.
Follow-up: confirm Copra 2026-27 MSP from PIB and update
`src/msp_data.py` (same for any other commercial-crop revision).

## Thin-data caveat

Several covered commodities have only a handful of National rows -
the portal's National table did not carry them every day, or they
entered the feed late. Treat their 'share of days below MSP' as
indicative, not settled:

- **Jute**: n=1 mandi-day(s), median gap -94.7%.
- **Lentil (Masur)**: n=2 mandi-day(s), median gap +31.9%.
- **Jowar**: n=3 mandi-day(s), median gap -1.3%.
- **Ragi**: n=3 mandi-day(s), median gap -26.3%.
- **Red Gram (Tur/Arhar)**: n=3 mandi-day(s), median gap +8.3%.
- **Barley**: n=4 mandi-day(s), median gap +27.5%.

## Data-quality notes

- **Safflower 24 Nov: Rs 1,43,696.75** — the portal publishes this
  value (22x its Rs 6,540 MSP) and it appears identically in the 26,
  27 and 28 Nov pulls, so it is a persistent portal figure, not a
  transcription slip. It never enters the clean dataset: `clean.py`
  drops modal prices >= Rs 100,000. Safflower's median gap is
  unaffected (median is robust to the single excluded row).
- **Still unmapped portal spellings** (covered crop, no alias yet):
  Bengal Gram / Black Gram / Paddy(Common) / Paddy(Fine/Superfine/
  Grade A) / Jowar(Sorghum) / Barley(Jau) / Bajra(Pearl Millet/Cumbu)
  / Sesamum(Sesame,Gingelly,Til) / Ragi(Finger Millet) /
  Sunflower/Sunflower Seed / Green Gram (Moong) / Lentil(Masur)
  (Whole) / Niger Seed(Ramtil). Adding their aliases is the next
  coverage step — deliberately NOT done today (one crop at a time).

## Sources

- Notified MSPs: PIB PRID 2260617 (Kharif 2026-27) and PRID 2177219
  (Rabi 2026-27); see `src/msp_data.py`.
- Market prices: MandiLens cleaned dataset, National portal rows,
  26 Oct–26 Nov 2026 (22 covered commodities, 343 mandi-days).
- Data mode: PORTAL — today's Agmarknet extract (26/25/24 Nov) plus
  the full portal series since 30 Oct 2026.

![MSP gap, live](../charts/msp_gap_2026-11-28.svg)
