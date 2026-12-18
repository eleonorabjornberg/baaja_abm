"""PJM case study: the TC1 panel keeps leavers in the cohort, and the case-study settings act only where they say."""
import json
import os

import numpy as np
import pytest

from baaja import experiments as ex
from baaja.model import simulate
from baaja.params import BAAJA, REGIONS, TYPES

HERE = os.path.dirname(__file__)
TC1 = os.path.join(HERE, "..", "data", "pjm_tc1.json")
CAL = os.path.join(HERE, "..", "results", "calibration.json")
POL = ["renew", "fossil", "renew", "fossil"]
PJM = REGIONS.index("PJM")


@pytest.fixture(scope="module")
def tc1():
    return json.load(open(TC1))


@pytest.fixture(scope="module")
def cal():
    if not os.path.exists(CAL):
        pytest.skip("no results/calibration.json (run.py --all)")
    return json.load(open(CAL))["calibration"]


def test_leavers_stay_in_the_cohort_denominator(tc1):
    P = tc1["panel"]
    tot = sum(r["mfo"] for r in P.values())
    assert tot == pytest.approx(tc1["cohort"]["mw"])
    left = sum(s["mw_left"] for s in tc1["stages"])
    final = sum(r["mfo"] for r in P.values() if r["in_FINAL"])
    assert left + final == pytest.approx(tot)                   # every Phase I MW is either final or left at a stage
    assert tc1["stages"][1]["share_left_of_cohort"] == pytest.approx(tc1["stages"][1]["mw_left"] / tot)


def test_later_costs_of_leavers_are_missing_not_zero(tc1):
    keys = ["PH1", "PH2", "PH3", "FINAL"]
    for r in tc1["panel"].values():
        n = keys.index(r["last_posting"]) + 1
        assert all(r[f"cost_{k}"] is not None for k in keys[:n])
        assert all(r[f"cost_{k}"] is None for k in keys[n:])


def test_ae1_114_matches_pjm_postings(tc1):
    r = tc1["panel"]["AE1-114"]
    assert r["tech"] == "Wind"
    assert r["cost_PH3"] == pytest.approx(20.26e6, rel=1e-3)
    assert r["cost_FINAL"] == pytest.approx(17.41e6, rel=1e-3)


def test_survivor_changes_fall_and_leaver_changes_rise(tc1):
    rs = tc1["restudy"]
    assert rs["stayed"]["median"] < 0 < rs["left_after_a_later_posting"]["median"]
    assert len(rs["pooled"]["q"]) == 101 and np.all(np.diff(rs["pooled"]["q"]) >= 0)


def _rows(o, cal):
    return {r["type"]: r for r in simulate(ex.params(o, cal), 4, POL) if TYPES[r["type"]]["ix"]}


def test_restudy_extra_delays_only_pjm(cal):
    o = dict(BAAJA, grid="agents", grid_2106=False, grid_2109=0.0, grid_2110=0.0)
    a, b = _rows(o, cal), _rows(dict(o, restudy_extra={"PJM": 12.0}), cal)
    for t in a:
        ra, rb = a[t], b[t]
        assert np.array_equal(ra["tIA"][ra["region"] != PJM], rb["tIA"][rb["region"] != PJM])
    gap = lambda r: np.nanmedian((r["tIA"] - r["tres"])[(r["region"] == PJM) & (r["stage"] == 3) & ~r["seeded"]])
    assert gap(b["Solar"]) > gap(a["Solar"]) + 6


def test_adopt_only_limits_sec2106_to_named_regions(cal):
    o = dict(BAAJA, grid="agents", adopt_2106=1.0, screen_2106=0.0, planned_share_2106=0.0, grid_2109=0.0,
             grid_2110=0.0, lag_2106=1.0)
    a = _rows(dict(o, adopt_only=["PJM"]), cal)
    b = _rows(dict(o, grid_2106=False), cal)
    for t in a:
        assert np.array_equal(a[t]["tIA"][a[t]["region"] != PJM], b[t]["tIA"][b[t]["region"] != PJM])
        assert np.array_equal(a[t]["done"][a[t]["region"] != PJM], b[t]["done"][b[t]["region"] != PJM])
