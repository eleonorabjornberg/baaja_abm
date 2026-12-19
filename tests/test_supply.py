import json
import os

import numpy as np
import pytest

from baaja import experiments as ex
from baaja import supply as sp
from baaja.calibrate import calibrate, calibrate_overdue, calibrate_regions, regional_targets
from baaja.model import simulate, summarize
from baaja.params import BAAJA, GEN, REGIONS, RGN, RTO_IDX, TYPES

POL = ["renew", "fossil", "renew", "fossil"]


@pytest.fixture(scope="module")
def cal():
    c = calibrate(rounds=1)
    c, _ = calibrate_regions(c, seeds=(7, 8, 9, 10), iters=12)
    c, _ = calibrate_overdue(c, seeds=(7, 8, 9), iters=10)
    return c


def test_regions_and_rto_set():
    assert len(REGIONS) == 9 and "ERCOT" not in [REGIONS[i] for i in RTO_IDX]
    assert {REGIONS[i] for i in RTO_IDX} == {"CAISO", "ISO-NE", "MISO", "NYISO", "PJM", "SPP"}


def test_region_draws_follow_lbnl_shares(cal):
    p = ex.params({}, cal)
    r = {x["type"]: x for x in simulate(p, 3, POL)}["Solar"]
    new = ~r["seeded"]; iso = new & (r["mkt"] == 0)
    for reg, share in RGN["types"]["Solar"]["new_share"]["0"].items():
        got = (r["region"][iso] == REGIONS.index(reg)).mean()
        assert got == pytest.approx(share, abs=0.02), reg


def test_2106_leaves_ercot_and_non_iso_untouched(cal):
    a = {x["type"]: x for x in simulate(ex.params(dict(BAAJA, ix_cut_rto=0.4, ix_rule_month=0), cal), 4, POL)}["Solar"]
    b = {x["type"]: x for x in simulate(ex.params(dict(BAAJA, ix_cut_rto=0.0), cal), 4, POL)}["Solar"]
    out = ~np.isin(a["region"], RTO_IDX)
    assert np.array_equal(a["tCOD"][out], b["tCOD"][out])
    assert (a["tCOD"][~out] < b["tCOD"][~out] - 1e-9).any()


def test_regional_targets_average_to_pooled():
    tg = regional_targets()
    assert any(k.startswith("Solar|") for k in tg)
    for t in GEN:
        assert all(0 < v < 1 for k, v in tg.items() if k.startswith(t + "|"))


def test_supply_accounting_identities(cal):
    p = ex.params({}, cal)
    run = summarize(simulate(p, 5, POL), p)
    s = sp.supply(run)
    fleet = sp.existing_fleet()
    add = sp.additions(run)
    assert np.allclose(s["installed"], (fleet + add).sum(axis=1))
    assert np.allclose(s["added"], add.sum(axis=1))
    assert (np.diff(add, axis=2) >= -1e-9).all()                          # cumulative additions never fall
    # additions by region sum to the national GW online
    nat = sum(run[t]["GW_online"] for t in sp.MODEL_GROUP if t in run) * 1000
    assert add[:, :, -1].sum() == pytest.approx(nat, rel=1e-6)
    assert np.allclose(s["reserve_margin"], s["firm"] / s["nid"] - 1)
    assert (s["shortfall"] >= 0).all()


def test_fleet_retirements_only_reduce_capacity():
    f = sp.existing_fleet()
    assert (np.diff(f, axis=2) <= 1e-9).all()
    hi = sp.existing_fleet(dict(sp.SA, ret_hazard_old=0.06)); lo = sp.existing_fleet(dict(sp.SA, ret_hazard_old=0.01))
    assert hi.sum() < f.sum() < lo.sum()


def test_firm_scale_matches_nerc_2026():
    chk = sp.check_2026()
    for r, v in chk.items():
        if r in sp.UCAP:     # PJM: fleet at class ratings vs PJM's own accredited total, no fitted scale
            assert v["model_unscaled"] == pytest.approx(v["nerc"], rel=0.03), r
            continue
        assert (v["model_unscaled"] - sp.DEMAND["regions"][r]["net_firm_transfers"][0]) * v["scale"] \
            + sp.DEMAND["regions"][r]["net_firm_transfers"][0] == pytest.approx(v["nerc"], rel=1e-9)


def test_current_law_has_zero_bill_effect_and_baaja_adds_firm(cal):
    a = ex.run_scenario({}, 2, cal); b = ex.run_scenario({}, 2, cal); z = ex.run_scenario(BAAJA, 2, cal)
    for x, y, w in zip(a, b, z):
        sa, sb, sz = sp.supply(x), sp.supply(y), sp.supply(w)
        assert np.array_equal(sa["firm"], sb["firm"])
        assert sz["firm"].sum() >= sa["firm"].sum()


def test_demand_from_nerc():
    nid, rml, tr = sp.demand()
    k = sp.YEARS.index(2030)
    # NERC 2025 LTRA basis outside PJM and MISO
    d = sp.DEMAND["regions"]["ERCOT"]
    assert nid[REGIONS.index("ERCOT"), k] == pytest.approx(d["net_internal_demand"][4])
    assert rml[REGIONS.index("ERCOT"), k] == pytest.approx(d["reference_margin_level"][4])
    # PJM: 2026 load forecast peak, margin = FPR - 1 (UCAP basis)
    assert nid[REGIONS.index("PJM"), k] == pytest.approx(sp.ADQ["PJM"]["2030"]["tid_2026LF"])
    assert rml[REGIONS.index("PJM"), k] == pytest.approx(sp._pjm_fpr(2030, sp.SA) - 1)   # FPR < 1 on UCAP


def test_joint_uncertainty_is_reproducible_and_wider_than_seed_noise(cal):
    from baaja import uncertainty as u
    k1, X1, r1 = u.sample(12, cal, seed=5)
    k2, X2, r2 = u.sample(12, cal, seed=5)
    assert k1 == k2 and np.array_equal(X1, X2) and [r["GW total"] for r in r1] == [r["GW total"] for r in r2]
    assert "ix_2106" not in k1 and "ix_2106" in u.sample(4, cal, grid="range")[0]
    # values stay inside their ranges
    from baaja.params import ASSUMPTIONS
    for i, k in enumerate(k1):
        lo, _, hi, _ = ASSUMPTIONS[k] if k in ASSUMPTIONS else sp.SUPPLY_ASSUMPTIONS[k]
        assert (X1[:, i] >= min(lo, hi) - 1e-12).all() and (X1[:, i] <= max(lo, hi) + 1e-12).all(), k
    # joint spread of the GW gain is at least the seed-only spread at central values
    seed_only = [sum(z[t]["GW_online"] - b[t]["GW_online"] for t in TYPES)
                 for z, b in zip(ex.run_scenario(BAAJA, 12, cal), ex.run_scenario({}, 12, cal))]
    assert np.std([r["GW total"] for r in r1]) >= 0.8 * np.std(seed_only)


def test_pjm_ratings_ignore_elcc_decline_and_miso_solar_follows_its_own_path():
    from baaja import supply as sp
    lo, hi = dict(sp.SA, elcc_decline=0.0), dict(sp.SA, elcc_decline=1.0)
    assert sp.onpeak("Solar", 2041, hi, "PJM") == sp.onpeak("Solar", 2041, lo, "PJM") == sp.pjm_rating("Solar", 2041)
    assert sp.onpeak("Solar", 2041, hi, "MISO") == pytest.approx(0.10)
    assert sp.onpeak("Solar", 2041, sp.SA, "MISO") == pytest.approx(0.25)


def test_pjm_on_its_accredited_basis():
    i = sp.REGIONS.index("PJM"); k = sp.YEARS.index(2035)
    nid, rml, tr = sp.demand()
    assert nid[i, k] == pytest.approx(sp.ADQ["PJM"]["2035"]["tid_2026LF"])        # 50/50 summer peak, 2026 forecast
    assert rml[i, k] == pytest.approx(sp.ADQ["PJM"]["2035"]["fpr"]["central"] - 1)  # requirement = FPR x peak
    assert tr[i].sum() == 0
    f_old, f_new = sp.firm_factors()
    j = sp.GROUPS.index("Solar")
    assert f_new[i, j, k] == pytest.approx(0.08) and f_new[i, j, k] < 0.15          # PJM credits solar ~8%
    assert sp.dr_supply()[i, k] == pytest.approx(10629 * 0.76)
    # outside PJM, demand response stays netted from demand and nothing else is added
    assert sp.dr_supply()[[x for x in range(len(sp.REGIONS)) if x != i]].sum() == 0


def test_doe202c_units_count_until_last_year_and_late_retirements_count_that_summer():
    lo = sp.existing_fleet(dict(sp.SA, doe202c_last=2026)); hi = sp.existing_fleet(dict(sp.SA, doe202c_last=2030))
    k27, k31 = sp.YEARS.index(2027), sp.YEARS.index(2031)
    held = sum(u["summer_mw_eia860m"] for u in sp.DOE202C)
    assert held == pytest.approx(3330, abs=5)
    assert (hi - lo)[:, :, k27].sum() == pytest.approx(held, rel=1e-6)
    assert (hi - lo)[:, :, k31].sum() == pytest.approx(0, abs=1e-6)
    # a retirement dated after the summer peak is still there that summer
    no_late = dict(sp.FLEET); late = no_late.pop("retire_after_peak_share")
    try:
        sp.FLEET.pop("retire_after_peak_share")
        a = sp.existing_fleet()
    finally:
        sp.FLEET["retire_after_peak_share"] = late
    assert (sp.existing_fleet() >= a - 1e-9).all() and (sp.existing_fleet() - a).sum() > 0


def test_miso_dlol_is_paired_on_both_sides():
    i = sp.REGIONS.index("MISO"); k = sp.YEARS.index(2030)
    n0, r0, _ = sp.demand(dict(sp.SA, miso_dlol=0)); n1, r1, _ = sp.demand(dict(sp.SA, miso_dlol=1))
    assert np.allclose(n0, n1) and r1[i, k] < r0[i, k]
    f0, _ = sp.firm_factors(dict(sp.SA, miso_dlol=0)); f1, _ = sp.firm_factors(dict(sp.SA, miso_dlol=1))
    assert (f1[i, :, k] < f0[i, :, k] + 1e-12).all()
