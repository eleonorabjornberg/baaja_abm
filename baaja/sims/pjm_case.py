"""PJM case study: what cost information should a developer have before a binding decision?

  python run.py --pjm-case --runs 100

One choice at a time, in PJM only (every other region and every other provision of the bill at current law), each
paired with PJM's current process under the same seeds:
  binding decision at the first cost estimate, or after the revised (re-studied) cost is known;
  agreement signed at the first result, or at the current-law agreement date.
The months from first result to agreement under PJM's current process are set to Transition Cycle 1's span from the
Phase I posting to the final retool (24 months, data/pjm_tc1.json): the calibrated model gives about 7, so the case adds
the difference after the calibrated study (restudy_extra). The request-level cost revision is drawn either from SPP's postings (the model's central
input) or from PJM TC1's (Phase I to the last posting each request reached, requests that stayed and those that left
after a later posting). A sweep over the months added finds where binding at the first estimate, signing at once, stops costing capacity. Reports, for requests made in PJM in the rule's first six years and by technology: MW leaving at the first
result, MW leaving at the agreement stage, MW signing, months from first result to agreement; and PJM capacity online
by November 2041. Writes results/pjm_case.md|json.
"""
import copy
import json
import os
from multiprocessing import Pool

import numpy as np

from .. import experiments as ex
from ..model import simulate, summarize
from ..params import REGIONS, TYPES
from . import save, table

PJM = REGIONS.index("PJM")
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")
TC1 = json.load(open(os.path.join(_D, "pjm_tc1.json")))
R_PJM = TC1["restudy"]["months_first_to_final"]
Q_PJM = TC1["restudy"]["pooled"]["q"]
LAW = dict(grid="agents")
DESIGN = dict(LAW, grid_2106=True, adopt_2106=1.0, adopt_only=["PJM"], screen_2106=0.0, planned_share_2106=0.0)
DESIGNS = [  # (label, overrides on DESIGN)
    ("binding at first estimate, sign at first result", dict(sdp_cost_2106=False, sdp_sign_2106="first")),
    ("binding at first estimate, sign at current-law date", dict(sdp_cost_2106=False, sdp_sign_2106="agreement")),
    ("binding after revised cost, sign at first result", dict(sdp_cost_2106=True, sdp_sign_2106="first")),
    ("binding after revised cost, sign at current-law date", dict(sdp_cost_2106=True, sdp_sign_2106="agreement")),
]
SOURCES = {"SPP revisions (model central)": None, "PJM TC1 revisions": Q_PJM}
CAL_GAP = 7.0          # months first result -> agreement for PJM in the calibrated model (checked in the report)
X_TC1 = R_PJM - CAL_GAP
SWEEP_X = (0, 3, 6, 9, 12, 17, 24, 30)
IX_TYPES = [t for t in TYPES if TYPES[t]["ix"]]
_CAL = {}


def _stats(rows, p):
    rule = p["ix_rule_month"]
    out = dict(GW_new=ex.totals(summarize(rows, p))["GW_new"], pjm_online=0.0, by_type={})
    for r in rows:
        if not TYPES[r["type"]]["ix"]:
            continue
        inp = r["region"] == PJM
        on = r["done"] & (r["tCOD"] <= r["T"])
        out["pjm_online"] += r["mw"] * (inp & on).sum() / 1000
        coh = inp & ~r["seeded"] & (r["t0"] >= rule) & (r["t0"] < rule + 72) & r["entered"]
        st = r["stage"]
        sg = coh & (st == 3)
        wait = (r["tIA"] - r["tres"])[sg]
        out["by_type"][r["type"]] = dict(
            requests=r["mw"] * coh.sum() / 1000, left_first=r["mw"] * (coh & (st == 1)).sum() / 1000,
            left_agreement=r["mw"] * (coh & (st == 2)).sum() / 1000, signed=r["mw"] * sg.sum() / 1000,
            other=r["mw"] * (coh & (st == 0)).sum() / 1000, online=r["mw"] * (coh & on).sum() / 1000,
            months_result_to_agreement=float(wait.mean()) if len(wait) else np.nan,
            months_request_to_agreement=float((r["tIA"] - r["t0"])[sg].mean()) if sg.any() else np.nan,
            n_signed=int(sg.sum()))
    return out


def _one(job):
    key, over, seed = job
    p = ex.params(over, _CAL["cal"])
    return key, seed, _stats(simulate(p, seed, ex.politics_draw(seed, len(p["turnovers"]))), p)


def _init(cal):
    _CAL["cal"] = cal


def _cases():
    c = []
    for src, q in SOURCES.items():
        base = dict(restudy_q=q, restudy_extra={"PJM": X_TC1})
        c.append((f"{src}|current process", dict(LAW, **base)))
        for name, o in DESIGNS:
            c.append((f"{src}|{name}", dict(DESIGN, **base, **o)))
    for X in SWEEP_X:                                   # break-even: months from first result to agreement
        for src, q in SOURCES.items():
            base = dict(restudy_q=q, restudy_extra={"PJM": X})
            c.append((f"sweep X={X} {src}|current process", dict(LAW, **base)))
            c.append((f"sweep X={X} {src}|binding at first estimate, sign at first result",
                      dict(DESIGN, **base, **DESIGNS[0][1])))
    return c


def _band(x):
    x = np.asarray(x, float)
    return dict(mean=float(np.nanmean(x)), p5=float(np.nanpercentile(x, 5)), p95=float(np.nanpercentile(x, 95)))


def run(n_runs, cal, res_dir, procs=None, sweep_runs=None):
    sweep_runs = sweep_runs or max(10, n_runs // 2)
    cases = _cases()
    jobs = [(k, o, s) for k, o in cases for s in range(sweep_runs if k.startswith("sweep") else n_runs)]
    with Pool(procs or os.cpu_count(), initializer=_init, initargs=(cal,)) as pool:
        out = pool.map(_one, jobs, chunksize=4)
    R = {}
    for k, s, st in out:
        R.setdefault(k, {})[s] = st
    res = {}
    for k in R:
        grp, name = k.split("|", 1)
        L = R[f"{grp}|current process"]
        seeds = sorted(R[k])
        res[k] = dict(
            pjm_online=_band([R[k][s]["pjm_online"] for s in seeds]),
            diff_pjm_online=_band([R[k][s]["pjm_online"] - L[s]["pjm_online"] for s in seeds]),
            diff_GW_new=_band([R[k][s]["GW_new"] - L[s]["GW_new"] for s in seeds]),
            by_type={t: {m: float(np.nanmean([R[k][s]["by_type"][t][m] for s in seeds if t in R[k][s]["by_type"]]))
                         for m in ("requests", "left_first", "left_agreement", "signed", "other", "online",
                                   "months_result_to_agreement", "months_request_to_agreement")}
                     for t in IX_TYPES if t in R[k][seeds[0]]["by_type"]})
        bt = res[k]["by_type"]
        sg = sum(v["signed"] for v in bt.values())
        res[k]["total"] = dict({m: sum(v[m] for v in bt.values())
                                for m in ("requests", "left_first", "left_agreement", "signed", "other", "online")},
                               months_result_to_agreement=_gap(bt),
                               months_request_to_agreement=(sum(v["months_request_to_agreement"] * v["signed"]
                                                                for v in bt.values() if v["signed"] > 0) / sg)
                               if sg else float("nan"))
    res["_meta"] = dict(n_runs=n_runs, sweep_runs=sweep_runs, restudy_months_pjm=R_PJM, extra_months_tc1=X_TC1,
                        tc1_restudy=dict((a, {x: TC1["restudy"][a][x] for x in ("n", "median", "q10", "q90", "share_down")})
                                         for a in ("stayed", "left_after_a_later_posting", "pooled")),
                        sweep_X=list(SWEEP_X), designs=[d for d, _ in DESIGNS], sources=list(SOURCES))
    res["_meta"]["sweep_gap"] = {src: [_gap(res[f"sweep X={X} {src}|current process"]["by_type"]) for X in SWEEP_X]
                                 for src in SOURCES}
    res["_meta"]["break_even"] = {src: break_even(res, src) for src in SOURCES}
    md = report(res)
    save("pjm_case", res, md, res_dir)
    return md, res


def _gap(bt):
    sg = sum(v["signed"] for v in bt.values())
    return sum(v["months_result_to_agreement"] * v["signed"] for v in bt.values() if v["signed"] > 0) / sg if sg else float("nan")


def break_even(res, src):
    """Months from first result to agreement under the current process (measured) at which binding at the first
    estimate, signing at once, stops losing PJM capacity online by Nov 2041 (linear between swept points); None if it
    loses at every swept point."""
    m = res["_meta"]
    xs = m["sweep_gap"][src]
    ys = [res[f"sweep X={X} {src}|binding at first estimate, sign at first result"]["diff_pjm_online"]["mean"] for X in m["sweep_X"]]
    if ys[0] >= 0:
        return float(xs[0])
    for (x0, y0), (x1, y1) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
        if y0 < 0 <= y1:
            return float(x0 + (x1 - x0) * (-y0) / (y1 - y0))
    return None


def _sum(bt, m):
    return sum(v[m] for v in bt.values())


def report(res):
    m = res["_meta"]
    parts = ["# PJM case study: what a developer knows before a binding decision",
             f"Mean [5th, 95th percentile] across {m['n_runs']} paired runs. Each design applies in PJM only, with "
             "every other region and every other provision of the bill at current law, and is paired with PJM's "
             f"current process under the same seeds. Under the current process, {m['extra_months_tc1']:.0f} months are "
             "added after the calibrated study so that the first result comes about "
             f"{m['restudy_months_pjm']:.0f} months before the agreement, PJM TC1's span from the Phase I posting to its "
             "final retool. No entry screen and no published locations. Cohort: requests made in PJM in the rule's first "
             "six years; GW are of nameplate capacity."]
    for src in m["sources"]:
        rows = []
        L = res[f"{src}|current process"]
        for name in ["current process"] + m["designs"]:
            x = res[f"{src}|{name}"]; bt = x["by_type"]
            sg = _sum(bt, "signed")
            wait = _gap(bt)
            rows.append([name, f"{_sum(bt, 'requests'):.1f}", f"{_sum(bt, 'left_first'):.1f}", f"{_sum(bt, 'left_agreement'):.1f}",
                         f"{sg:.1f}", f"{wait:.1f}", f"{x['pjm_online']['mean']:.1f}",
                         "" if name == "current process" else
                         f"{x['diff_pjm_online']['mean']:+.1f} [{x['diff_pjm_online']['p5']:+.1f}, {x['diff_pjm_online']['p95']:+.1f}]"])
        parts += [f"## {src}", table(["design", "cohort requests, GW", "leave at first result", "leave at agreement stage",
                                      "sign", "months first result to agreement", "PJM GW online Nov 2041",
                                      "vs current process"], rows)]
        trows = []
        for t in L["by_type"]:
            r0 = L["by_type"][t]
            line = [t, f"{r0['signed']:.1f}", f"{r0['months_result_to_agreement']:.1f}"]
            for name in m["designs"]:
                r1 = res[f"{src}|{name}"]["by_type"][t]
                line.append(f"{r1['signed'] - r0['signed']:+.1f} GW, {r1['months_result_to_agreement'] - r0['months_result_to_agreement']:+.1f} mo")
            trows.append(line)
        parts += ["By technology: GW signing and months from first result to agreement under the current process, "
                  "then each design's change.",
                  table(["technology", "current: GW sign", "current: months"] + [f"{d}" for d in m["designs"]], trows)]
    srows = []
    for i, X in enumerate(m["sweep_X"]):
        srows.append([f"{X}"] + [f"{m['sweep_gap'][src][i]:.0f}" for src in m["sources"]] +
                     [f"{res[f'sweep X={X} {src}|binding at first estimate, sign at first result']['diff_pjm_online']['mean']:+.1f}"
                      for src in m["sources"]])
    be = m["break_even"]
    parts += ["## Break-even: months from first result to agreement",
              f"Binding at the first estimate and signing at once, minus PJM's current process, PJM GW online by Nov "
              f"2041 ({m['sweep_runs']} paired runs per point). Months are added after the calibrated study in both runs; "
              "the measured gap is the mean for requests that sign under the current process.",
              table(["months added"] + [f"gap, {s}" for s in m["sources"]] + [f"GW, {s}" for s in m["sources"]], srows),
              "Break-even gap (months): " + "; ".join(
                  f"{s}: {('%.0f' % v) if v is not None else 'not reached'}" for s, v in be.items()),
              "## PJM TC1 cost revisions (data/pjm_tc1.json)",
              table(["group", "n", "median log change", "10th pct", "90th pct", "share falling"],
                    [[g, str(v["n"]), f"{v['median']:+.2f}", f"{v['q10']:+.2f}", f"{v['q90']:+.2f}", f"{v['share_down']:.2f}"]
                     for g, v in m["tc1_restudy"].items()])]
    return "\n\n".join(parts) + "\n"
