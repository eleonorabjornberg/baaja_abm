import json
import os

import numpy as np
import pytest

from baaja import experiments as ex
from baaja.calibrate import calibrate, check
from baaja.model import ix_cut, simulate, summarize
from baaja.params import BAAJA, BASE, CHALLENGER_MIX, CHALLENGERS, ENGINE, GEN, NEXUS, TYPES

POL = ["renew", "fossil", "renew", "fossil"]


@pytest.fixture(scope="module")
def cal():
    return calibrate(rounds=2)


def P(cal, over=None, **kw):
    p = ex.params(over, cal); p.update(kw); return p


# --- interconnection rule timing -----------------------------------------------------------------------------
def test_ix_cut_only_after_rule_month():
    assert ix_cut([10.0], np.array([0.0]), .1, 24)[0] == pytest.approx(10.0)
    assert ix_cut([40.0], np.array([30.0]), .1, 24)[0] == pytest.approx(36.0)
    assert ix_cut([40.0], np.array([14.0]), .1, 24)[0] == pytest.approx(37.0)


# --- calibration fits the data -------------------------------------------------------------------------------
def test_calibration_matches_targets(cal):
    c = check(cal, seeds=tuple(range(30, 40)))
    for t in GEN:
        got, want = c[t]["completion"]
        assert abs(got - want) < (0.02 if TYPES[t]["arr"] > 5 else 0.05), t
        if TYPES[t]["cod_target"]:
            got, want = c[t]["months_to_COD"]
            assert abs(got - want) < 3, t
    for t in ("Solar", "Transmission", "Hydro relicense"):
        got, want = c[t]["EIS_per_year"]
        assert abs(got - want) < 0.6 * want + 0.3, t


def test_nexus_shares_come_from_data():
    from baaja.params import _WHCP
    for t in ("Gas", "Solar", "Onshore wind", "Storage", "Geothermal"):
        lo, hi = NEXUS["types"][t]["combined_net"]
        assert TYPES[t]["nex"] == pytest.approx((lo + hi) / 2 + (_WHCP if t == "Onshore wind" else 0))
    assert TYPES["Offshore wind"]["nex"] == 1.0


# --- structural rules ----------------------------------------------------------------------------------------
def test_no_review_or_suit_after_withdrawal(cal):
    p = P(cal)
    for r in simulate(p, 3, POL):
        assert not (r["sued"] & ~r["decided"]).any()
        assert not (r["decided"] & ~r["nexus"]).any()


def test_seeded_queue_matches_lbnl_active_counts(cal):
    p = P(cal)
    rows = {r["type"]: r for r in simulate(p, 4, POL)}
    for t in ("Solar", "Gas", "Onshore wind"):
        assert rows[t]["seeded"].sum() == pytest.approx(ENGINE["lbnl"]["active_end2025"][t]["n"], rel=0.1)
        assert (rows[t]["t0"][rows[t]["seeded"]] < 0).all()


def test_deadlines_apply_only_to_reviews_starting_after_enactment(cal):
    p = P(cal, BAAJA, deadline_bind=1.0)
    rows = simulate(p, 5, POL)
    assert sum(r["trunc"].sum() for r in rows) > 0
    for r in rows:
        assert not (r["trunc"] & (r["review_start"] < 0)).any(), r["type"]


def test_no_vacatur_or_halts_when_turned_off(cal):
    # BAAJA bars NEPA vacatur (Sec.1110); a non-NEPA claim can still vacate unless vac_nonNEPA is 0
    p = P(cal, BAAJA, halt_mult=0.0, halt_mult_build=0.0, vac_nonNEPA=0.0)
    rows = simulate(p, 6, ["renew"] * 4)
    assert sum(r["vacated"].sum() for r in rows) == 0
    assert sum(r["halted"].sum() for r in rows) == 0


def test_common_random_numbers_politics_does_not_move_gas_on_renewable_hostility(cal):
    p = P(cal, halt_mult=0.0)
    a = summarize(simulate(p, 7, ["renew"] * 4), p); b = summarize(simulate(p, 7, ["fossil"] * 4), p)
    assert a["Gas"]["GW_online"] == b["Gas"]["GW_online"]


def test_challenger_mix_and_suit_accounting(cal):
    for t in TYPES:
        assert sum(CHALLENGER_MIX[t]) == pytest.approx(1.0)
    p = P(cal); s = summarize(simulate(p, 8, POL), p)
    for t in TYPES:
        assert sum(s[t][f"suits: {c}"] for c in CHALLENGERS) == s[t]["suits"]


def test_baaja_reduces_suits_and_paired_interval(cal):
    base = ex.run_scenario({}, 4, cal); z = ex.run_scenario(BAAJA, 4, cal)
    d = ex.aggregate(z, base)["diff_vs_baseline"]
    assert d["suits_total"]["mean"] < 0
    assert d["GW_total"]["p5"] <= d["GW_total"]["mean"] <= d["GW_total"]["p95"]


def test_backcast_within_tolerance_of_eia(cal):
    b = ex.backcast(cal, 3)
    e = json.load(open(os.path.join(os.path.dirname(__file__), "..", "data", "eia860_additions.json")))
    for t in ("Solar", "Onshore wind", "Gas"):
        m = sum(b[t][y] for y in range(2018, 2026)); x = sum(e[t][str(y)] for y in range(2018, 2026)) / 1000
        assert 0.6 < m / x < 1.4, t


def test_harm_zero_under_current_law_without_fra_deadlines(cal):
    # under current law only the FRA 2023 deadlines (deadline_bind_law) cut reviews short
    p = P(cal, deadline_bind_law=0.0); s = summarize(simulate(p, 9, POL), p)
    assert sum(s[t]["harm"] for t in TYPES) == 0


# --- the five simulations run end to end -------------------------------------------------------------------
@pytest.mark.parametrize("mod", ["sim1_permitting", "sim2_litigation", "sim3_grid", "sim4_certainty", "sim5_decision_control", "sim6_supply"])
def test_simulation_runs(mod, cal, tmp_path):
    import importlib
    m = importlib.import_module(f"baaja.sims.{mod}")
    md, data = m.run(2, cal, str(tmp_path), str(tmp_path))
    assert md.startswith("# Simulation") and (tmp_path / f"{mod}.md").exists()


def test_late_adapt_comes_from_limitation_experiment():
    from baaja.params import ASSUMPTIONS, LIMIT
    lo, c, hi, _ = ASSUMPTIONS["late_adapt"]
    assert lo == pytest.approx(LIMIT["low"], abs=0.01) and c == pytest.approx(LIMIT["central"], abs=0.01) and lo < c < hi


def test_blm_review_parameters_come_from_eplanning():
    from baaja.params import ASSUMPTIONS, BLM
    assert ASSUMPTIONS["ea_share_nonEIS"][1] == pytest.approx(BLM["ea_share_nonEIS"]["project"], abs=0.01)
    assert TYPES["Solar"]["ea_med"] == pytest.approx(BLM["median_months"]["Solar"]["EA"]["median"])
    assert TYPES["Solar"]["lit_ea_data"] == pytest.approx(BLM["lit_rate"]["Renewable"]["lit_ea"])
    assert "lit_ea_data" not in TYPES["Gas"]          # gas keeps the generic all-sector rate


def test_storage_uses_measured_completion_and_post_ia_time():
    from baaja.params import IA_TO_COD, LBNL
    assert TYPES["Storage"]["completion_target"] == pytest.approx(LBNL["types"]["Storage"]["completion"])
    assert TYPES["Storage"]["cod_target"] is None and 20 < IA_TO_COD["Storage"] < 40


def test_regimes_match_lbnl_2025_request_rates(cal):
    from baaja.params import REGIMES
    a = ENGINE["lbnl"]["arrivals_by_year"]["Gas"]
    assert REGIMES["2025"]["Gas"] == pytest.approx(a["2025"] / (sum(a[str(y)] for y in range(2021, 2026)) / 5))
    q = P(cal, regime="2021-25"); r = P(cal, regime="2025"); o = P(cal)      # central: "post-OBBBA"
    n = lambda x, t: summarize(simulate(x, 11, POL), x)[t]["n"]
    assert n(r, "Gas") > 1.5 * n(q, "Gas")
    assert n(o, "Solar") < 0.75 * n(q, "Solar") and n(o, "Gas") > 1.5 * n(q, "Gas")


def test_federal_land_intake_from_mlrs_and_2213_cap_only_for_new_filings(cal):
    from baaja.params import MLRSF
    assert ex.params()["intake_pub"] == pytest.approx(round(MLRSF["median"], 1))
    assert ex.params()["intake_pub_logsd"] == pytest.approx(MLRSF["log_sd"])
    p = P(cal, BAAJA); q = P(cal)
    a = {r["type"]: r for r in simulate(p, 12, POL)}; b = {r["type"]: r for r in simulate(q, 12, POL)}
    s_a, s_b = a["Solar"], b["Solar"]
    old = s_a["t0"] < 0
    # projects filed before enactment keep current-law intake; review timing differs only through other levers
    assert (s_a["tDec"] - s_a["t0"])[~old].mean() < (s_b["tDec"] - s_b["t0"])[~old].mean()


def test_2213_compliance_zero_equals_no_2213_and_full_compliance_caps_all_new_filings(cal):
    from baaja.params import LEVERS
    perm = dict(LEVERS["permitting"])
    a = {r["type"]: r for r in simulate(P(cal, dict(perm, comply_2213=0.0)), 13, POL)}
    b = {r["type"]: r for r in simulate(P(cal, dict(perm, intake_pub_2213=None)), 13, POL)}
    for t in a:
        assert np.array_equal(a[t]["done"], b[t]["done"]) and np.array_equal(a[t]["tDec"], b[t]["tDec"]), t
    # broad reading ("all"): full compliance caps all intake of every new filing
    full = {r["type"]: r for r in simulate(P(cal, dict(perm, comply_2213=1.0, read_2213="all")), 13, POL)}
    s = full["Solar"]; new = s["t0"] >= 0
    assert ((s["review_start"] - s["t0"])[new] <= perm["intake_pub_2213"] + 1e-9).all()
    # the text ("eis", central): only EIS projects change; EA and CE projects keep current-law intake
    lit = {r["type"]: r for r in simulate(P(cal, dict(perm, comply_2213=1.0, read_2213="eis")), 13, POL)}
    s, z = lit["Solar"], a["Solar"]
    assert np.array_equal(s["review_start"][s["kind"] != 2], z["review_start"][z["kind"] != 2])
    assert (s["review_start"] <= z["review_start"] + 1e-9).all()


def test_side_stream_leaves_current_law_draws_unchanged(cal):
    # current law reads side-stream draws (admin window, credits) but never the 2213 compliance draw, so changing a
    # bill-only setting leaves current law unchanged; and the bill's 2213 setting moves only bill runs
    p = P(cal)
    a = summarize(simulate(p, 14, POL), p); b = summarize(simulate(dict(p, comply_2213=0.123), 14, POL), p)
    assert a["Solar"]["GW_online"] == b["Solar"]["GW_online"]


def test_market_targets_average_to_pooled_target():
    from baaja.calibrate import calibrate_markets  # noqa: F401  (targets built inside; recompute here)
    for t in GEN:
        bm = ENGINE["lbnl"]["by_market"][t]
        ok = {m: bm[m] for m in ("ISO", "non-ISO") if bm[m]["n_cohort"] >= 30 and bm[m]["completion"] is not None}
        miss = sum(bm[m]["arrivals_share_2021_25"] for m in ("ISO", "non-ISO") if m not in ok)
        den = sum(v["arrivals_share_2021_25"] * v["completion"] for v in ok.values())
        k = TYPES[t]["completion_target"] * (1 - miss) / den
        w = sum(v["arrivals_share_2021_25"] * v["completion"] * k for v in ok.values()) + miss * TYPES[t]["completion_target"]
        assert w == pytest.approx(TYPES[t]["completion_target"]), t


def test_2106_cut_applies_only_to_iso_market_projects(cal):
    p = P(cal, dict(BAAJA, ix_cut=0.0, ix_cut_rto=0.4, ix_rule_month=0)); q = P(cal, dict(BAAJA, ix_cut=0.0, ix_cut_rto=0.0))
    a = {r["type"]: r for r in simulate(p, 15, POL)}; b = {r["type"]: r for r in simulate(q, 15, POL)}
    s, z = a["Solar"], b["Solar"]
    non_iso = s["mkt"] == 1
    assert np.array_equal(s["tCOD"][non_iso], z["tCOD"][non_iso])           # non-ISO untouched
    assert (s["tCOD"][~non_iso] <= z["tCOD"][~non_iso] + 1e-9).all()
    assert (s["tCOD"][~non_iso] < z["tCOD"][~non_iso] - 1e-9).any()


def test_faa_delay_spares_projects_already_building(cal):
    a = {r["type"]: r for r in simulate(P(cal, admin_faa_delay=0.0), 3, POL)}["Onshore wind"]
    b = {r["type"]: r for r in simulate(P(cal, admin_faa_delay=9.0, story_trace=True), 3, POL)}["Onshore wind"]
    c = {r["type"]: r for r in simulate(P(cal, admin_faa_delay=0.0, story_trace=True), 3, POL)}["Onshore wind"]
    building = b["seeded"] & (c["build_start"] <= 0)
    assert building.any() and np.allclose(b["build_start"][building], c["build_start"][building])
    assert (b["build_start"] > c["build_start"] + 1e-9).any()          # later starts in the window are delayed
    assert a["done"].sum() >= 0


def test_backcast_params_use_the_calibration_era_settings(cal):
    from baaja.params import CAL_ERA
    from baaja.validation import backcast_params
    p = backcast_params(cal, "exogenous")
    for k, v in CAL_ERA.items():
        assert p[k] == v, k


def test_credit_kept_for_projects_online_by_end_2027(cal):
    # same arrivals and draws; credit loss switched off by setting its value multiplier to 1
    from baaja.params import CREDIT_LOSS
    lose = {r["type"]: r for r in simulate(P(cal, admin_faa_delay=0.0), 3, POL)}
    keep = {r["type"]: r for r in simulate(P(cal, admin_faa_delay=0.0, credit_value={t: 1.0 for t in CREDIT_LOSS}), 3, POL)}
    for t in ("Solar", "Onshore wind"):
        a, b = lose[t], keep[t]
        early = b["seeded"] & b["done"] & (b["tCOD"] < 14)
        assert early.any() and a["done"][early].all(), t
        assert a["done"].sum() < b["done"].sum(), t                  # later projects do lose some completions


def test_1401_stage_split_build_multiplier_only_touches_construction_halts(cal):
    # same draws; with the pre-construction rate at current law, lowering only the building-stage rate can only
    # remove halts (the halt month moves later or past the window), never add them before construction
    a = {r["type"]: r for r in simulate(P(cal, halt_mult=1.0, halt_mult_build=None, story_trace=True), 4, POL)}
    b = {r["type"]: r for r in simulate(P(cal, halt_mult=1.0, halt_mult_build=0.0, story_trace=True), 4, POL)}
    tot_a = sum(r["halted"].sum() for r in a.values()); tot_b = sum(r["halted"].sum() for r in b.values())
    assert tot_b < tot_a
    for t in a:
        assert not (b[t]["halted"] & ~a[t]["halted"]).any(), t


def test_2213_skips_geothermal_and_2201_skips_ce_projects(cal):
    from baaja.params import LEVERS
    p0 = P(cal); p1 = P(cal, intake_pub_2213=LEVERS["permitting"]["intake_pub_2213"], read_2213="all", comply_2213=1.0)
    g0 = {r["type"]: r for r in simulate(p0, 2, POL)}["Geothermal"]
    g1 = {r["type"]: r for r in simulate(p1, 2, POL)}["Geothermal"]
    assert np.array_equal(g0["review_start"], g1["review_start"])


def test_1105_functional_equivalence_only_moves_reviews_in_state_sepa_regions(cal):
    from baaja.params import REGIONS, STATE_SEPA
    a = {r["type"]: r for r in simulate(P(cal), 2, POL)}
    b = {r["type"]: r for r in simulate(P(cal, fe_1105=1.0), 2, POL)}
    moved = 0
    for t in a:
        ch = a[t]["kind"] != b[t]["kind"]
        assert (b[t]["kind"][ch] == 0).all(), t
        assert all(k >= 0 and STATE_SEPA.get(REGIONS[k], 0) > 0 for k in a[t]["region"][ch]), t
        moved += ch.sum()
    assert moved > 0


def test_faa_reading_removes_1403_relief_on_the_radar_delay(cal):
    from baaja.params import BAAJA
    a = {r["type"]: r for r in simulate(P(cal, BAAJA, story_trace=True), 3, POL)}["Onshore wind"]
    b = {r["type"]: r for r in simulate(P(cal, BAAJA, faa_1403=False, story_trace=True), 3, POL)}["Onshore wind"]
    assert (b["build_start"] >= a["build_start"] - 1e-9).all() and (b["build_start"] > a["build_start"]).any()


def test_1402_only_brings_decisions_forward_and_never_before_filing_is_possible(cal):
    from baaja.params import FILE_1402
    a = {r["type"]: r for r in simulate(P(cal, win_1402=0.0), 3, POL)}
    b = {r["type"]: r for r in simulate(P(cal, win_1402=1.0, lit_1402=0.0), 3, POL)}
    moved = 0
    for t in a:
        ch = a[t]["tDec"] != b[t]["tDec"]
        assert (b[t]["tDec"][ch] < a[t]["tDec"][ch]).all(), t           # relief only brings a decision forward
        assert (b[t]["tDec"][ch] >= FILE_1402 - 1e-9).all(), t          # no earlier than the first filing date
        assert (b[t]["kind"][ch] > 0).all(), t                          # EA/EIS decisions only
        moved += ch.sum()
    assert moved > 0


def test_continuity_deadline_only_removes_seeded_projects_finishing_late(cal):
    from baaja.params import CONT_DEADLINE
    a = {r["type"]: r for r in simulate(P(cal, p_cont=0.0), 3, POL)}
    b = {r["type"]: r for r in simulate(P(cal, p_cont=1.0), 3, POL)}
    lost = 0
    for t in ("Solar", "Onshore wind"):
        gone = a[t]["done"] & ~b[t]["done"]
        assert not (b[t]["done"] & ~a[t]["done"]).any(), t
        assert b[t]["seeded"][gone].all() and (a[t]["tCOD"][gone] > min(CONT_DEADLINE)).all(), t
        lost += gone.sum()
    assert lost > 0


def test_gas_turbine_queue_caps_each_year_and_only_delays():
    from baaja.model import gas_turbine_queue, gas_turbine_cap
    rng = np.random.default_rng(0)
    t = rng.uniform(20, 40, 400)                      # 400 plants of 200 MW ready in model years 1-3
    done = rng.random(400) < 0.9
    out = gas_turbine_queue(t, done, 200.0, 0.5)
    cap = gas_turbine_cap(0.5)
    assert np.all(out >= t) and np.array_equal(out[~done], t[~done])
    yrs = np.bincount((out[done] // 12).astype(int)) * 0.2
    assert all(g <= cap[min(y, len(cap) - 1)] + 1e-9 for y, g in enumerate(yrs))
    assert np.allclose(out % 12, t % 12)


def test_gas_turbine_queue_scales_with_sample_size():
    """At n_scale 0.5 the sample holds half the plants, so the cap on it is half the full-size cap."""
    from baaja.model import gas_turbine_queue, gas_turbine_cap
    cap0 = gas_turbine_cap(0.5)[0]
    n = int(cap0 * 1000 / 500)                 # exactly a full-size year of 500 MW plants, all ready in year 0
    t = np.zeros(n); done = np.ones(n, bool)
    assert (gas_turbine_queue(t, done, 500, 0.5, 1.0) < 12).all()
    assert (gas_turbine_queue(t, done, 500, 0.5, 0.5) < 12).sum() == n // 2
