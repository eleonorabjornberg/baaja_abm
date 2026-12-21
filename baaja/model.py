"""v5 engine: projects by technology through federal review (if they have a federal nexus) and interconnection,
sued only if they are still alive when their permit decision is made.

Common random numbers: every random draw is made for every project in every scenario, in the same order, and each
decision uses its own uniform, so scenarios with the same seed differ only through the policy.
"""
from statistics import NormalDist
import json
import os

import numpy as np

from .params import (GAS_CAP_GW, RESTORE_MONTH, CONT_DEADLINE, CONT_START_SHARE, FILE_1402, STATE_SEPA, IX_LAW, IX_LAW_SIGMA, CREDIT_COMPL, CREDIT_LOSS, CREDIT_REGIMES, REGIMES, REGIONS, REGION_SHARE, REGION_BY_YEAR, NON_ISO_IDX, RTO_IDX, SINCE_IA, IA_TO_COD, CHALLENGER_MIX, CHALLENGERS, COURT_GROUP, ADMIN_HOLD, ENGINE, GROUPS, HALT_YR, TERM, INJ, LATE_SHARE,
                     RENEWABLE_SIDE, TRUNC_LOSS, TYPES, VAC, WIN, WIN_REL)

KIND = np.array(["CE", "EA", "EIS"])
_N01 = NormalDist()
_erf = np.vectorize(lambda z: _N01.cdf(z))
_inv = np.vectorize(lambda u: _N01.inv_cdf(min(max(u, 1e-12), 1 - 1e-12)))
MONTHS_BEFORE_START = 10          # end-2025 queue snapshot -> Nov 2026 start


PU_SHARE = np.array([json.load(open(os.path.join(os.path.dirname(__file__), "..", "data", "pu_share.json")))["share"][r]
                     for r in REGIONS])   # public-utility share by region (EIA-861; see grid.py)


def ix_cut(IX, t0, cut, rule_month):
    """Interconnection rules (Sec.2106/2110) shorten only the study months that fall after `rule_month`, counted
    from each project's own request date t0. `cut` may be a scalar or one value per project."""
    IX = np.asarray(IX, float)
    if np.all(np.asarray(cut) == 0):
        return IX
    after = np.clip(np.minimum(IX, t0 + IX - rule_month), 0, None)
    return IX - after * cut


def credit_value(name, p, t0, seeded, ia_done, u):
    """Value multiplier per project for losing the wind/solar tax credit (OBBBA), 1 where the credit is kept:
    seeded projects with a signed agreement are safe-harbored with probability `safe`; others requested from
    `from_month` on lose it. Only in the post-OBBBA regimes and forward runs."""
    out = np.ones(len(t0))
    c = CREDIT_LOSS.get(name)
    if c is None or p.get("regime") not in CREDIT_REGIMES or p.get("arrivals") is not None:
        return out
    v = p.get("credit_value", {}).get(name, c["value"][1])
    lose = np.where(seeded, u >= np.where(ia_done, c["safe"], c.get("safe_noia", 0.0)), t0 >= c["from_month"])
    if c["from_month"] > 0:
        lose = ~seeded & (t0 >= c["from_month"])
    out = np.where(lose, v, 1.0)
    if c.get("feoc") is not None:                         # FEOC sourcing cost on new requests before the phase-down
        out = np.where(~seeded & (t0 < c["from_month"]), p.get("credit_feoc", c["feoc"]), out)
    if p.get("regime") == "post-OBBBA, restored 2029" and name != "Storage":   # sensitivity: wind/solar credits
        out = np.where(~seeded & (t0 >= RESTORE_MONTH), 1.0, out)
    return out


def seeded_queue(name, rng, n_scale):
    """Projects active in the LBNL queue at end-2025 [D]: request age drawn within the observed age bins."""
    a = ENGINE["lbnl"]["active_end2025"].get(name)
    if not a:
        return np.zeros(0), np.zeros(0, bool)
    counts = rng.poisson(np.array(a["age_counts"]) * n_scale)
    b = a["age_bins"]
    age = np.concatenate([rng.uniform(b[i], b[i + 1], c) for i, c in enumerate(counts)]) if counts.sum() else np.zeros(0)
    ia_done = rng.random(len(age)) < a["ia_executed_share"]
    return -(age + MONTHS_BEFORE_START), ia_done


def arrival_times(name, ty, p, rng):
    if p["arrivals"] is None:
        m = REGIMES[p["regime"]].get(name, 1.0)
        if np.isscalar(m):
            n = rng.poisson(ty["arr"] * m * p["T"] * p["n_scale"])
            return rng.uniform(0, p["T"], n)
        # piecewise request rate: [(from_month, multiplier), ...] from month 0 (tax-credit periods)
        edges = np.array([a for a, _ in m] + [p["T"]], float).clip(0, p["T"]); mult = np.array([b for _, b in m], float)
        mass = np.diff(edges) * mult; cum = np.concatenate([[0], np.cumsum(mass)])
        n = rng.poisson(ty["arr"] * cum[-1] * p["n_scale"])
        u = rng.uniform(0, cum[-1], n)                     # inverse CDF of the piecewise-constant rate
        k = np.minimum(np.searchsorted(cum, u, side="right") - 1, len(mult) - 1)
        return edges[k] + (u - cum[k]) / np.where(mult[k] > 0, mult[k], 1)
    per_year = p["arrivals"].get(name, {})                     # backcast: requests by calendar year
    out = []
    for k in range(int(np.ceil(p["T"] / 12))):
        n = rng.poisson(per_year.get(p["start_year"] + k, 0) * p["n_scale"])
        out.append(rng.uniform(12 * k, min(12 * (k + 1), p["T"]), n))
    return np.concatenate(out) if out else np.zeros(0)


def _pre(name, ty, p, rng, side, side_reg):
    """Every random draw for one technology, in the v5 order, and everything that does not depend on grid access:
    arrivals, federal review up to the permit decision, the sponsor's withdrawal clock, post-IA build time."""
    T = p["T"]
    t_new = arrival_times(name, ty, p, rng)
    if p["seed_queue"] and ty["ix"]:
        t_old, ia_done = seeded_queue(name, rng, p["n_scale"])
    else:
        t_old, ia_done = np.zeros(0), np.zeros(0, bool)
    t0 = np.concatenate([t_old, t_new]); n = len(t0)
    seeded = np.arange(n) < len(t_old); ia_done = np.concatenate([ia_done, np.zeros(len(t_new), bool)])
    age0 = np.where(seeded, -t0, 0.0)                       # months already in the queue at month 0
    # ---- draws (all unconditional) ----
    u_nex, u_kind, z_D, u_esa, u_trunc = (rng.random(n), rng.random(n), rng.normal(0, 1, n), rng.random(n), rng.random(n))
    z_in = rng.normal(0, 1, n)                              # federal-land intake draw [D: MLRS spread]
    u_2213 = side.random(n)                                 # Sec.2213 deadline met for this application?
    u_adm, u_admk, u_admt, u_admd = side.random(n), side.random(n), side.random(n), side.random(n)   # 2026-29 actions
    u_cred, u_credc = side.random(n), side.random(n)        # tax credit: safe-harbored? completes without it?
    u_cl = side.random(n)                                   # suit carries a non-NEPA claim (BAAJA filters)
    who = rng.choice(len(CHALLENGERS), n, p=CHALLENGER_MIX[name])
    u_sue, u_late, u_ex, z_L, u_inj, u_lose, u_vac, u_kill = (rng.random(n) for _ in range(8))
    u_ix, u_w, u_mkt = rng.random(n), rng.random(n), rng.random(n)
    mk = ENGINE["lbnl"]["by_market"].get(name)
    mkt = (u_mkt < mk["non-ISO"]["arrivals_share_2021_25"]).astype(int) if mk else np.zeros(n, int)   # 1 = non-ISO
    u_reg = side_reg.random(n)
    if p.get("region_by_year") and REGION_BY_YEAR.get(name):  # backcast: region from that year's LBNL requests [D]
        reg = draw_region_by_year(name, p["start_year"] + np.floor(t0 / 12).astype(int), u_reg)
        mkt = np.isin(reg, NON_ISO_IDX).astype(int)
    else:
        reg = draw_region(name, mkt, seeded, u_reg)        # index into REGIONS, within the drawn market
    # ---- federal review ----
    nexus = u_nex < min(1.0, ty["nex"] * p["nex_mult"])
    p_eis = (p["p_eis"] or {}).get(name, 0.0)
    ea_sh = ty.get("ea_share_nonEIS", p["ea_share_nonEIS"])
    p_ea = (1 - p_eis) * ea_sh * (1 - p["ce_shift"] - (p["recond_ce"] if name == "Transmission" else 0))
    kind = np.where(u_kind < p_eis, 2, np.where(u_kind < p_eis + max(p_ea, 0), 1, 0))
    if name == "Geothermal" and p["geo_ce"] > 0:            # Sec.2229: lease activities not a major federal action
        kind = np.where(u_kind < p["geo_ce"], 0, kind)
    if name == "Gas" and p.get("gas_404", 0) > 0 and p_ea > 0:   # Sec.1204: s.404(e)(3)-(4), a share of the gas
        kind = np.where((kind == 1) & ((u_kind - p_eis) / p_ea < p["gas_404"]), 0, kind)   # Corps reviews at NWP level
    if p.get("fe_1105", 0) > 0:                             # Sec.1105 new NEPA 106(a)(5): no NEPA document where a
        # state review statute served a similar function, if the lead agency so determines (sensitivity reading);
        # share of projects under such a statute by region [J], times `fe_1105`; uniform derived from u_kind
        tab = np.array([STATE_SEPA.get(r, 0.0) for r in REGIONS])
        st = np.where(reg >= 0, tab[np.maximum(reg, 0)], 0.0)   # no region (transmission, hydro): none
        kind = np.where((kind > 0) & (np.mod(u_kind * 7919.0, 1.0) < st * p["fe_1105"]), 0, kind)
    med = np.where(kind == 0, ty["ce_med"], np.where(kind == 1, ty["ea_med"], ty["eis_med"]))
    sig = np.where(kind == 0, 1.0, np.where(kind == 1, .6, .74))
    D = med * np.exp(sig * z_D)
    D = D + np.where((kind > 0) & (u_esa < p["esa_share"]), p["esa_months"], 0)
    intake = np.full(n, float(p["intake_oth"]))
    land = np.zeros(n, bool)
    if ty["pub"]:                                           # federal-land right-of-way (a subset of the nexus draws):
        land = u_nex < min(1.0, ty["nex"] * p["nex_mult"]) * ty["land_frac"]   # filing -> NEPA notice, lognormal
        row = p["intake_pub"] * np.exp(p["intake_pub_logsd"] * z_in)            # around the MLRS median
        if p.get("intake_pub_eis"):                         # EIS projects: filing -> NOI [R3: BLM Federal Register
            row = np.where(kind == 2, p["intake_pub_eis"] * np.exp(0.6 * z_in), row)   # sample, median ~26 months]
        if p["intake_pub_2213"] is not None and name != "Geothermal" and (name != "Storage" or p["storage_2213"]):
            # 2213(b) reaches FLPMA s.501 right-of-way applications, not Geothermal Steam Act leases [F]
            met = (t0 >= 0) & (u_2213 < p["comply_2213"])  # Sec.2213 deadlines cap new applications, where the
            # agency meets them (no enforcement). Reading "eis" (the text): the 30-day completeness plus 90-day NOI
            # deadline (2213(b)(1)(B)) binds only projects needing an EIS, and only the agency's part of intake
            # (applicant time is not capped); EA and CE projects get no 2213 cap (`intake_2213_other` None: the
            # 30-day notice may defer). Reading "all": every eligible project, all of intake.
            if p.get("read_2213", "all") == "eis":
                a_sh = p.get("intake_agency_share", 1.0)
                capm = np.where(kind == 2, p["intake_pub_2213"],
                                np.inf if p.get("intake_2213_other") is None else p["intake_2213_other"])
                capped = (1 - a_sh) * row + np.minimum(a_sh * row, capm)
            else:
                capped = np.minimum(row, p["intake_pub_2213"])
            row = np.where(met, capped, row)
        intake = np.where(land, row, intake)
    review_start = t0 + intake
    # FRA 2023 deadlines (current law, `deadline_bind_law` with `deadline_slack_law`) and Sec.1106's enforcement
    # (`deadline_bind`, `deadline_slack`); the bill applies where it binds more often than current law
    bill_dl = p["deadline_bind"] > p.get("deadline_bind_law", 0.0)
    bind = max(p["deadline_bind"], p.get("deadline_bind_law", 0.0))
    sl = p["deadline_slack"] if bill_dl else p.get("deadline_slack_law", 4.0)
    cap = np.where(kind == 1, 12 + sl, np.where(kind == 2, 24 + sl, np.inf))
    if p["ce_cap"]:
        cap = np.where(kind == 0, p["ce_cap"], cap)          # Sec.1403(b): 1 year for permits needing no EA/EIS
    # the clocks start at the completeness notice, so the agency's part of intake counts against them: BAAJA (1106,
    # 1109, 2213(b)(1)(A), 1403) for every application; current law (FRA 2023, 42 USC 4336a(g)(1), "sooner of")
    # already does so for right-of-way applications, i.e. the federal-land projects [F]
    cfc = np.ones(n, bool) if p.get("clock_from_complete") else land
    cap = np.where(cfc, np.maximum(cap - p.get("intake_agency_share", 0.5) * intake, 1.0), cap)
    applies = nexus & (review_start >= 0) & (u_trunc < bind)   # prospective only
    if p["ce_cap"]:
        # Sec.1403(b)'s 1-year clock binds with its own enforcement share (`ce_cap_bind`, default the Sec.1106
        # share), so the CE row can run without switching on the EA/EIS deadlines
        cb = p["deadline_bind"] if p.get("ce_cap_bind") is None else p["ce_cap_bind"]
        applies = np.where(kind == 0, nexus & (review_start >= 0) & (u_trunc < cb), applies)
    trunc = applies & (D > cap) & (kind > 0)
    cut_months = np.where(applies & (D > cap), D - cap, 0.0)
    D = np.where(applies, np.minimum(D, cap), D)
    nonnepa = (p["nonnepa_hydro_1202"] if p["nonnepa_hydro_1202"] is not None else p["nonnepa_hydro"]) if ty["nonnepa"] else 0.0
    tDec = t0 + intake + D + nonnepa                         # permit decision, absent litigation
    # ---- current administration, Nov 2026 to its end (`admin_until`, Jan 2029): federal decisions on wind, solar and
    # storage that fall in that window are held back (Secretary sign-off, consultation and eagle-permit pauses): each
    # is delayed by `admin_delay` months, and a share ADMIN_HOLD x `admin_hold_mult` waits until the window ends
    # [R1]. Under BAAJA, Sec.1402 claims (below, `win_1402`, `lit_1402`) release EA/EIS decisions and Sec.1403(b)'s 1-year
    # clock by `admin_1403` for permits needing neither. Forward runs only.
    au = p.get("admin_until", 0) if (p.get("start_year", 2026) >= 2026 and p.get("arrivals") is None) else 0
    if au > 0 and name in p.get("admin_types", ()):
        inwin = nexus & (tDec >= 0) & (tDec < au)
        sc = np.where(kind == 0, p.get("admin_1403", 1.0), 1.0)
        hold = inwin & (u_admd < min(ADMIN_HOLD.get(name, 0.0) * p.get("admin_hold_mult", 1.0), 1.0) * sc)
        t_adm = np.where(hold, np.maximum(tDec, au), np.where(inwin, tDec + p.get("admin_delay", 0.0) * sc, tDec))
        # Sec.1402 (EA/EIS decisions): a claim can be filed once the decision is more than 60 days past its FRA
        # deadline (EA 12, EIS 24 months from the NEPA start) and no earlier than 280 days after enactment (3 Dec
        # 2026, month ~1.1); a winning claim (`win_1402`) brings relief `lit_1402` months after filing
        if p.get("win_1402", 0.0) > 0:
            u_1402 = np.mod(u_admd * 7919.0, 1.0)              # derived uniform: keeps the random streams aligned
            # the FRA clocks, as the model's own deadline cap: from the completeness notice where `cfc` (BAAJA, and
            # federal-land projects under current law), i.e. the agency's part of intake counts
            dl = review_start - np.where(cfc, p.get("intake_agency_share", 0.5) * intake, 0.0) + np.where(kind == 2, 24.0, 12.0)
            t_rel = np.maximum(FILE_1402, dl + 2.0) + p.get("lit_1402", 4.0)
            won = inwin & (kind > 0) & (u_1402 < p["win_1402"])
            t_adm = np.where(won, np.minimum(t_adm, np.maximum(tDec, t_rel)), t_adm)
        tDec = t_adm
    # ---- sponsor withdrawal clock (drawn now; seeded projects are alive at month 0, memoryless) ----
    hz = p["hazard"] or {}
    h = np.where(mkt == 1, hz.get(f"{name}|non-ISO", hz.get(name, 0.02)), hz.get(f"{name}|ISO", hz.get(name, 0.02)))
    for k, rn in enumerate(REGIONS):                        # regional hazards, where calibrated, take precedence
        if f"{name}|{rn}" in hz:
            h = np.where(reg == k, hz[f"{name}|{rn}"], h)
    W = (np.ceil(np.log1p(-u_w) / np.log1p(-h)) + age0) if ty["ix"] else np.full(n, 1e9)
    # ---- interconnection study time, exogenous (used unless the grid agents replace it) ----
    if ty["ix"]:
        mu, s = np.log(ty["ix_med"]), ty["ix_sigma"]
        lo = _erf((np.log(np.maximum(age0, 1e-9)) - mu) / s)   # seeded, IA not yet signed: study longer than age
        u = np.where(seeded & ~ia_done, lo + u_ix * (1 - lo), u_ix)
        IX = np.exp(mu + s * _inv(u))
        lv = p.get("ix_law_level")
        if lv is not None and p.get("arrivals") is None:   # current law from Nov 2026, by region (IX_LAW) [R4]
            mult = np.array([np.interp(lv, (0, 0.5, 1), IX_LAW[r]) for r in REGIONS])
            sg = np.array([np.interp(lv, (0, 0.5, 1), IX_LAW_SIGMA) if k in RTO_IDX else s for k in range(len(REGIONS))])
            k = np.maximum(reg, 0)
            IX = np.where(t0 >= 0, np.exp(mu + np.log(mult[k]) + sg[k] * _inv(u_ix)), IX)
        IX = np.where(ia_done, age0, IX)
    else:
        IX = np.zeros(n)
    build = (p["build"] or {}).get(name, IA_TO_COD.get(name, 24.0) if ty["ix"] else (36.0 if name == "Transmission" else 0.0))
    build = np.full(n, float(build))
    q_ia = SINCE_IA.get(name)
    if q_ia is not None and ia_done.any():
        # seeded projects with a signed IA are already part-way through construction [D: LBNL IA dates]; those
        # past the usual post-IA time finish uniformly within a window `win` (calibrated per technology so that
        # first-year additions match EIA-860's 2024-25 average, calibrate.calibrate_overdue) unless they withdraw
        u1, u2 = side_reg.random(n), side_reg.random(n)
        since = np.interp(u1, np.linspace(0, 1, len(q_ia)), q_ia) + MONTHS_BEFORE_START
        win = (p.get("overdue") or {}).get(name, p["overdue_months"])
        rest = np.maximum(IA_TO_COD.get(name, build[0]) - since, u2 * win)   # measured IA -> COD, 2022-25 [D]
        build = np.where(ia_done, rest, build)
    halt_u = [(rng.random(n), rng.random(n)) for _ in p["turnovers"]]   # executive-halt draws, one pair per turnover
    return dict(name=name, ty=ty, T=T, n=n, t0=t0, seeded=seeded, ia_done=ia_done, age0=age0, who=who, u_sue=u_sue,
                u_late=u_late, u_ex=u_ex, z_L=z_L, u_inj=u_inj, u_lose=u_lose, u_vac=u_vac, u_kill=u_kill, mkt=mkt,
                region=reg, nexus=nexus, kind=kind, trunc=trunc, cut_months=cut_months, review_start=review_start,
                tDec=tDec, W=W, Ew=-np.log1p(-u_w), hz=np.broadcast_to(h, (n,)).astype(float), IX=IX, build=build,
                halt_u=halt_u, cvm=credit_value(name, p, t0, seeded, ia_done, u_cred), u_credc=u_credc, u_cl=u_cl, u_adm=u_adm, u_admk=u_admk, u_admt=u_admt, grid=None)


def gas_turbine_cap(u):
    """GW per model year (Nov-Oct, from month 0) that turbine supply allows, for u in [0, 1] (low, central, high)."""
    lo, c, hi = (np.array(GAS_CAP_GW[k], float) for k in ("low", "central", "high"))
    return lo + (c - lo) * min(u, 0.5) * 2 + (hi - c) * max(u - 0.5, 0.0) * 2


def gas_turbine_queue(tCOD, done, mw, u, scale=1.0):
    """Forward runs: gas plants reach operation in the order they are ready, at most the turbine-supply cap a model
    year; a plant ready in a full year waits for the first year with room, at the same month of the year. The wait
    does not feed back into withdrawal or the grid (a turbine slot is held once ordered) [research note gas_turbines].
    Applies to current law and the bill alike, so the pair stays fair."""
    cap = gas_turbine_cap(u) * scale    # the sample holds n_scale times the full-size population
    out = tCOD.copy()
    idx = np.where(done & (tCOD >= 0))[0]
    if not len(idx):
        return out
    idx = idx[np.argsort(tCOD[idx], kind="stable")]
    used = {}
    for i in idx:
        y = int(tCOD[i] // 12)
        while used.get(y, 0.0) + mw / 1000 > cap[min(y, len(cap) - 1)] + 1e-9:
            y += 1
        used[y] = used.get(y, 0.0) + mw / 1000
        if y > tCOD[i] // 12:
            out[i] = 12 * y + (tCOD[i] % 12)
    return out


def _post(s, p, hostile_to):
    """Litigation, interconnection, construction and executive halts for one technology -> one row of results.
    s["grid"] (agents mode) carries each project's signed-agreement month and grid withdrawal month."""
    name, ty, T, n = s["name"], s["ty"], s["T"], s["n"]
    t0, seeded, ia_done, age0, nexus, kind, trunc = s["t0"], s["seeded"], s["ia_done"], s["age0"], s["nexus"], s["kind"], s["trunc"]
    tDec, W, who = s["tDec"], s["W"], s["who"]
    g = s["grid"]
    gwd = g["gwd"] if g is not None else np.full(n, np.inf)        # month the sponsor withdraws at a grid decision
    decided = nexus & (W >= tDec - t0) & (tDec >= 0) & (tDec <= T) & (gwd >= tDec)
    # ---- litigation on decided projects ----
    l_ea = ty["lit_ea_data"] * p["lit_data_mult"] if "lit_ea_data" in ty else p["lit_ea"]
    l_ce = ty["lit_ce_data"] * p["lit_data_mult"] if "lit_ce_data" in ty else p["lit_ce"]
    lit_p = np.where(kind == 2, ty["lit_eis"], np.where(kind == 1, l_ea, l_ce))
    # Remedies split by ground [research note R2, 19 Dec 2026]. A share r_v of past energy vacaturs (r_i of injunctions)
    # rests on statutes BAAJA leaves intact (ESA, FLPMA, OCSLA, CWA s.401, eagle and migratory-bird law); the rest on
    # NEPA, NHPA s.106 or CWA s.404, whose vacatur and injunctions BAAJA removes (1110(c)(5), 2301, 1205). Seven County
    # (2025) scales only the NEPA part: challengers' NEPA wins (nepa_win_mult), vacatur given a NEPA loss
    # (nepa_vac_mult) and injunctions (nepa_inj_mult). 1110(d) codifies Seven County, so the scaling holds under BAAJA.
    r_v, r_i = p.get("vac_nonNEPA", 0.0), p.get("inj_nonNEPA", 0.0)
    wm, vm, im = p.get("nepa_win_mult", 1.0), p.get("nepa_vac_mult", 1.0), p.get("nepa_inj_mult", 1.0)
    wmix = r_v + (1 - r_v) * wm                             # challenger wins on any ground, relative to 2001-22
    if p["court"] == "baaja":
        timely = s["u_late"] >= np.array(LATE_SHARE)[who] * (1 - p["late_adapt"])   # 2201(b): every federal claim
        timely = timely | (s["kind"] == 0)                  # 2201(a)(3): only projects with an EA or EIS [F]
        # 1110's exhaustion and direct-injury rules bind NEPA claims only: suits with another claim still go ahead
        passes = timely & ((s["u_ex"] < p["exhaust_injury"]) | (s["u_cl"] < p.get("claim_nonNEPA", 0.0)))
        sued = decided & (s["u_sue"] < lit_p * p["suit_payoff"] * p.get("nepa_suit_mult", 1.0)) & passes
        inj = INJ * r_i
        vac_given = VAC * r_v / max(wmix, 1e-9)
        pause_cap, remand = p.get("inj_months_baaja", np.inf), p.get("remand_months_baaja", p["remand_months"])
    else:
        sued = decided & (s["u_sue"] < lit_p * p.get("nepa_suit_mult", 1.0))
        inj = INJ * (r_i + (1 - r_i) * im)
        vac_given = VAC * (r_v + (1 - r_v) * wm * vm) / max(wmix, 1e-9)
        pause_cap, remand = np.inf, p["remand_months"]
    L = p["lit_months"] * np.exp(.5 * s["z_L"])
    paused = sued & (s["u_inj"] < inj)
    p_win = WIN[name] * np.array(WIN_REL)[who] * np.where(trunc, TRUNC_LOSS, 1.0) * wmix
    lost = sued & (s["u_lose"] < np.minimum(p_win, 1))
    vacated = lost & (s["u_vac"] < vac_given)
    delay = np.where(paused, np.minimum(L, pause_cap), 0.0) + np.where(vacated, remand, 0.0)
    killed = vacated & (s["u_kill"] < p["p_kill_vac"])
    tPermit = np.where(nexus, tDec + delay, t0)
    # ---- interconnection (parallel gate) ----
    if ty["ix"] and g is not None:
        IX = np.where(ia_done, age0, g["tIA"] - t0)
    elif ty["ix"]:
        # Sec.2110 (all public-utility transmission providers) + Sec.2106 (Transmission Organizations only:
        # RTO/ISO markets in the enacted text), as study-time dials
        # FERC RTOs, not ERCOT; a region whose current process is already consolidated planning (SPP's CPP) is
        # found compliant under s.228(d) and gets no Sec.2106 cut
        cpp = [REGIONS.index(r) for r in p.get("cpp_law", ()) if p.get("cpp_law_2106", "compliant") == "compliant"]
        rto = np.isin(s["region"], RTO_IDX) & ~np.isin(s["region"], cpp)
        # Sec.2110 revises FERC's pro forma procedures: not ERCOT (no FERC-jurisdictional interconnection)
        # outside RTOs, Sec.2110 reaches only the public-utility share of providers (as Sec.2109)
        pu = np.where(np.isin(s["region"], RTO_IDX), 1.0, PU_SHARE[s["region"]])
        cut = np.where(s["region"] == REGIONS.index("ERCOT"), 0.0, p["ix_cut"] * pu) + np.where(rto, p["ix_cut_rto"], 0.0)
        IX = ix_cut(s["IX"], t0, cut, p["ix_rule_month"])
    else:
        IX = s["IX"]
    tStart = np.maximum(tPermit, t0 + IX)
    tCOD = tStart + s["build"]
    # ---- DoD/FAA radar review for onshore wind (all projects, not only the federal nexus), Nov 2026 - Jan 2029 ----
    au = p.get("admin_until", 0) if (p.get("start_year", 2026) >= 2026 and p.get("arrivals") is None) else 0
    if au > 0 and name == "Onshore wind" and p.get("admin_faa_delay", 0) > 0:
        # not projects already building at month 0 (seeded with a signed agreement): their FAA determination is done
        inw = (tStart >= 0) & (tStart < au) & ~(s["seeded"] & s["ia_done"])
        # Sec.1403(a)(2) covers "determinations" that are "necessary" for construction; `faa_1403` False = the reading
        # that FAA no-hazard determinations are advisory, so 1403 does not reach the radar delay
        fd = p["admin_faa_delay"] * (p.get("admin_1403", 1.0) if p.get("faa_1403", True) else 1.0)
        tStart = np.where(inw, tStart + fd, tStart)            # wait (tStart - t0) already includes it
    tCOD = tStart + s["build"]
    # ---- executive halts (permitted with a federal nexus, not yet online) ----
    # A yearly hazard HALT_YR while an administration hostile to the technology holds office: the sitting one (to
    # `admin_until`, forward runs) and each later hostile term (TERM months from its turnover) [R1: 2025-26 actions
    # were spread over the term and hit projects repeatedly]. Length and cancellation depend on the stage: a halt
    # during construction (stop-work order) or a revocation / agency remand before construction.
    halted = np.zeros(n, bool)
    hy = HALT_YR[name] * (p["halt_mult_off"] if name == "Offshore wind" else p["halt_mult_other"])
    # Sec.1401 scales the rate by stage: `halt_mult` before construction (revocations, remands), `halt_mult_build`
    # during it (stop-work orders on fully permitted projects; None = same as `halt_mult`)
    m_pre = p["halt_mult"]
    m_bld = m_pre if p.get("halt_mult_build") is None else p["halt_mult_build"]
    wins = []                                                # (start, end, uniform for the time, uniform for the kill)
    if au > 0 and name in RENEWABLE_SIDE:
        wins.append((0.0, float(au), s["u_adm"], s["u_admk"]))
    for k, tt in enumerate(p["turnovers"]):
        if (hostile_to[k] == "renew") == (name in RENEWABLE_SIDE):
            wins.append((float(tt), float(tt + TERM), s["halt_u"][k][0], s["halt_u"][k][1]))
    if hy > 0 and (m_pre > 0 or m_bld > 0):
        lam = -np.log1p(-min(hy, 0.999)) / 12                 # monthly rate at current law
        for w0, w1, u_t, u_k in wins:
            a0 = np.maximum(tPermit, w0); a1 = np.minimum(np.minimum(tCOD, w1), t0 + W)
            H = -np.log1p(-u_t) / lam                         # exposure needed, in current-law months
            sw = np.clip(tStart, a0, np.maximum(a1, a0))       # pre-construction part [a0, sw), building [sw, a1)
            Hp = m_pre * (sw - a0)
            th = np.where(H < Hp, a0 + H / max(m_pre, 1e-12),
                          sw + (H - Hp) / max(m_bld, 1e-12))   # month of the halt, if it comes before a1
            hh = nexus & ~killed & (th < a1) & (a1 > a0) & (gwd > th)
            build_stage = th >= tStart
            ln = np.where(build_stage, p["halt_len_build"], p["halt_len_pre"])
            pk = np.where(build_stage, p["p_kill_build"], p["p_kill_pre"])
            halted |= hh
            killed |= hh & (u_k < pk)
            tCOD = np.where(hh, tCOD + ln, tCOD); delay = delay + np.where(hh, ln, 0.0)
    wait = (tStart - t0) + p["delay_weight"] * delay
    withdrawn = (W < wait) | np.isfinite(gwd)
    if g is None and (s["cvm"] < 1).any():                  # dial: lost tax credit lowers completion (agents: value)
        cm = np.where(s["mkt"] == 1, np.interp(s["cvm"], CREDIT_COMPL["x"], CREDIT_COMPL["non-ISO"]),
                      np.interp(s["cvm"], CREDIT_COMPL["x"], CREDIT_COMPL["ISO"]))
        # OBBBA keeps the credit for projects placed in service by end-2027 (month 13), whenever construction began
        withdrawn |= (s["u_credc"] >= cm) & (tCOD >= 14)
    c = CREDIT_LOSS.get(name)
    if (c is not None and c["from_month"] == 0 and p.get("regime") in CREDIT_REGIMES and p.get("arrivals") is None
            and p.get("p_cont", 0.0) > 0):
        # continuity safe harbor (Notices 2013-29 to 2022-61, in force again after the vacatur of Notice 2025-42):
        # a safe-harbored project placed in service after the end of the fourth calendar year after construction
        # began keeps the credit only if it passes the case-by-case continuous-construction test; it loses it with
        # probability `p_cont`, and then completes as an uncredited request would
        sh = s["seeded"] & (s["cvm"] >= 1)
        u_y = np.mod(s["u_credc"] * 7919.0, 1.0)
        dl = np.array(CONT_DEADLINE)[np.searchsorted(np.cumsum(CONT_START_SHARE), u_y, side="right").clip(0, 2)]
        miss = sh & (tCOD > dl) & (np.mod(s["u_credc"] * 104729.0, 1.0) < p["p_cont"])
        v = p.get("credit_value", {}).get(name, c["value"][1])
        cmv = np.where(s["mkt"] == 1, np.interp(v, CREDIT_COMPL["x"], CREDIT_COMPL["non-ISO"]),
                       np.interp(v, CREDIT_COMPL["x"], CREDIT_COMPL["ISO"]))
        withdrawn |= miss & (s["u_credc"] >= cmv)   # agents mode too, after the fact: the project's grid room is not freed
    done = ~withdrawn & ~killed
    if name == "Gas" and p.get("gas_cap") is not None and p.get("arrivals") is None:
        tCOD = gas_turbine_queue(tCOD, done, ty["mw"], p["gas_cap"], p.get("n_scale", 1.0))
    row = dict(type=name, t0=t0, seeded=seeded, nexus=nexus, kind=kind, decided=decided, tDec=tDec,
               sued=sued, who=np.where(sued, who, -1), lost=lost, vacated=vacated, paused=paused,
               trunc=trunc, cut_months=s["cut_months"], halted=halted, killed=killed, done=done,
               tPermit=tPermit, tCOD=tCOD, wait=tCOD - t0, mw=ty["mw"], T=T, mkt=s["mkt"],
               review_start=s["review_start"], region=s["region"], W=W)
    if p.get("story_trace"):
        row.update(build_start=tStart, grid_ready=t0 + IX)
    if g is not None:
        row.update(entered=g["entered"], cost=g["cost"], planned=g["planned"], cpp=g["cpp"], tIA=np.where(ia_done, 0.0, g["tIA"]),
                   gwd=gwd, cand=s["cand"], stage=g["stage"], tres=g["tres"])
        if p.get("story_trace"):
            row.update({key: g[key] for key in ("first_cost", "revised_cost", "value_at_result", "agreement_offer")})
    return row


def simulate(p, seed, hostile_to):
    rng = np.random.default_rng(seed)
    # side stream for draws added after v5: keeps the main stream (and so every earlier draw) unchanged
    side = np.random.default_rng([seed, 7919])
    side_reg = np.random.default_rng([seed, 104729])        # region draws (Phase 1), own stream
    if p.get("grid", "exogenous") == "agents":                  # background withdrawal and first-year timing
        gc = p.get("grid_cal") or {}                            # refitted with the grid agents on
        p = dict(p, hazard=gc.get("hazard") or p["hazard"], overdue=gc.get("overdue") or p.get("overdue"),
                 p_eis={**(p["p_eis"] or {}), **(gc.get("p_eis") or {})},
                 # signed IA -> operation is measured (LBNL 2022-25) rather than fitted: with the agents, the time
                 # to an agreement comes out of the queue, so the exogenous model's fitted build time does not apply
                 build={**(p["build"] or {}), **{t: IA_TO_COD[t] for t in IA_TO_COD}})
    states = [_pre(name, ty, p, rng, side, side_reg) for name, ty in TYPES.items()]
    if p.get("grid", "exogenous") == "agents":
        from .grid import run_agents
        states = run_agents(states, p, seed, hostile_to)
    return [_post(s, p, hostile_to) for s in states]


def harm_index(r, p):
    """GW-review-months cut on projects that reach operation [A weights]: not a damage estimate."""
    online = r["done"] & (r["tCOD"] <= r["T"])
    w = np.array([p["harm_w"][k] for k in KIND])[r["kind"]]
    mw = r["mw"] if r["mw"] > 0 else p["harm_mw_transmission"]
    return float((w * r["cut_months"] * online).sum() * mw / 1000)


def summarize(rows, p):
    out = {}
    for r in rows:
        T = r["T"]; new = ~r["seeded"]
        coh = new & (r["t0"] < 60)                              # projects requested in the first 5 years
        online = r["done"] & (r["tCOD"] <= T)
        dec = r["decided"]
        yrs = T / 12 * p["n_scale"]                         # per-year counts are per full-size population
        s = dict(n=float(new.sum()), n_seeded=float(r["seeded"].sum()),
                 completion_rate=float(r["done"][coh].mean()) if coh.any() else np.nan,
                 completion_rate_nexus=float(r["done"][coh & r["nexus"]].mean()) if (coh & r["nexus"]).any() else np.nan,
                 GW_online=float(online.sum() * r["mw"] / 1000), projects_online=float(online.sum()),
                 median_months_to_COD=float(np.median(r["wait"][r["done"] & coh])) if (r["done"] & coh).any() else np.nan,
                 decisions_per_year=float(dec.sum() / yrs),
                 EIS_per_year=float((dec & (r["kind"] == 2)).sum() / yrs),
                 EA_per_year=float((dec & (r["kind"] == 1)).sum() / yrs),
                 suits=float(r["sued"].sum()), suits_per_year=float(r["sued"].sum() / yrs),
                 vacated=float(r["vacated"].sum()), halted=float(r["halted"].sum()),
                 halted_GW=float((r["halted"]).sum() * r["mw"] / 1000),
                 killed_by_courts_or_halts=float(r["killed"].sum()),
                 permitted_share=float((dec & ~r["killed"]).sum() / dec.sum()) if dec.any() else np.nan,
                 median_months_to_permit=float(np.median((r["tPermit"] - r["t0"])[dec & coh])) if (dec & coh).any() else np.nan,
                 truncated_share=float(r["trunc"][dec].mean()) if dec.any() else 0.0,
                 harm=harm_index(r, p))
        for m, lab in ((0, "ISO"), (1, "non-ISO")):
            sel = r["mkt"] == m
            s[f"GW_online|{lab}"] = float((online & sel).sum() * r["mw"] / 1000)
            s[f"completion_rate|{lab}"] = float(r["done"][coh & sel].mean()) if (coh & sel).any() else np.nan
        for k, rn in enumerate(REGIONS):
            sel = r["region"] == k
            s[f"completion_rate|{rn}"] = float(r["done"][coh & sel].mean()) if (coh & sel).any() else np.nan
        for j, c in enumerate(CHALLENGERS):
            s[f"suits: {c}"] = float((r["who"] == j).sum())
            s[f"wins: {c}"] = float(((r["who"] == j) & r["lost"]).sum())
        out[r["type"]] = s
    out["_groups"] = summarize_groups(rows)
    out["_online_by_year"] = online_by_year(rows)
    out["_online_region_year"] = online_by_region_year(rows)
    return out


def draw_region(name, mkt, seeded, u):
    """Region of each project [D: LBNL 2021-25 request shares; active-queue shares for seeded projects], drawn
    within its ISO / non-ISO market. -1 for types without queue data (transmission, hydro relicensing)."""
    sh = REGION_SHARE.get(name)
    if sh is None:
        return np.full(len(u), -1)
    out = np.empty(len(u), int)
    for m in (0, 1):
        for kind, sel in (("new", ~seeded), ("active", seeded)):
            idx = (mkt == m) & sel
            if idx.any():
                regs, cum = sh[kind][m]
                out[idx] = np.array(regs)[np.minimum(np.searchsorted(cum, u[idx], side="right"), len(regs) - 1)]
    return out


def draw_region_by_year(name, years, u):
    """Region of each request from LBNL's requests by region in its request year (nearest year with data)."""
    tab = REGION_BY_YEAR[name]
    ys = np.array(sorted(tab))
    out = np.empty(len(u), int)
    near = ys[np.abs(ys[None, :] - np.asarray(years)[:, None]).argmin(axis=1)] if len(u) else ys[:0]
    for y in np.unique(near):
        idx = near == y
        regs, cum = tab[int(y)]
        out[idx] = np.array(regs)[np.minimum(np.searchsorted(cum, u[idx], side="right"), len(regs) - 1)]
    return out


def online_by_region_year(rows):
    """GW reaching operation in each model year, by technology and region: {type: [[GW per year] per region]}."""
    out = {}
    for r in rows:
        if r["mw"] <= 0 or (r["region"] < 0).all():
            continue
        yrs = int(np.ceil(r["T"] / 12))
        on = r["done"] & (r["tCOD"] <= r["T"]) & (r["tCOD"] >= 0)
        out[r["type"]] = [(np.histogram(r["tCOD"][on & (r["region"] == k)], bins=yrs, range=(0, 12 * yrs))[0]
                           * r["mw"] / 1000).tolist() for k in range(len(REGIONS))]
    return out


def online_by_year(rows):
    """GW reaching operation in each model year, by technology."""
    out = {}
    for r in rows:
        yrs = int(np.ceil(r["T"] / 12))
        on = r["done"] & (r["tCOD"] <= r["T"]) & (r["tCOD"] >= 0)
        out[r["type"]] = (np.histogram(r["tCOD"][on], bins=yrs, range=(0, 12 * yrs))[0] * r["mw"] / 1000).tolist()
    return out


def summarize_groups(rows):
    by = {r["type"]: r for r in rows}
    out = {}
    for g, members in GROUPS.items():
        cat = lambda k: np.concatenate([by[t][k] for t in members])
        t0, seeded, dec, sued, killed, done = cat("t0"), cat("seeded"), cat("decided"), cat("sued"), cat("killed"), cat("done")
        wait, tPermit, who, lost = cat("wait"), cat("tPermit"), cat("who"), cat("lost")
        coh = ~seeded & (t0 < 60)
        med = lambda x: float(np.median(x)) if len(x) else np.nan
        o = dict(median_months_to_COD=med(wait[coh & done]), median_months_to_permit=med((tPermit - t0)[dec & coh]),
                 permitted_share=float((dec & ~killed).sum() / dec.sum()) if dec.any() else np.nan,
                 sued_share_of_decided=float(sued[dec].mean()) if dec.any() else np.nan,
                 decisions=float(dec.sum()), suits=float(sued.sum()))
        for j, c in enumerate(CHALLENGERS):
            o[f"suits: {c}"] = float((who == j).sum())
            o[f"challenger wins: {c}"] = float(((who == j) & lost).sum())
        out[g] = o
    return out
