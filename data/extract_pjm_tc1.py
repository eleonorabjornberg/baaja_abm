"""PJM Transition Cycle 1: one cohort tracked across its four public cost postings.

  python3 -I data/extract_pjm_tc1.py raw/pjm_tc1

Inputs (downloaded 1 Dec 2026 from pjm.com/pjmfiles/pub/planning/project-queues/Cluster-Reports/TC1/):
  TC1_PH1_Executive_Summary.htm    Phase I System Impact Study,  v1.00 released 2024-05-16
  TC1_PH2_Executive_Summary.htm    Phase II,                      v1.00 released 2024-12-18
  TC1_PH3_Executive_Summary.htm    Phase III,                     v1.00 released 2025-09-18
  TC1_FINAL_Executive_Summary.htm  Final (Retool 2),              v2.00 released 2026-05-14
Each has a New Services Request List (project ID, state, status, owner, MFO/MWE/MWC MW, resource type) and a Network
Cost Summary (TOIF, physical interconnection, system reliability, affected system, additional charges, total cost).
A project that is in the Phase I list and missing from a later list has left the cycle by that posting (at the
decision point after the earlier phase, or during the next phase). It stays in the Phase I denominator; its later
costs are missing, never zero. (PJM's queue export, PlanningQueues.xml, lists these projects under their old serial
queue numbers, "moved to TC1", with no TC1 withdrawal dates, so it adds nothing here.)
Writes data/pjm_tc1.json (per-project panel and cohort summaries).
"""
import html
import json
import os
import re
import sys
from datetime import date

import numpy as np

POST = [("PH1", "Phase I", "2024-05-16"), ("PH2", "Phase II", "2024-12-18"), ("PH3", "Phase III", "2025-09-18"),
        ("FINAL", "Final (Retool 2)", "2026-05-14")]
TECH = [("storage", "Storage"), ("battery", "Storage"), ("bess", "Storage"), ("solar", "Solar"), ("wind", "Wind"),
        ("gas", "Gas"), ("nuclear", "Other"), ("hydro", "Other"), ("hvdc", "Other")]


def tech(s):
    s = s.lower()
    if ("solar" in s) and any(k in s for k in ("storage", "battery", "bess")):
        return "Solar + storage"
    if "offshore" in s:
        return "Offshore wind"
    for k, v in TECH:
        if k in s:
            return v
    return "Other"


def rows(table_html):
    out = []
    for tr in re.split(r"<tr[^>]*>", table_html)[1:]:
        cells = re.split(r"<t[dh][^>]*>", tr)[1:]
        out.append([re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c))).strip() for c in cells])
    return out


def table_after(t, marker):
    i = t.find(marker)
    if i < 0:
        return []
    j = t.find("<table", i); k = t.find("</table>", j)
    return rows(t[j:k])


def num(s):
    s = s.replace("$", "").replace(",", "").replace("MW", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def parse(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
    req = {}
    for r in table_after(t, "New Services Request List"):
        if len(r) >= 10 and re.match(r"^A[EFG]\d-\d{3}$", r[0]):
            req[r[0]] = dict(state=r[2], status=r[3], owner=r[4], mfo=num(r[5]), mwe=num(r[6]), mwc=num(r[7]),
                             ptype=r[8], resource=r[9], tech=tech(r[9]))
    cost = {}
    rr = []
    for m in re.finditer(r"<table", t):                     # the cost table: header has TOIF and Total Cost
        body = rows(t[m.start():t.find("</table>", m.start())])
        hdr = [c for r in body[:3] for c in r]
        if "Total Cost" in hdr and any("Interconnection Facilities" in c for c in hdr):
            rr = body; break
    for r in rr:
        if r and re.match(r"^A[EFG]\d-\d{3}$", r[0]):
            v = [num(x) for x in r[1:]]
            v = [x for x in v if x is not None]
            if v:
                cost[r[0]] = dict(total=v[-1], parts=v[:-1])
    return req, cost


def main(d):
    P = {}
    for key, name, rel in POST:
        req, cost = parse(os.path.join(d, f"TC1_{key}_Executive_Summary.htm"))
        P[key] = dict(name=name, released=rel, req=req, cost=cost)
        print(key, "requests", len(req), "costed", len(cost), "MW", round(sum(x["mfo"] or 0 for x in req.values())))
    base = P["PH1"]["req"]
    keys = [k for k, _, _ in POST]
    panel = {}
    for pid, r in base.items():
        row = dict(tech=r["tech"], resource=r["resource"], state=r["state"], owner=r["owner"], mfo=r["mfo"], mwc=r["mwc"])
        last = None
        for k in keys:
            inl = pid in P[k]["req"]
            c = P[k]["cost"].get(pid, {}).get("total")
            row[f"in_{k}"] = inl
            row[f"cost_{k}"] = c if inl else None          # missing once the project has left, never zero
            row[f"status_{k}"] = P[k]["req"][pid]["status"] if inl else None
            row[f"mfo_{k}"] = P[k]["req"][pid]["mfo"] if inl else None
            if inl:
                last = k
        row["last_posting"] = last
        panel[pid] = row
    not_p1 = {k: sorted(set(P[k]["req"]) - set(base)) for k in keys[1:]}

    def mw(sel):
        return float(sum(panel[p]["mfo"] or 0 for p in sel))

    techs = sorted({r["tech"] for r in panel.values()})
    stages = []
    tot0 = mw(panel)
    for a, b in zip(keys[:-1], keys[1:]):
        alive = [p for p in panel if panel[p][f"in_{a}"]]
        left = [p for p in alive if not panel[p][f"in_{b}"]]
        stay = [p for p in alive if panel[p][f"in_{b}"]]
        # cost change among those with a cost in both postings (in $/kW of the earlier MFO)
        both = [p for p in stay if panel[p][f"cost_{a}"] is not None and panel[p][f"cost_{b}"] is not None]
        ch = [(panel[p][f"cost_{b}"] - panel[p][f"cost_{a}"]) for p in both]
        lg = [np.log((panel[p][f"cost_{b}"] + 1e5) / (panel[p][f"cost_{a}"] + 1e5)) for p in both]
        kw = lambda p, k: panel[p][f"cost_{k}"] / (panel[p]["mfo"] * 1000) if panel[p][f"cost_{k}"] is not None and panel[p]["mfo"] else None
        kw_left = [kw(p, a) for p in left if kw(p, a) is not None]
        kw_stay = [kw(p, a) for p in stay if kw(p, a) is not None]
        by = {}
        for tch in techs:
            al = [p for p in alive if panel[p]["tech"] == tch]
            if al:
                by[tch] = dict(mw_alive=mw(al), mw_left=mw([p for p in left if panel[p]["tech"] == tch]))
        stages.append(dict(
            frm=a, to=b, months=round((date.fromisoformat(P[b]["released"]) - date.fromisoformat(P[a]["released"])).days / 30.44, 1),
            n_alive=len(alive), mw_alive=mw(alive), n_left=len(left), mw_left=mw(left),
            share_left_of_alive=mw(left) / mw(alive) if alive else None, share_left_of_cohort=mw(left) / tot0,
            n_cost_both=len(both), total_cost_change_usd=float(sum(ch)),
            cost_down=int(sum(x < 0 for x in ch)), cost_up=int(sum(x > 0 for x in ch)), cost_same=int(sum(x == 0 for x in ch)),
            dlog_median=float(np.median(lg)) if lg else None,
            pct_change_median=float(np.expm1(np.median(lg))) if lg else None,
            usd_kw_at_from_median_left=float(np.median(kw_left)) if kw_left else None,
            usd_kw_at_from_median_stayed=float(np.median(kw_stay)) if kw_stay else None,
            by_tech=by))
    first_to_last = [p for p in panel if panel[p]["cost_PH1"] is not None and panel[p]["cost_FINAL"] is not None]
    def logq(sel, last):
        a_ = np.array([panel[p]["cost_PH1"] / (panel[p]["mfo"] * 1000) for p in sel])
        b_ = np.array([panel[p][f"cost_{last(p)}"] / (panel[p]["mfo"] * 1000) for p in sel])
        a1 = a_ > 1
        d1 = np.log(np.maximum(b_[a1], 1.0) / a_[a1])
        return d1, dict(n=int(a1.sum()), median=float(np.median(d1)), q10=float(np.quantile(d1, .1)),
                        q90=float(np.quantile(d1, .9)), share_down=float((d1 < 0).mean()),
                        q=[float(np.quantile(d1, k / 100)) for k in range(101)])
    ok = lambda p: panel[p]["mfo"] and panel[p]["cost_PH1"] is not None
    stayed = [p for p in panel if ok(p) and panel[p]["in_FINAL"]]
    later = [p for p in panel if ok(p) and not panel[p]["in_FINAL"] and panel[p]["in_PH2"]]
    never = [p for p in panel if ok(p) and not panel[p]["in_PH2"]]
    _, rs = logq(stayed, lambda p: "FINAL")
    _, rl = logq(later, lambda p: panel[p]["last_posting"])
    _, rp = logq(stayed + later, lambda p: panel[p]["last_posting"])
    kw1 = lambda sel: float(np.median([panel[p]["cost_PH1"] / (panel[p]["mfo"] * 1000) for p in sel]))
    restudy = dict(
        definition="log change in $/kW (Phase I MFO) from Phase I to the final posting, requests with a positive Phase I "
                   "cost, floored at $1/kW; the same definition as SPP's Phase 2 to latest posting (spp_restudy.json)",
        months_first_to_final=round((date(2026, 5, 14) - date(2024, 5, 16)).days / 30.44, 1),
        stayed=rs, left_after_a_later_posting=rl, pooled=rp,
        mw_share={"stayed": mw(stayed) / tot0, "left after a later posting": mw(later) / tot0,
                  "left before any later posting": mw(never) / tot0},
        usd_kw_PH1_median={"stayed": kw1(stayed), "left after a later posting": kw1(later),
                           "left before any later posting": kw1(never)})
    out = dict(
        meta=dict(source="PJM TC1 System Impact Study executive summaries (Phase I, II, III, Final Retool 2), "
                         "pjm.com/pjmfiles/pub/planning/project-queues/Cluster-Reports/TC1/, downloaded 2026-12-01",
                  postings=[dict(key=k, name=n, released=r, n_requests=len(P[k]["req"]), n_costed=len(P[k]["cost"]),
                                 mw=float(sum(x["mfo"] or 0 for x in P[k]["req"].values()))) for k, n, r in POST],
                  cohort="projects in the Phase I request list; MW = maximum facility output (MFO) at Phase I",
                  not_in_phase1=not_p1,
                  note="a project missing from a later list has left the cycle; its later costs are missing (null), "
                       "never zero. Dollar totals are PJM's planning-level estimates, nominal."),
        cohort=dict(n=len(panel), mw=tot0, by_tech={t: mw([p for p in panel if panel[p]["tech"] == t]) for t in techs}),
        stages=stages, restudy=restudy,
        phase1_to_final=dict(n=len(first_to_last),
                             pct_change_median=float(np.expm1(np.median([np.log((panel[p]["cost_FINAL"] + 1e5) / (panel[p]["cost_PH1"] + 1e5)) for p in first_to_last]))) if first_to_last else None),
        panel=panel)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pjm_tc1.json"), "w"), indent=1)
    for s in stages:
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in s.items() if k != "by_tech"})


if __name__ == "__main__":
    main(sys.argv[1])
