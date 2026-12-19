"""Simulation 4: permit certainty across administrations (and operating permits / lifetimes).
Bill: Sec.1401 (enacted text: no revoking, suspending or interfering with permits in effect on/after 6 Nov 2026
for non-federal sponsors, except court order, breach, fraud, urgent new harm, sponsor request, or (new in the passed
text) action "taken pursuant to any applicable law or regulation"; agency bears a clear-and-convincing
burden; where the agency acted in bad faith the sponsor recovers delay costs and 25-50% of project costs), Sec.1402
(suits over disparate treatment of a project type, with damages for delays more than 60 days past the deadlines), Sec.1110(c)(6) (remanded authorizations stay in effect), Sec.1203/1204 (NPDES and nationwide permit
terms 5 -> 10 years)."""
import os

from .. import experiments as ex
from .. import plots
from ..params import ASSUMPTIONS as A, BAAJA, ENGINE, FILE_1402, POLITICS
from . import regime_block, G3, fmt, save, sweep_table, table

SWEEP = ["halt_mult_1401", "halt_mult_1401_build", "win_1402", "lit_1402", "admin_1403", "halt_mult_off", "halt_mult_other", "p_kill_pre", "halt_len_pre",
         "admin_hold_mult", "admin_faa_delay"]


def run(n_runs, cal, res_dir, fig_dir):
    no1401 = dict(BAAJA, halt_mult=1.0, halt_mult_build=None, win_1402=0.0, admin_1403=1.0)   # BAAJA without Sec.1401-1403
    rows, halted, series = [], {}, {}
    for pname, path in POLITICS.items():
        b = ex.run_scenario({}, n_runs, cal, path)
        z = ex.run_scenario(BAAJA, n_runs, cal, path); y = ex.run_scenario(no1401, n_runs, cal, path)
        az, ay, ab = ex.aggregate(z, b), ex.aggregate(y, b), ex.aggregate(b)
        gain_1401 = {g: ex.band([a[f"GW {g}"] - c[f"GW {g}"] for a, c in zip(map(ex.totals, z), map(ex.totals, y))]) for g in G3}
        rows.append([pname, f"{ab['totals']['halted_GW_total']['mean']:.1f}", f"{ay['totals']['halted_GW_total']['mean']:.1f}",
                     f"{az['totals']['halted_GW_total']['mean']:.1f}"] + [fmt(gain_1401[g], 1, True) for g in G3])
        halted[pname] = dict(law=ab["totals"]["halted_GW_total"], no1401=ay["totals"]["halted_GW_total"], baaja=az["totals"]["halted_GW_total"])
        series[pname] = (ab, ay, az)
    base = ex.run_scenario({}, n_runs, cal)
    sw = ex.assumption_sweep(BAAJA, SWEEP, n_runs, cal, base)
    ab, ay, az = series["random (default)"]
    tech = [[t, f"{ab['by_type'][t]['halted']['mean']:.1f}", f"{az['by_type'][t]['halted']['mean']:.1f}",
             f"{ab['by_type'][t]['killed_by_courts_or_halts']['mean']:.1f} -> {az['by_type'][t]['killed_by_courts_or_halts']['mean']:.1f}"]
            for t in ab["by_type"] if ab["by_type"][t]["halted"]["mean"] > 0]
    ra = ENGINE["eia860"]["retirement_age"]
    life = [[t, f"{v['median_age']:.0f}", f"{v['mw_weighted_mean_age']:.0f}", f"{v['retired_since_2015_GW']:.1f}"] for t, v in ra.items()]
    # reading of Sec.1403(a)(2): FAA/DoD no-hazard determinations are advisory, so not "necessary" authorizations
    zf = ex.run_scenario(dict(BAAJA, faa_1403=False), n_runs, cal)
    zc = ex.run_scenario(BAAJA, n_runs, cal)
    faa = {g: ex.band([a[f"GW {g}"] - c[f"GW {g}"] for a, c in zip(map(ex.totals, zf), map(ex.totals, base))]) for g in G3}
    faa_c = {g: ex.band([a[f"GW {g}"] - c[f"GW {g}"] for a, c in zip(map(ex.totals, zc), map(ex.totals, base))]) for g in G3}
    faa_rows = [["BAAJA, Sec.1403 reaches FAA/DoD determinations (central)"] + [fmt(faa_c[g], 1, True) for g in G3],
                ["BAAJA, FAA/DoD determinations not 'necessary' (1403 does not reach the radar delay)"] + [fmt(faa[g], 1, True) for g in G3]]
    reg_md, reg_res = regime_block({"Current law": {}, "BAAJA": BAAJA, "BAAJA without Sec.1401-1403": no1401}, n_runs, cal)
    md = "\n\n".join([
        "# Simulation 4: permit certainty across administrations",
        "Current law starts inside a hostile term for wind and solar: the administration in office to January 2029 "
        "has held and slowed federal decisions on wind and solar since 2025 (the 2025 Interior memo requiring "
        "Secretary-level sign-off, DoD and FAA determinations delaying onshore wind, five offshore projects enjoined). "
        "The model applies this to January 2029 under current law: decisions due in the window are delayed, some held "
        "to its end, onshore wind's FAA/DoD clearance adds months, and permitted projects face a yearly halt hazard. "
        "After that, each change of administration hostile to a technology starts a new four-year term with the same "
        "hazard. Halt rates are per year and depend on the project's stage: a halt before construction is long and "
        "often fatal; one during construction is short and rarely fatal (2025: Revolution Wind and Empire Wind "
        "resumed within weeks). Offshore wind's rate is anchored on 2025's orders; others are ranges. "
        "Sec.1401 (no revoking or interfering with permits in effect) leaves a residual halt rate for its "
        "exceptions, by stage, set from the 2025-26 record (the share of that period's halts its exceptions would still "
        "allow): during construction (stop-work orders and suspensions) central "
        f"{100 * A['halt_mult_1401_build'][1]:.0f}%, range {100 * A['halt_mult_1401_build'][0]:.0f}-"
        f"{100 * A['halt_mult_1401_build'][2]:.0f}%; before construction (revocations, agency-requested remands) central "
        f"{100 * A['halt_mult_1401'][1]:.0f}%, range {100 * A['halt_mult_1401'][0]:.0f}-{100 * A['halt_mult_1401'][2]:.0f}%. "
        "The range runs from a narrow reading of the exception for action 'taken pursuant to any applicable law or "
        "regulation' to its literal text. Sec.1402 (suits over unequal treatment of a project type) is modelled by its "
        "dates: a claim on an EA/EIS decision can be filed once it is more than 60 days past its FRA deadline and no "
        f"earlier than 280 days after enactment (month {FILE_1402:.0f}, September 2027); a share "
        f"{A['win_1402'][1]:.0%} of held sponsors win (range {A['win_1402'][0]:.0%}-{A['win_1402'][2]:.0%}) and the "
        f"decision follows {A['lit_1402'][1]:.0f} months after filing (range {A['lit_1402'][0]:.0f}-{A['lit_1402'][2]:.0f}; "
        "2025-26 suits won relief in three weeks to three months). Sec.1403(b) (one-year clock on permits needing no EA or "
        f"EIS, with court enforcement) scales those delays and holds to {A['admin_1403'][1]:.0%} of current law.",
        "## Halted GW by political path, and what Sec.1401-1403 add (BAAJA with vs without them)",
        table(["political path", "halted GW, law", "BAAJA w/o 1401-1403", "BAAJA"] + [f"1401-1403 gain: {g}" for g in G3], rows),
        reg_md,
        "## Projects halted and cancelled, by technology (random politics; law vs BAAJA)",
        table(["technology", "halted, law", "halted, BAAJA", "cancelled (courts or halts)"], tech),
        "## Plant lifetimes (EIA-860 retired generators)",
        "Plants built from 2026 do not reach retirement age before 2041, so lifetimes do not change the 2041 totals. "
        "The bill's operating-permit terms (NPDES 10 years, Sec.1203) matter for existing gas plants' renewals, which "
        "this model does not track.",
        table(["technology", "median age at retirement", "MW-weighted mean", "GW retired since 2015"], life),
        "## Sensitivity (all provisions; other values central)", sweep_table(sw, SWEEP, ("halted_GW_total", "halted GW")),
        "## Reading of Sec.1403(a)(2): FAA/DoD determinations (BAAJA minus current law, random politics)",
        table(["reading"] + [f"gain: {g}" for g in G3], faa_rows),
    ])
    plots.grouped_bars(list(POLITICS), {"current law": [halted[p]["law"] for p in POLITICS],
                                        "BAAJA without 1401-1403": [halted[p]["no1401"] for p in POLITICS],
                                        "BAAJA": [halted[p]["baaja"] for p in POLITICS]},
                       os.path.join(fig_dir, "sim4_halted_GW.png"), "Sim 4: GW halted after hostile turnovers", "GW halted", fmt="{:.1f}")
    data = dict(regime_2021_25=reg_res, halted=halted, sweep=sw, lifetimes=ra, faa_reading=dict(central=faa_c, not_necessary=faa))
    save("sim4_certainty", data, md, res_dir)
    return md, data
