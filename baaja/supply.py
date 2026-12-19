"""Supply and resource adequacy by region and year (Phase 1).

Installed capacity = existing fleet (EIA-860, end-2025) - retirements + model additions (projects reaching operation
from the interconnection queue, by region). On-peak accredited capacity ('firm' in the code) follows NERC's reserve-margin convention: dispatchable
resources at net summer capacity; wind, solar and batteries at an on-peak share; plus NERC's net firm transfers.
Reserve margin = firm / net internal demand - 1, compared with NERC's reference margin level (RML).

Model year k (months 12k..12k+11 from Nov 2026) is labelled peak year 2027 + k: capacity online by October counts
for the next summer peak. Projects built from 2026 do not retire before 2041.

PJM is counted on PJM's own accredited (UCAP) basis [R6, 19 Dec 2026]: every resource at its PJM ELCC class rating
for that delivery year (2026 ELCC/RRS, Figures 25-30), demand response as supply at its rating, against the forecast
pool requirement FPR x 50/50 summer peak (2026 load forecast). Mixing NERC's installed-margin RML with national
on-peak shares overstated solar's contribution in PJM about fourfold. MISO demand and margin follow the 2026 OMS-MISO
survey (status-quo accreditation; DLOL is a paired sensitivity, `miso_dlol`). Units kept open by DOE section 202(c)
orders count until `doe202c_last`. Retirements dated after the summer peak (month 9 or later) count that summer.

Data [D]: data/fleet_targets.json (EIA-860/860M/923), data/demand_targets.json (NERC 2025 LTRA),
data/adequacy_2026.json (PJM 2026 load forecast and ELCC/RRS, 2026 OMS-MISO survey, DOE 202(c) orders),
data/engine_inputs.json (age at retirement). Assumptions [A]: SUPPLY_ASSUMPTIONS below, each with a range.
"""
import numpy as np

from .params import ENGINE, REGIONS, _load

FLEET = _load("fleet_targets.json")
DEMAND = _load("demand_targets.json")
ADQ = _load("adequacy_2026.json")
YEARS = list(range(2027, 2042))                      # peak years covered by the 15-year run
NERC_YEARS = DEMAND["meta"]["years"]                 # 2026-2035

# (low, central, high, note) - post-processing assumptions; they do not change the queue simulation
SUPPLY_ASSUMPTIONS = {
    "ret_hazard_old":   (0.01, 0.03, 0.06, "annual retirement probability of coal, gas and oil units with no announced "
                         "retirement once past the median age at retirement (coal 56, gas/oil 45 years) [A; ages D: EIA-860]"),
    "ret_announced":    (0.9, 1.0, 1.0, "share of announced retirements (EIA-860/860M) that happen on schedule "
                         "(ordinary slippage; DOE 202(c) orders are listed unit by unit, `doe202c_last`)"),
    "doe202c_last":     (2026, 2028, 2030, "last summer peak at which the five units held open by DOE 202(c) orders "
                         "and counted as retiring in 2026 (Campbell, Schahfer, Culley: MISO; Eddystone 3-4: PJM; Craig 1: "
                         "West; 3.33 GW summer) are still running; 2026 = orders lapse (Michigan v. DOE vacated the first "
                         "Campbell order, 11 Sep 2026), 2028 = renewed to the end of the term [A; units D: DOE, EIA-860M]"),
    "elcc_decline":     (0.0, 0.5, 1.0, "how far on-peak shares of wind, solar and batteries fall by 2041 outside PJM: "
                         "0 = NERC 2025 national values throughout, 1 = PJM's 2041/42 ELCC class ratings, linear in time; "
                         "MISO solar falls to 0.40 / 0.25 / 0.10 (its summer DLOL rating is 0.40) [A]"),
    "demand_growth_mult": (0.5, 1.0, 1.5, "multiplier on forecast demand growth from 2026 (NERC 2025 LTRA; PJM 2026 load "
                           "forecast; MISO 2026 survey) [A]"),
    "pjm_fpr":          (0.0, 0.5, 1.0, "PJM forecast pool requirement after 2036/37, where the 2026 RRS stops: 0 = held at "
                         "0.865, 0.5 = half the 2030-36 trend (0.846 in 2041), 1 = the full trend (0.828) [A; to 2036 D]"),
    "pjm_scale":        (0.97, 1.0, 1.03, "PJM existing fleet x class ratings vs PJM's own accredited total (146.9 vs "
                         "146.6 GW, 2028/29) [A]"),
    "miso_tail_growth": (0.011, 0.015, 0.030, "MISO peak growth per year after 2031 (MISO 2026 long-term load forecast "
                         "range) [A]"),
    "miso_dlol":        (0, 0, 1, "MISO direct-LOL accreditation from PY 2028/29: 1 = existing x 0.94-0.95, additions at "
                         "DLOL summer class ratings, with the DLOL reserve margin (3.6% falling to 1.2%); 0 = status quo "
                         "on both sides. Never mixed [A; ratios D: 2026 OMS-MISO survey]"),
}
SA = {k: v[1] for k, v in SUPPLY_ASSUMPTIONS.items()}

DISPATCHABLE = ["Coal", "Gas CC", "Gas CT", "Gas ST", "Oil", "Nuclear", "Hydro", "Pumped storage", "Geothermal", "Other"]
VARIABLE = ["Onshore wind", "Offshore wind", "Solar", "Storage"]
# on-peak share of capacity. 2026: NERC 2025 LTRA, existing + Tier 1, North America, on-peak / nameplate (Figure 16):
# solar 101/194, wind 37/200, battery and hybrid 32/54. Offshore wind: onshore value x PJM offshore/onshore ratio
# (60%/34%, DY2028/29). 2041: PJM preliminary ELCC class ratings for DY2041/42 (solar = mean of fixed and tracking,
# storage = 4-hour).
ONPEAK_2026 = {"Solar": 101 / 194, "Onshore wind": 37 / 200, "Offshore wind": 37 / 200 * 60 / 34, "Storage": 32 / 54}
ONPEAK_2041_PJM = {"Solar": 0.075, "Onshore wind": 0.18, "Offshore wind": 0.26, "Storage": 0.20}
RET_AGE = {"Coal": ENGINE["eia860"]["retirement_age"]["Coal"]["median_age"],
           **{g: ENGINE["eia860"]["retirement_age"]["Gas"]["median_age"] for g in ("Gas CC", "Gas CT", "Gas ST", "Oil")}}
# model technology -> fleet group (new gas is counted with combined cycles)
MODEL_GROUP = {"Solar": "Solar", "Onshore wind": "Onshore wind", "Offshore wind": "Offshore wind", "Storage": "Storage",
               "Gas": "Gas CC", "Geothermal": "Geothermal"}
GROUPS = DISPATCHABLE + VARIABLE
CLASS = {"Renewable": ["Solar", "Onshore wind", "Offshore wind", "Geothermal", "Hydro"],
         "Gas": ["Gas CC", "Gas CT", "Gas ST"], "Storage": ["Storage", "Pumped storage"],
         "Coal and oil": ["Coal", "Oil"], "Nuclear": ["Nuclear"], "Other": ["Other"]}


# Until 19 Dec 2026 PJM used NERC's installed reserve margin (18.6-35.1%) on net internal demand with NERC's national
# on-peak shares, which mixed bases (R6). PJM is now on its own accredited basis: ratings x MW against FPR x peak.
UCAP = ("PJM",)


# PJM ELCC class ratings by delivery year (2026 ELCC/RRS Figures 25-30, DY2028-42; 2026-27 take DY2028's) [D]
_PR = ADQ["PJM_elcc_class_ratings"]
_PJM_CLASS = {"Solar": [("Solar fixed", .5), ("Solar tracking", .5)], "Onshore wind": [("Onshore wind", 1)],
              "Offshore wind": [("Offshore wind", 1)], "Storage": [("Storage 4h", 1)], "Nuclear": [("Nuclear", 1)],
              "Coal": [("Coal", 1)], "Gas CC": [("Gas CC", 1)],
              "Gas CT": [("Gas CT", .445), ("Gas CT dual fuel", .555)],        # ICAP shares, RRS Table 6
              "Gas ST": [("Steam", 1)], "Oil": [("Gas CT dual fuel", 1)],        # [A] oil units are mostly CTs
              "Hydro": [("Hydro intermittent", 1)], "Pumped storage": [("Storage 10h", 1)],
              "Geothermal": [("Nuclear", 1)], "Other": [("Landfill intermittent", .5), ("Steam", .5)]}   # [A]
MISO_SOLAR_2041 = (0.40, 0.25, 0.10)     # at elcc_decline 0 / 0.5 / 1 [A; R6]
# MISO DLOL summer class ratings, PY 2026/27 indicative (share of ICAP) [D], and existing-fleet ratio DLOL/SQ by PY
DLOL_CLASS = {"Solar": .40, "Onshore wind": .07, "Offshore wind": .07, "Storage": .55, "Gas CC": .95, "Gas CT": .91,
              "Gas ST": .91, "Coal": .88, "Oil": .84, "Nuclear": .95, "Pumped storage": .96, "Hydro": .90,
              "Geothermal": .90, "Other": .85}
_DL = ADQ["MISO_DLOL"]


def pjm_rating(group, year):
    y = str(min(max(year, 2028), 2042))
    return sum(w * _PR[c][y] for c, w in _PJM_CLASS[group])


def onpeak(group, year, sa, region=None):
    if region == "PJM":
        return pjm_rating(group, year)
    if group not in ONPEAK_2026:
        return 1.0
    f = (year - 2026) / 15
    dec = sa["elcc_decline"]
    end = ONPEAK_2041_PJM[group]
    if region == "MISO" and group == "Solar":
        end = float(np.interp(dec, [0, .5, 1], MISO_SOLAR_2041)); dec = 1.0
    c41 = ONPEAK_2026[group] + dec * (end - ONPEAK_2026[group])
    return ONPEAK_2026[group] + min(max(f, 0), 1) * (c41 - ONPEAK_2026[group])


# DOE 202(c) retirement deferrals whose units the fleet counts as retiring in 2026 [D: DOE 2026 orders page, EIA-860M]
DOE202C = [u for u in ADQ["DOE_202c_orders"] if u.get("group") and u.get("summer_mw_eia860m")
           and str(u.get("eia860m_sep2026_planned_retirement", "")).endswith("2026")]


def existing_fleet(sa=SA):
    """MW by region, group, year (array [region, group, year]) after retirements."""
    out = np.zeros((len(REGIONS), len(GROUPS), len(YEARS)))
    for i, r in enumerate(REGIONS):
        cap = FLEET["capacity"].get(r, {})
        for j, g in enumerate(GROUPS):
            base = cap.get(g, 0.0)
            ann = FLEET["retirements"].get(r, {}).get(g, {})
            late = FLEET.get("retire_after_peak_share", {}).get(r, {}).get(g, {})
            vint = FLEET["unannounced_by_vintage"].get(r, {}).get(g, {})
            held = sum(u["summer_mw_eia860m"] for u in DOE202C if u["region"] == r and u["group"] == g)
            for k, y in enumerate(YEARS):
                # a unit retiring in year y after the summer peak (month >= 9) still counts at y's peak
                gone = sa["ret_announced"] * sum((v * (1 - late.get(yy, 0.0)) if int(yy) == y else v)
                                                 for yy, v in ann.items() if int(yy) <= y)
                if y <= sa["doe202c_last"]:
                    gone -= sa["ret_announced"] * held
                if g in RET_AGE:
                    for oy, mw in vint.items():
                        n = max(0, y - max(2026, int(oy) + RET_AGE[g]))
                        gone += mw * (1 - np.exp(-sa["ret_hazard_old"] * n))
                out[i, j, k] = max(base - gone, 0.0)
    return out


def _pjm_fpr(y, sa):
    v = ADQ["PJM"][str(min(y, 2041))]["fpr"]
    if y <= 2036:
        return v["central"]
    return float(np.interp(sa["pjm_fpr"], [0, .5, 1], [v["low"], v["central"], v["high"]]))


def _miso_peak(y, sa):
    m = ADQ["MISO"]
    if y <= 2031:
        return m[str(y)]["peak_implied"]
    return m["2031"]["peak_implied"] * (1 + sa["miso_tail_growth"]) ** (y - 2031)


def demand(sa=SA):
    """Demand basis (MW) and margin by region and year [region, year]; shortfall = (1 + rml) x nid - firm.
    PJM: nid = 50/50 summer peak (PJM 2026 load forecast), rml = FPR - 1 (UCAP basis, DR on the supply side).
    MISO: nid = peak - DR, rml = the survey's UCAP PRM with DR moved to the supply side. Elsewhere NERC 2025."""
    nid = np.zeros((len(REGIONS), len(YEARS))); rml = np.zeros_like(nid); tr = np.zeros_like(nid)
    for i, r in enumerate(REGIONS):
        d = DEMAND["regions"][r]
        path = np.array(d["net_internal_demand"], float)
        g_tail = d["growth_2030_35"]
        for k, y in enumerate(YEARS):
            j = min(y - NERC_YEARS[0], len(NERC_YEARS) - 1)
            if r == "PJM":
                v0, v = ADQ["PJM"]["2026"]["tid_2026LF"], ADQ["PJM"][str(y)]["tid_2026LF"]
                nid[i, k] = v0 * (v / v0) ** sa["demand_growth_mult"]
                rml[i, k] = _pjm_fpr(y, sa) - 1
                continue
            if r == "MISO":
                dr = d["demand_response"][j]
                v0 = ADQ["MISO"]["2026"]["peak_implied"]          # same basis as the survey path
                pk = v0 * (_miso_peak(y, sa) / v0) ** sa["demand_growth_mult"]
                prm = ADQ["MISO"][str(min(y, 2041))]["prm_ucap_status_quo"]
                if sa.get("miso_dlol", 0) >= 0.5 and y >= 2028:
                    dl = _DL["prm_summer_dlol"]; prm = dl[str(min(y, 2031))]
                nid[i, k] = pk - dr
                rml[i, k] = ((1 + prm) * pk - dr) / (pk - dr) - 1
                tr[i, k] = d["net_firm_transfers"][j]
                continue
            if y <= NERC_YEARS[-1]:
                v = path[y - NERC_YEARS[0]]
            else:
                v = path[-1] * (1 + g_tail) ** (y - NERC_YEARS[-1])
            nid[i, k] = path[0] * (v / path[0]) ** sa["demand_growth_mult"]
            rml[i, k] = d["reference_margin_level"][j]
            tr[i, k] = d["net_firm_transfers"][j]
    return nid, rml, tr


def additions(run):
    """Cumulative MW added by the model, [region, group, year], from summarize()['_online_region_year']."""
    out = np.zeros((len(REGIONS), len(GROUPS), len(YEARS)))
    for t, per_region in run["_online_region_year"].items():
        if t not in MODEL_GROUP:
            continue
        j = GROUPS.index(MODEL_GROUP[t])
        for i in range(len(REGIONS)):
            out[i, j, :] += np.cumsum(np.array(per_region[i][:len(YEARS)])) * 1000   # GW -> MW
    return out


def firm_factors(sa=SA):
    """Accredited MW per MW for the existing fleet and for additions, [region, group, year]."""
    fac = np.array([[[onpeak(g, y, sa, r) for y in YEARS] for g in GROUPS] for r in REGIONS])
    # existing fleet scaled to NERC's existing-certain basis (FIRM_SCALE). Additions take the same scale where it is
    # below 1 (MISO counts accredited capacity, and the derating applies to new units too), but are not scaled up
    # where it is above 1 (CAISO, SPP: area boundaries and imports, which do not apply to new units). PJM: class
    # ratings, scaled by `pjm_scale` for the existing fleet only.
    sc = FIRM_SCALE.copy(); sc[REGIONS.index("PJM")] = sa["pjm_scale"]
    f_old = fac * sc[:, None, None]
    f_new = fac * np.minimum(sc, 1.0)[:, None, None]
    f_new[REGIONS.index("PJM")] = fac[REGIONS.index("PJM")]
    if sa.get("miso_dlol", 0) >= 0.5:
        i = REGIONS.index("MISO")
        for k, y in enumerate(YEARS):
            if y >= 2028:
                rr = _DL["committed_capacity_ratio_dlol_to_sq"][str(min(y, 2031))]
                f_old[i, :, k] *= rr
                f_new[i, :, k] = [DLOL_CLASS[g] for g in GROUPS]
    return f_old, f_new


def dr_supply(sa=SA):
    """Demand response counted as supply [region, year]: PJM only (DR at its ELCC rating); elsewhere DR is netted
    from demand as NERC does."""
    out = np.zeros((len(REGIONS), len(YEARS)))
    i = REGIONS.index("PJM")
    for k, y in enumerate(YEARS):
        out[i, k] = ADQ["PJM"][str(y)]["dr_icap_central"] * _PR["Demand resource"][str(min(max(y, 2028), 2042))]
    return out


def supply(run, sa=SA, fleet=None, dem=None):
    """One model run -> dict of arrays by region and year (MW unless noted)."""
    fleet = existing_fleet(sa) if fleet is None else fleet
    nid, rml, tr = demand(sa) if dem is None else dem
    add = additions(run)
    inst = fleet + add
    f_old, f_new = firm_factors(sa)
    firm = (fleet * f_old).sum(axis=1) + (add * f_new).sum(axis=1) + tr + dr_supply(sa)
    cf = np.array([[FLEET["capacity_factor"].get(r, {}).get(_cfkey(g), FLEET["meta"]["national_cf"].get(_cfkey(g), 0.0))
                    for g in GROUPS] for r in REGIONS]).clip(min=0)
    twh = (inst * cf[:, :, None]).sum(axis=1) * 8.766 / 1e3
    rm = firm / nid - 1
    out = dict(installed=inst.sum(axis=1), firm=firm, nid=nid, rml=rml, reserve_margin=rm,
               shortfall=np.maximum((1 + rml) * nid - firm, 0.0), twh=twh, added=add.sum(axis=1))
    for c, members in CLASS.items():
        out[f"installed|{c}"] = inst[:, [GROUPS.index(g) for g in members], :].sum(axis=1)
    return out


def _fleet_firm_2026(sa=SA):
    return np.array([sum(FLEET["capacity"].get(r, {}).get(g, 0.0) * onpeak(g, 2026, sa, r) for g in GROUPS) for r in REGIONS])


# [D] per-region factor putting the existing fleet on NERC's 2026 "existing-certain" basis (NERC excludes uncommitted
# merchant capacity, MISO counts accredited capacity, and NERC areas differ slightly from LBNL regions)
FIRM_SCALE = np.array([(DEMAND["regions"][r]["existing_certain_and_transfers"][0] - DEMAND["regions"][r]["net_firm_transfers"][0])
                       for r in REGIONS]) / _fleet_firm_2026()


def _cfkey(g):
    return "Gas" if g.startswith("Gas") else g


# PJM's accredited UCAP of existing resources other than DR, DY2028/29: 154,234 - 0.91 x 8,396 MW (2026 RRS) [D]
PJM_AUCAP_2028 = 154234 - 0.91 * 8396


def check_2026(sa=SA):
    """Fleet firm capacity at end-2025 + NERC transfers vs NERC's 2026 existing-certain + transfers (MW). PJM: fleet at
    the DY2028/29 class ratings after announced retirements vs PJM's own accredited total for that year."""
    out = {}
    raw = _fleet_firm_2026(sa)
    for i, r in enumerate(REGIONS):
        if r == "PJM":
            k = YEARS.index(2028)
            m = (existing_fleet(sa)[i, :, k] * np.array([pjm_rating(g, 2028) for g in GROUPS])).sum()
            out[r] = dict(model_unscaled=float(m), nerc=PJM_AUCAP_2028, scale=sa["pjm_scale"],
                          basis="PJM accredited UCAP, DY2028/29")
            continue
        tr = DEMAND["regions"][r]["net_firm_transfers"][0]
        out[r] = dict(model_unscaled=raw[i] + tr, nerc=DEMAND["regions"][r]["existing_certain_and_transfers"][0],
                      scale=float(FIRM_SCALE[i]))
    return out
