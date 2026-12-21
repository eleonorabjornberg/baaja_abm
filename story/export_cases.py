"""Export paired project traces and the published cohort figures for the story."""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from baaja import experiments as ex
from baaja import supply as sp
from baaja.model import KIND, simulate
from baaja.params import BAAJA, REGIONS, LEVERS, NON_ISO_IDX, RTO_IDX, UTILITY_OWNED
from baaja.sims import pjm_case


def read(file):
    return json.loads((ROOT / file).read_text())


def scalar(value):
    value = float(value)
    return round(value, 4) if math.isfinite(value) else None


def value(row, key, i):
    return scalar(row[key][i]) if key in row else None


def project_case(row, i):
    starts = float(row["t0"][i])
    finished = bool(row["done"][i])
    online = finished and row["tCOD"][i] <= row["T"]
    stage = int(row["stage"][i]) if "stage" in row else 0
    treated = bool(row["decided"][i])
    return {
        "gridReady": value(row, "grid_ready", i), "buildStart": value(row, "build_start", i),
        "queue": value(row, "tres", i), "firstCost": value(row, "first_cost", i),
        "revisedCost": value(row, "revised_cost", i), "value": value(row, "value_at_result", i),
        "agreementOffer": value(row, "agreement_offer", i), "agreement": value(row, "tIA", i),
        "gridWithdrawal": value(row, "gwd", i), "waitClock": value(row, "W", i),
        "review": KIND[int(row["kind"][i])] if row["nexus"][i] else None,
        "reviewStart": value(row, "review_start", i) if row["nexus"][i] else None,
        "permitDecision": value(row, "tDec", i) if treated else None,
        "permitClear": value(row, "tPermit", i) if treated and not row["killed"][i] else None,
        "reviewCut": value(row, "cut_months", i) if row["trunc"][i] and treated else None,
        "sued": bool(row["sued"][i]), "paused": bool(row["paused"][i]),
        "lost": bool(row["lost"][i]), "vacated": bool(row["vacated"][i]), "halted": bool(row["halted"][i]),
        "stop": "online" if online else "withdrawn_first" if stage == 1 else "withdrawn_agreement" if stage == 2 else
                "stopped" if row["killed"][i] else "after_horizon" if finished else "withdrawn",
        "online": value(row, "tCOD", i) if online else None,
        "waitMonths": round(float(row["tCOD"][i]) - starts, 4) if online else None,
    }


def traces(overrides, seed, cal, region=None):
    p = ex.params({**overrides, "story_trace": True}, cal)
    rows = simulate(p, seed, ex.politics_draw(seed, len(p["turnovers"])))
    result = {}
    for row in rows:
        if row["mw"] <= 0 or row["type"] == "Hydro relicense":
            continue
        for i, start in enumerate(row["t0"]):
            if row["seeded"][i] or start < p["ix_rule_month"] or start >= p["ix_rule_month"] + 72:
                continue
            if region and (REGIONS[int(row["region"][i])] != region or "tres" not in row):
                continue
            if region is None and not (row["nexus"][i] and row["decided"][i]):
                continue
            key = (row["type"], int(row["region"][i]), float(start), bool(row["cand"][i]) if "cand" in row else False)
            if key in result:
                raise ValueError(f"Ambiguous project key {key}")
            result[key] = {"mw": float(row["mw"]), "path": project_case(row, i)}
    return result


def leaves(value):
    if isinstance(value, dict):
        return {k: leaves(v) for k, v in value.items()}
    if isinstance(value, list):
        return [leaves(v) for v in value]
    return scalar(value) if isinstance(value, float) else value


def paths(cases, cal, kind):
    seed = 17
    paired = {key: traces(over, seed, cal, "PJM" if kind == "pjm" else None) for key, over in cases.items()}
    common = set.intersection(*(set(items) for items in paired.values()))
    eligible = []
    for key in common:
        traces_by_policy = {case: items[key]["path"] for case, items in paired.items()}
        outcomes = list(traces_by_policy.values())
        if kind == "pjm":
            a, b = traces_by_policy["pjm:first-now"], traces_by_policy["pjm:revised-now"]
            if not (a["firstCost"] and b["revisedCost"] is not None and a["value"] > 0):
                continue
            score = 8 * (a["stop"] != b["stop"]) + 2 * (a["firstCost"] > b["revisedCost"]) + len({v["stop"] for v in outcomes})
        elif kind == "certainty":
            score = 12 * any(x["halted"] for x in outcomes) + len({x["stop"] for x in outcomes})
        elif kind in ("grid", "control", "supply"):
            times = {x["online"] for x in outcomes}
            score = 7 * (len({x["stop"] for x in outcomes}) > 1) + 4 * (len(times) > 1) + int(any(x["online"] for x in outcomes))
            # Include a non-ISO onshore file that can reach operation in both routes.
            if kind == "control" and key[0] == "Onshore wind" and key[1] in NON_ISO_IDX and all(x["stop"] == "online" for x in outcomes):
                score += 13
        elif kind == "permit":
            score = 5 * any(x["reviewCut"] for x in outcomes) + len({x["stop"] for x in outcomes})
        else:
            stops = {x["stop"] for x in outcomes}
            score = 10 * (len(stops) > 1) + 5 * any(x["sued"] for x in outcomes) + 3 * any(x["paused"] for x in outcomes)
        eligible.append((score, key, traces_by_policy))
    eligible.sort(key=lambda x: (-x[0], x[1]))
    choices = []
    for tech in ("Solar", "Onshore wind", "Offshore wind", "Gas", "Storage"):
        candidate = next((item for item in eligible if item[1][0] == tech), None)
        if candidate:
            choices.append(candidate)
        if len(choices) == 3:
            break
    assert choices and (kind != "pjm" or choices[0][0] >= 8), (kind, len(eligible), eligible[:1])
    return [{"id": f"{kind}-{i+1}", "seed": seed, "tech": key[0], "region": REGIONS[key[1]],
             "start": scalar(key[2]), "mw": paired[next(iter(cases))][key]["mw"], "paths": runs}
            for i, (_, key, runs) in enumerate(choices)]


def grid_story(cal, baseline):
    results = read("results/sim3_grid.json")["results"]
    overrides = {
        "baseline": {},
        "same-pace": {**BAAJA, "ix_cut_rto": 0.0},
        "reform": {**BAAJA, "ix_cut_rto": 0.10},
    }
    totals = {"baseline": baseline, "same-pace": results["0.0"]["totals"], "reform": results["0.1"]["totals"]}
    return {
        "projects": paths(overrides, cal, "grid"),
        "cases": {key: {"metrics": {
            "online": values["GW_new"]["mean"],
            "renew": values["GW Renewable (new)"]["mean"],
            "build": values["median_months_to_COD | Renewable (new)"]["mean"],
        }} for key, values in totals.items()},
    }


def main():
    cal = read("results/calibration.json")["calibration"]
    pjm_run = read("results/pjm_case.json")
    pjm, pjm_options = {}, {}
    labels = ["baseline", "first-now", "first-later", "revised-now", "revised-later"]
    for (source, quantiles), prefix in zip(pjm_case.SOURCES.items(), ("spp", "pjm")):
        base = {"restudy_q": quantiles, "restudy_extra": {"PJM": pjm_case.X_TC1}}
        pjm_options[prefix + ":baseline"] = {**pjm_case.LAW, **base}
        for label, (name, override) in zip(labels[1:], pjm_case.DESIGNS):
            pjm_options[prefix + ":" + label] = {**pjm_case.DESIGN, **base, **override}
        for key, original in zip(labels, ["current process"] + [x[0] for x in pjm_case.DESIGNS]):
            case = pjm_run[source + "|" + original]
            pjm[prefix + ":" + key] = {k: case[k] for k in ("pjm_online", "diff_pjm_online", "total")}
    pjm_run["_meta"]["sweep"] = {prefix: [
        {"months": pjm_run["_meta"]["sweep_gap"][source][i],
         "delta": pjm_run[f"sweep X={x} {source}|{pjm_case.DESIGNS[0][0]}"]["diff_pjm_online"]["mean"]}
        for i, x in enumerate(pjm_case.SWEEP_X)] for prefix, source in zip(("spp", "pjm"), pjm_case.SOURCES)}
    observed = read("data/pjm_tc1.json")
    observed["panel"] = {"AE1-114": observed["panel"]["AE1-114"]}
    extras = {}
    for key, label, file, lever in (
        ("permit", "Permitting provisions (central)", "sim1_permitting", "permitting"),
        ("court", "Court provisions only (Sec.1110/2201)", "sim2_litigation", "litigation"),
    ):
        result = read(f"results/{file}.json")["scenarios"]
        baseline = result["Current law"]["totals"]
        extras[key] = {"projects": paths({"baseline": {}, "reform": LEVERS[lever]}, cal, key),
                       "cases": {"baseline": {"totals": baseline}, "reform": {
                           "totals": result[label]["totals"], "delta": result[label]["diff_vs_baseline"]}}}
    base = read("results/sim1_permitting.json")["scenarios"]["Current law"]["totals"]
    extras["grid"] = grid_story(cal, base)
    halt = read("results/sim4_certainty.json")["halted"]["random (default)"]
    certainty = {"baseline": {**BAAJA, "halt_mult": 1.0}, "reform": BAAJA}
    control = read("results/sim5_decision_control.json")
    levels = control["level_by_market"]
    gains = control["gain_by_market"]["BAAJA + Sec.2106 at 15%"]
    utility = sum(UTILITY_OWNED[t] * sum(a["mean"] for a in values.values()) for t, values in levels.items())
    utility_gain = sum(UTILITY_OWNED[t] * sum(a["mean"] for a in values.values()) for t, values in gains.items())
    market = {m: sum(x[m]["mean"] for x in levels.values()) for m in ("ISO", "non-ISO")}
    gain = {m: sum(x[m]["mean"] for x in gains.values()) for m in market}
    supply = read("results/sim6_supply.json")
    year = supply["years"].index(2041)
    national = {k: supply["national_law"][k][year]["mean"] for k in ("firm", "shortfall", "regions_below_rml", "installed")}
    supply_effect = supply["effects"]["BAAJA + Sec.2106 10% cut"]
    effects = {k: supply_effect[k]["2041"]["mean"] for k in national}

    def market_metrics(iso, other, utility):
        return {"online": iso + other, "iso": iso, "other": other, "utility": utility, "merchant": iso + other - utility}

    def supply_metrics(firm, shortfall, below, installed):
        return {"firm": firm/1000, "shortfall": shortfall/1000, "below": below, "installed": installed/1000}

    for name, overrides, a, b in (
        ("certainty", certainty, {"halted":halt["no1401"]["mean"]}, {"halted":halt["baaja"]["mean"]}),
        ("control", {"baseline": {}, "reform": {**BAAJA,"ix_cut_rto":.15}}, market_metrics(market["ISO"], market["non-ISO"], utility),
         market_metrics(market["ISO"] + gain["ISO"], market["non-ISO"] + gain["non-ISO"], utility + utility_gain)),
        ("supply", {"baseline": {}, "reform": {**BAAJA,"ix_cut_rto":.10}}, supply_metrics(*national.values()),
         supply_metrics(*(national[k] + effects[k] for k in national))),
    ):
        extras[name] = {"projects": paths(overrides,cal,name),
                        "cases":{"baseline":{"metrics":a},"reform":{"metrics":b}}}
    for project in extras["control"]["projects"]:
        index = REGIONS.index(project["region"])
        project.update(market="Non-ISO" if index in NON_ISO_IDX else "ISO/RTO",
                       studyCutCovered=index in RTO_IDX, technologyUtilityShare=UTILITY_OWNED[project["tech"]])
    for project in extras["supply"]["projects"]:
        region, tech = project["region"], project["tech"]
        # Match the regional adjustment applied to new units in the supply calculation.
        credit = sp.onpeak(sp.MODEL_GROUP[tech], 2041, sp.SA, region) * min(supply["firm_scale"][region], 1.0)
        project["reserveTarget"] = supply["law_rml"][region][year]
        base_margin = supply["law_reserve_margin"][region][year]["mean"]
        for case, path in project["paths"].items():
            path["peakCreditMW"] = project["mw"] * credit if path["stop"] == "online" else 0.0
            path["regionalReserveMargin"] = base_margin + (supply_effect[region]["rm"]["2041"]["mean"] if case == "reform" else 0.0)
    national_comparison = read("results/sec2106_decomposition.json")
    national = [{"label": label, **national_comparison[key]["diff_GW_new"]} for label, key in (
        ("First estimate at the single decision", "A|+ relative screen (central)"),
        ("Only published locations skip the re-study", "A|only published locations skip the round"),
                ("Revised cost at the single decision", "A|re-study cost change kept"),
        ("SPP-style fixed network charge", "A|SPP-style: fixed network charge for every request"),
    )]
    exported = {"pjm": {"projects": paths(pjm_options, cal, "pjm"), "cases": pjm, "meta": pjm_run["_meta"],
                       "observed": observed, "national": national}, **extras}
    (ROOT / "story" / "cases.json").write_text(json.dumps(leaves(exported), ensure_ascii=False, allow_nan=False,
                                                          separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
