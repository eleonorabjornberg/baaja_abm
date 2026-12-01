"""Figure for the PJM case study: how PJM Transition Cycle 1's cost estimates changed between postings and where the
cohort's capacity left. Reads data/pjm_tc1.json (data/extract_pjm_tc1.py); writes figures/pjm_tc1.png."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

KEYS = ["PH1", "PH2", "PH3", "FINAL"]
LABELS = ["Phase I\nMay 2024", "Phase II\nDec 2024", "Phase III\nSep 2025", "Final retool\nMay 2026"]
TECH = ["Solar", "Solar + storage", "Storage", "Wind", "Offshore wind", "Gas", "Other"]
COL = ["#f2a600", "#f47230", "#257de0", "#00b894", "#6a4ce2", "#666666", "#b0b0b0"]
C_STAY, C_LEFT, C_EARLY = "#257de0", "#f47230", "#9c9c9c"


def _kw(r, k):
    c = r.get(f"cost_{k}")
    return None if c is None or not r["mfo"] else max(c / (r["mfo"] * 1000), 1.0)


def make(data="data/pjm_tc1.json", path="figures/pjm_tc1.png"):
    d = json.load(open(data))
    P = {k: v for k, v in d["panel"].items() if v["in_PH1"]}
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.8), gridspec_kw=dict(width_ratios=[1.05, 1]))
    x = np.arange(4)
    groups = {"in the final retool": [], "left after a later posting": [], "left before Phase II": []}
    for r in P.values():
        ys = [_kw(r, k) for k in KEYS]
        n = KEYS.index(r["last_posting"]) + 1
        g = "in the final retool" if n == 4 else ("left before Phase II" if n == 1 else "left after a later posting")
        groups[g].append(ys[:n])
        if n > 1:
            a.plot(x[:n], ys[:n], color=C_STAY if n == 4 else C_LEFT, lw=0.5, alpha=0.25, zorder=1)
            if n < 4:
                a.plot(x[n - 1], ys[n - 1], "x", color=C_LEFT, ms=3.5, mew=0.8, alpha=0.6, zorder=2)
    early = [y[0] for y in groups["left before Phase II"] if y[0] is not None]
    a.scatter(np.full(len(early), -0.12) + np.random.default_rng(0).uniform(-0.06, 0.06, len(early)), early, s=6,
              color=C_EARLY, alpha=0.6, zorder=2, lw=0)
    for g, c in (("in the final retool", C_STAY), ("left after a later posting", C_LEFT)):
        med = []
        for i in range(4):
            v = [y[i] for y in groups[g] if len(y) > i and y[i] is not None]
            med.append(np.median(v) if len(v) >= 10 else np.nan)
        a.plot(x, med, color=c, lw=2.2, marker="o", ms=5, zorder=4,
               label=f"median, {g} ({len(groups[g])})")
    a.plot([-0.12], [np.median(early)], marker="o", ms=6, color=C_EARLY, zorder=4,
           label=f"median, left before Phase II ({len(early)})")
    a.set_yscale("log"); a.set_ylim(1, 5000)
    a.set_xticks(x); a.set_xticklabels(LABELS, fontsize=8); a.set_xlim(-0.35, 3.2)
    a.set_ylabel("network upgrade estimate, $/kW (log scale)", fontsize=9)
    a.set_title("Cost estimates for each request, by posting", fontsize=10, loc="left")
    a.legend(frameon=False, fontsize=7.5, loc="upper right")
    ex = d["meta"]["note"]
    # right: MW of the Phase I cohort still in the cycle at each posting, by technology
    mw = np.zeros((len(TECH), 4))
    for r in P.values():
        n = KEYS.index(r["last_posting"]) + 1
        t = r["tech"] if r["tech"] in TECH else "Other"
        mw[TECH.index(t), :n] += r["mfo"] / 1000
    bot = np.zeros(4)
    for i, t in enumerate(TECH):
        b.bar(x, mw[i], bottom=bot, color=COL[i], width=0.62, edgecolor="white", linewidth=1, label=t)
        bot += mw[i]
    for i, s in enumerate(d["stages"]):
        b.text(i + 0.5, bot[i] + 7, f"{s['mw_left']/1000:.1f} GW left\n{100*s['share_left_of_alive']:.0f}% of what "
               f"remained\nover {s['months']:.0f} months", ha="center", va="bottom", fontsize=7.2, color="#191919")
        b.annotate("", xy=(i + 0.69, bot[i + 1] + 2.5), xytext=(i + 0.31, bot[i] + 2.5),
                   arrowprops=dict(arrowstyle="->", color="#666666", lw=0.8))
    for i in range(4):
        b.text(i, bot[i] + 0.6, f"{bot[i]:.1f}", ha="center", va="bottom", fontsize=8, color="#191919")
    b.set_ylim(0, bot[0] * 1.38)
    b.set_xticks(x); b.set_xticklabels(LABELS, fontsize=8)
    b.set_ylabel("GW of the Phase I cohort still in the cycle", fontsize=9)
    b.set_title("Where the capacity left", fontsize=10, loc="left")
    h, l = b.get_legend_handles_labels()
    b.legend(h[::-1], l[::-1], frameon=False, fontsize=7.5, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    for ax in (a, b):
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.tick_params(labelsize=8)
    fig.text(0.01, 0.005, "Source: PJM TC1 System Impact Study executive summaries; data/pjm_tc1.json. Requests in the "
             "Phase I list (306; 62.6 GW maximum facility output). A request missing from a later posting has left; "
             "its later costs are not observed.", fontsize=6.8, color="#666666")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig.savefig(path, dpi=200); plt.close(fig)
    return path


if __name__ == "__main__":
    print(make())
