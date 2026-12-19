"""Simulation 3: grid access - interconnection and transmission.
Bill (enacted text, signed 3 Dec 2026): Sec.2106 (FERC rule within 18 months requiring each Transmission Organization,
i.e. RTO/ISO, to file a consolidated interconnection + regional planning process within 2 years: published interconnection
locations with an upfront, fixed, subregional per-MW fee, a single decision point, non-refundable security, withdrawal
penalties; FERC may find existing processes compliant), Sec.2110 (FERC rulemaking within 1 year on
computing/AI queue practices; no speed target), Sec.2101-2103 (transmission permitting, planning).
The text fixes no size for either effect, so this simulation is a sweep, not a point estimate."""
import os

from .. import experiments as ex
from .. import plots
from ..params import BAAJA, IX_CPP_TEMPLATE, IX_GAP_LAW, IX_LAW, IXB
from . import regime_block, G3, fmt, headline, save, table

# 0.10 = R4's central (adoption 0.5 x the remaining gap); IX_GAP_LAW["central"] = ERCOT pace against current-law RTO
# times; 0.25 = the high end; IX_CPP_TEMPLATE = full adoption of SPP's CPP design (unproven sensitivity)
CUTS = [0.0, 0.05, 0.10, IX_GAP_LAW["central"], 0.25, IX_CPP_TEMPLATE]


def run(n_runs, cal, res_dir, fig_dir):
    base = ex.run_scenario({}, n_runs, cal)
    out, lines = [], {g: [] for g in G3}
    rule = {}
    for c in CUTS:
        a = ex.aggregate(ex.run_scenario(dict(BAAJA, ix_cut_rto=c), n_runs, cal), base)
        out.append((c, a))
        for g in G3:
            lines[g].append(a["diff_vs_baseline"][f"GW {g}"])
    for m in (30, 54):   # timing of the rules, at a 10% cut (range of ix_rule_month)
        rule[m] = ex.aggregate(ex.run_scenario(dict(BAAJA, ix_cut_rto=0.10, ix_rule_month=m), n_runs, cal), base)["diff_vs_baseline"]
    rows = [[f"{100*c:.0f}%" + (" (CPP template)" if c == IX_CPP_TEMPLATE else " (ERCOT pace)" if c == IX_GAP_LAW["central"] else ""), fmt(a["diff_vs_baseline"]["GW_total"], 1, True)] + [fmt(a["diff_vs_baseline"][f"GW {g}"], 1, True) for g in G3]
            + [f"{100*a['diff_vs_baseline']['renewable share of new TWh']['mean']:+.2f}"] for c, a in out]
    b = ex.aggregate(base)["by_type"]
    ixrows = [[t, f"{b[t]['median_months_to_COD']['mean']:.0f}"] for t in ("Solar", "Onshore wind", "Offshore wind", "Gas", "Storage", "Geothermal")]
    reg_md, reg_res = regime_block({"Current law": {}, "BAAJA, 0% cut": BAAJA, "BAAJA, 10% cut": dict(BAAJA, ix_cut_rto=0.10)}, n_runs, cal)
    rst_md, rst_res = regime_block({"Current law": {}, "BAAJA, 0% cut": BAAJA}, n_runs, cal,
                                   title="Same comparison if wind and solar credits were restored for requests from Feb 2029 "
                                         "(regime \"post-OBBBA, restored 2029\"; no such bill has passed)",
                                   regime="post-OBBBA, restored 2029")
    md = "\n\n".join([
        "# Simulation 3: grid access",
        "All data-based BAAJA provisions are on in every row; only the Sec.2106 study-time cut varies. Sec.2106 (FPA "
        "s.228) applies to Transmission Organizations (RTO/ISO markets) only. SPP is excluded: its Consolidated Planning "
        "Process (FERC ER26-414, approved 13 Mar 2026) already has the single decision point, fixed subregional per-MW "
        "fees, non-refundable security and withdrawal penalties s.228 describes, and s.228(d) lets FERC find an "
        "existing process compliant. The cut therefore applies to projects in CAISO, ISO-NE, MISO, NYISO and PJM; "
        "ERCOT (outside FERC's jurisdiction for these rules), SPP, the Southeast and the non-ISO West are unaffected. "
        "Sec.2110 applies to all public-utility transmission providers and sets no target (central 0%, range 0-10%). "
        "The cut is measured against current law, which already includes Order No. 2023 compliance (PJM's cycle "
        "process, MISO's one-restudy rule ER26-3813, CAISO's zonal intake): central request-to-agreement times of "
        f"about {32.9 * sum(IX_LAW[r][1] for r in ('PJM', 'MISO', 'CAISO', 'NYISO', 'ISO-NE')) / 5:.0f} months for "
        "requests from 2027, against "
        f"{32.9 * IX_LAW['ERCOT'][1]:.0f} in ERCOT. For Sec.2106 the evidence gives a bracket, not a point: no measured "
        "shortening from past queue reforms (floor 0%), and ERCOT's pace as a ceiling, a "
        f"{100 * IX_GAP_LAW['central']:.0f}% cut at central current-law times ({100 * max(IX_GAP_LAW['low'], 0):.0f}% "
        f"to {100 * IX_GAP_LAW['high']:.0f}% across the current-law range). The previous version of this model used "
        f"{100 * IXB['ercot_gap_cut']:.0f}%, which compared ERCOT with 2015-19 CAISO/MISO requests rather than with "
        "current law. Reaching ERCOT's pace fully would also need energy-only interconnection, which the bill does not "
        f"mandate. The last row ({100 * IX_CPP_TEMPLATE:.0f}%) is full adoption of SPP's CPP design (about 14 months on "
        "paper); no CPP agreement has yet been signed, so it is a sensitivity, not a ceiling. "
        "The cut applies to study months after the rules take effect (central month 40, early 2030).",
        "## GW gained vs current law by interconnection cut",
        table(["study-time cut", "total GW", "renewable GW", "gas GW", "storage GW", "renewable share pts"], rows),
        reg_md,
        rst_md,
        "## Timing of the rules (10% cut)",
        table(["rules affect studies from", "renewable GW", "gas GW"],
              [[f"month {m}", fmt(d["GW Renewable (new)"], 1, True), fmt(d["GW Fossil (gas)"], 1, True)] for m, d in rule.items()]),
        "## Median months from request to signed agreement by request year (regions with reliable agreement dates)",
        table(["region"] + [str(y) for y in range(2012, 2022)],
              [[r] + [f"{IXB['median_by_cohort'][r].get(str(y), float('nan')):.0f}" for y in range(2012, 2022)] for r in IXB["regions_used"]]),
        "## Why grid access dominates: current-law median months from request to operation (LBNL-calibrated)",
        table(["technology", "months"], ixrows),
    ])
    plots.sweep([100 * c for c in CUTS], lines, os.path.join(fig_dir, "sim3_grid_sweep.png"),
                "Sim 3: GW gained vs interconnection study-time cut (all other provisions on)", "study-time cut (%)", "GW vs current law")
    data = dict(regime_2021_25=reg_res, regime_restored_2029=rst_res, cuts=CUTS, results={str(c): a for c, a in out}, rule_timing={str(k): v for k, v in rule.items()})
    save("sim3_grid", data, md, res_dir)
    return md, data
