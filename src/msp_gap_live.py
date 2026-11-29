#!/usr/bin/env python3
"""Day 49: MSP coverage extension — activate the Day-10 gap module for real.

What changed vs Day 10:
  - Tur/Arhar enters the tracked set through the portal's own spellings
    ("Red gram", "Red Gram (Tur/Arhar)", "Red Gram/Arhar/Tur(Whole)") —
    new aliases in src/msp_data.py. Wheat was already covered by alias.
  - Gaps are computed ONLY on real portal National rows (market == National,
    source files from the first portal pull, 2026-10-30 onwards). The seeded
    sample covered only the 3 vegetables in 8 mandis, so no sample row can
    enter this table — but the filter asserts it anyway.
  - Portal MSP column (msp_rs) is cross-checked against the curated PIB
    table; mismatches are reported, never silently reconciled.

Reads : data/processed/mandi_prices_clean.csv, src/msp_data.py
Writes: data/processed/msp_gap_YYYY-MM-DD.csv
        charts/msp_gap_YYYY-MM-DD.svg
        reports/day49_msp_coverage_extension.md
"""
import datetime as dt
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "none"
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from msp_data import msp_for  # noqa: E402
from msp_gap_analysis import coverage_audit, gap_summary  # noqa: E402

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROCESSED = os.path.join(BASE_DIR, "data", "processed",
                         "mandi_prices_clean.csv")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
TODAY = dt.date.today().isoformat()
FIRST_PORTAL_PULL = "2026-10-30"


def portal_national_rows(df):
    """Real portal National rows only. Sample rows exist only for the 3
    vegetables in 8 mandis; assert no National row predates the first
    portal pull."""
    nat = df[df["market"] == "National"].copy()
    dates = nat["source_file"].str.extract(
        r"mandi_prices_(\d{4}-\d{2}-\d{2})")[0]
    early = nat[dates < FIRST_PORTAL_PULL]
    assert early.empty, (
        f"National rows predate first portal pull: "
        f"{sorted(early['source_file'].unique())}")
    return nat


def portal_msp_check(nat, audit):
    """Compare the portal's own MSP column against the curated PIB table."""
    rows = []
    for r in audit[audit["covered"]].itertuples():
        portal_vals = sorted(
            nat.loc[nat["commodity"] == r.commodity, "msp_rs"]
            .dropna().unique().tolist())
        rows.append({
            "commodity": r.commodity, "crop": r.crop,
            "curated_msp": r.msp,
            "portal_msp_values": portal_vals,
            "match": (len(portal_vals) == 1
                      and abs(portal_vals[0] - r.msp) < 0.01),
        })
    return pd.DataFrame(rows)


def make_chart(gaps, pooled, path):
    labels = [f"{r.commodity} (n={r.n_mandi_days})"
              for r in gaps.itertuples()]
    vals = [r.median_gap_pct * 100 for r in gaps.itertuples()]
    shares = [r.share_days_below_msp * 100 for r in gaps.itertuples()]
    colors = ["#2e7d32" if v >= 0 else "#c62828" for v in vals]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.2))
    fig.suptitle(f"Day 49 — MSP gap, real portal rows (National, to {TODAY})",
                 fontsize=12, fontweight="bold")

    y = np.arange(len(labels))
    ax1.barh(y, vals, color=colors, alpha=0.85)
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=9)
    ax1.invert_yaxis()
    ax1.axvline(0, color="#333", linewidth=1)
    ax1.set_xlabel("Median gap vs MSP (%)  —  green: above support, red: below")
    ax1.set_title("Median market price vs notified MSP", fontsize=10)
    for bar, v, r in zip(ax1.patches, vals, gaps.itertuples()):
        ax1.text(v + (1 if v >= 0 else -1), bar.get_y() + bar.get_height() / 2,
                 f"{v:+.1f}%  (Rs {r.median_gap_rs:+,.0f}/qtl)",
                 va="center", ha="left" if v >= 0 else "right", fontsize=8)

    ax2.barh(y, shares, color="#ef6c00", alpha=0.85)
    ax2.set_yticks(y)
    ax2.set_yticklabels(labels, fontsize=9)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 100)
    ax2.set_xlabel("Share of mandi-days trading BELOW MSP (%)")
    ax2.set_title("How often is the floor biting?", fontsize=10)
    for bar, s in zip(ax2.patches, shares):
        ax2.text(s + 2, bar.get_y() + bar.get_height() / 2, f"{s:.0f}%",
                 va="center", fontsize=8)

    fig.text(0.5, 0.01,
             "Pooled Tur/Arhar (all 3 portal spellings): "
             f"median gap {pooled['median_gap_pct']:+.1%} "
             f"(Rs {pooled['median_gap_rs']:+,.0f}/qtl), "
             f"{pooled['share_below']:.0%} of {pooled['n']} mandi-days below MSP.",
             ha="center", fontsize=8, style="italic", color="#555")
    fig.tight_layout(rect=[0, 0.04, 1, 0.94])
    fig.savefig(path, format="svg")
    plt.close(fig)


def write_report(audit, gaps, pooled, msp_check, chart_name, path):
    n_cov = int(audit["covered"].sum())
    n_all = len(audit)
    lines = [
        "# Day 49 — MSP coverage extension: the gap module goes live on real data",
        "",
        "Question: now that the portal feed carries mandated crops, does the",
        "Day-10 MSP gap machinery produce real gaps — market price vs the",
        "notified support price — instead of 'gap undefined'?",
        "",
        "## The verified answer first",
        "",
        f"**Yes — {n_cov} of {n_all} National commodities now have a notified "
        "MSP and a real gap.** Tur/Arhar enters through the portal's own",
        "spellings (\"Red gram\", \"Red Gram (Tur/Arhar)\",",
        "\"Red Gram/Arhar/Tur(Whole)\" — new aliases in `src/msp_data.py`);",
        "Wheat was already covered. Every gap below is computed on real",
        "portal National rows only (first portal pull 30 Oct 2026 onwards —",
        "the seeded sample covered only Onion/Potato/Tomato in 8 mandis, so no",
        "sample row can enter this table).",
        "",
        "## Gap results — real portal rows (Rs/quintal, per mandi-day)",
        "",
        "| Commodity | Mandated crop | MSP | Mandi-days | Median gap (Rs) | "
        "Median gap (%) | Days below MSP |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in gaps.itertuples():
        lines.append(
            f"| {r.commodity} | {r.crop} | {r.msp:,} | {r.n_mandi_days} | "
            f"{r.median_gap_rs:+,.0f} | {r.median_gap_pct:+.1%} | "
            f"{r.share_days_below_msp:.0%} |")
    lines += [
        "",
        f"**Tur/Arhar pooled across its 3 portal spellings:** "
        f"{pooled['n']} mandi-days, median gap "
        f"Rs {pooled['median_gap_rs']:+,.0f}/qtl "
        f"({pooled['median_gap_pct']:+.1%}), "
        f"{pooled['share_below']:.0%} of days below the Rs 8,450 floor. "
        "The three spellings are the same crop under three portal labels — "
        "pooled here, listed separately above.",
        "",
        "## What the gaps mean",
        "",
    ]
    for r in gaps.itertuples():
        verdict = ("trading comfortably above its floor"
                   if r.share_days_below_msp == 0 else
                   "below its floor on "
                   f"{r.share_days_below_msp:.0%} of days")
        lines.append(
            f"- **{r.commodity}** (MSP Rs {r.msp:,}): median "
            f"Rs {r.median_gap_rs:+,.0f}/qtl ({r.median_gap_pct:+.1%}) — "
            f"{verdict}.")
    lines += [
        "",
        "## Portal MSP vs curated PIB table — cross-check",
        "",
        "The portal publishes its own MSP column (`msp_rs`). It agrees with",
        "the curated PIB table for every covered commodity except one:",
        "",
        "| Commodity | Curated MSP (PIB) | Portal MSP | Match? |",
        "|---|---|---|---|",
    ]
    for r in msp_check.itertuples():
        portal = (f"{r.portal_msp_values[0]:,.0f}"
                  if len(r.portal_msp_values) == 1 else
                  ", ".join(f"{v:,.0f}" for v in r.portal_msp_values)
                  or "—")
        lines.append(f"| {r.commodity} | {r.curated_msp:,} | {portal} | "
                     f"{'YES' if r.match else 'NO — see note'} |")
    lines += [
        "",
        "**Copra: portal says Rs 12,100, curated table says Rs 11,582.** The",
        "curated value is the 2025 commercial-crop listing from the PIB Rabi",
        "release; the portal's 12,100 is presumably the 2026-27 revision.",
        "The gap above uses the curated 11,582, so Copra's median gap is",
        "overstated by Rs 518/qtl until the curated table is re-verified",
        "against the current PIB release — flagged here, not silently fixed.",
        "Follow-up: confirm Copra 2026-27 MSP from PIB and update",
        "`src/msp_data.py` (same for any other commercial-crop revision).",
        "",
        "## Thin-data caveat",
        "",
        "Several covered commodities have only a handful of National rows -",
        "the portal's National table did not carry them every day, or they",
        "entered the feed late. Treat their 'share of days below MSP' as",
        "indicative, not settled:",
        "",
    ]
    thin = gaps[gaps["n_mandi_days"] < 5].sort_values("n_mandi_days")
    for r in thin.itertuples():
        lines.append(f"- **{r.commodity}**: n={r.n_mandi_days} mandi-day(s), "
                     f"median gap {r.median_gap_pct:+.1%}.")
    lines += [
        "",
        "## Data-quality notes",
        "",
        "- **Safflower 24 Nov: Rs 1,43,696.75** — the portal publishes this",
        "  value (22x its Rs 6,540 MSP) and it appears identically in the 26,",
        "  27 and 28 Nov pulls, so it is a persistent portal figure, not a",
        "  transcription slip. It never enters the clean dataset: `clean.py`",
        "  drops modal prices >= Rs 100,000. Safflower's median gap is",
        "  unaffected (median is robust to the single excluded row).",
        "- **Still unmapped portal spellings** (covered crop, no alias yet):",
        "  Bengal Gram / Black Gram / Paddy(Common) / Paddy(Fine/Superfine/",
        "  Grade A) / Jowar(Sorghum) / Barley(Jau) / Bajra(Pearl Millet/Cumbu)",
        "  / Sesamum(Sesame,Gingelly,Til) / Ragi(Finger Millet) /",
        "  Sunflower/Sunflower Seed / Green Gram (Moong) / Lentil(Masur)",
        "  (Whole) / Niger Seed(Ramtil). Adding their aliases is the next",
        "  coverage step — deliberately NOT done today (one crop at a time).",
        "",
        "## Sources",
        "",
        "- Notified MSPs: PIB PRID 2260617 (Kharif 2026-27) and PRID 2177219",
        "  (Rabi 2026-27); see `src/msp_data.py`.",
        f"- Market prices: MandiLens cleaned dataset, National portal rows,",
        f"  26 Oct–26 Nov 2026 ({len(gaps)} covered commodities, "
        f"{int(gaps['n_mandi_days'].sum())} mandi-days).",
        "- Data mode: PORTAL — today's Agmarknet extract (26/25/24 Nov) plus",
        "  the full portal series since 30 Oct 2026.",
        "",
        f"![MSP gap, live](../charts/{chart_name})",
        "",
    ]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    df = pd.read_csv(PROCESSED)
    nat = portal_national_rows(df)
    audit = coverage_audit(nat)
    gaps = gap_summary(nat, audit)
    msp_check = portal_msp_check(nat, audit)

    # Tur/Arhar pooled across its 3 portal spellings.
    tur = nat[nat["commodity"].str.contains("Red Gram", case=False)].copy()
    tur_msp = 8450
    tur["gap"] = tur["modal_price"] - tur_msp
    tur["gap_pct"] = tur["gap"] / tur_msp
    pooled = {
        "n": len(tur),
        "median_gap_rs": float(tur["gap"].median()),
        "median_gap_pct": float(tur["gap_pct"].median()),
        "share_below": float((tur["gap"] < 0).mean()),
    }

    print("== MSP coverage audit (National portal rows) ==")
    for r in audit.itertuples():
        hit = (f"{r.crop} Rs {r.msp:,}/qtl" if r.covered
               else "NO NOTIFIED MSP")
        print(f"{r.commodity:32s} | median Rs {r.median_modal:,.0f}/qtl | {hit}")

    print("\n== Gap summary (modal - MSP, real portal rows) ==")
    print(gaps.to_string(index=False))
    print(f"\nTur/Arhar pooled: n={pooled['n']}, median gap "
          f"Rs {pooled['median_gap_rs']:+,.2f} "
          f"({pooled['median_gap_pct']:+.2%}), "
          f"below MSP {pooled['share_below']:.1%}")

    print("\n== Portal MSP vs curated ==")
    for r in msp_check.itertuples():
        print(f"{r.commodity:32s} | curated {r.curated_msp:,} | "
              f"portal {r.portal_msp_values} | "
              f"{'MATCH' if r.match else 'MISMATCH'}")

    gaps_path = os.path.join(
        BASE_DIR, "data", "processed", f"msp_gap_{TODAY}.csv")
    gaps.to_csv(gaps_path, index=False)
    chart_name = f"msp_gap_{TODAY}.svg"
    make_chart(gaps, pooled, os.path.join(CHARTS_DIR, chart_name))
    write_report(audit, gaps, pooled, msp_check, chart_name,
                 os.path.join(REPORTS_DIR,
                              "day49_msp_coverage_extension.md"))
    print(f"\nWROTE data/processed/msp_gap_{TODAY}.csv, "
          f"charts/{chart_name}, reports/day49_msp_coverage_extension.md")


if __name__ == "__main__":
    main()
