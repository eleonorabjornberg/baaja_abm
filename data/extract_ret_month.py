"""Share of each year's announced retirements that falls after the summer peak (retirement month September or later).

Usage: python data/extract_ret_month.py EIA860M_SEP2026_XLSX   -> adds `retire_after_peak_share` to data/fleet_targets.json

extract_fleet.py keeps only the retirement year, so a unit retiring in, say, December 2028 would otherwise be missing
from the 2028 summer peak. EIA-860M Sep 2026 (the same vintage extract_fleet.py uses) gives the month for planned
retirements of operating units and for units retired in 2026. The share is by region x group x year, in net summer
MW, and baaja/supply.py applies it to the fleet's announced retirements (those units count for one more summer).
"""
import json, os, sys

import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from extract_fleet import GROUP, region   # noqa: E402


def run(f860m):
    op = pd.read_excel(f860m, "Operating", header=2).rename(columns={"Planned Retirement Month": "m", "Planned Retirement Year": "y"})
    rt = pd.read_excel(f860m, "Retired", header=2).rename(columns={"Retirement Month": "m", "Retirement Year": "y"})
    d = pd.concat([op, rt[pd.to_numeric(rt.y, errors="coerce") >= 2026]], ignore_index=True)
    d["y"] = pd.to_numeric(d.y, errors="coerce"); d["m"] = pd.to_numeric(d.m, errors="coerce")
    d = d[d.y.between(2026, 2045) & d.m.notna()]
    d["mw"] = pd.to_numeric(d["Net Summer Capacity (MW)"], errors="coerce").fillna(0)
    d["region"] = [region(b, s) for b, s in zip(d["Balancing Authority Code"], d["Plant State"])]
    d["group"] = d.Technology.map(GROUP).fillna("Other")
    d = d[d.region.notna()]
    out = {}
    for (r, g, y), x in d.groupby(["region", "group", "y"]):
        tot = x.mw.sum()
        if tot > 0:
            out.setdefault(r, {}).setdefault(g, {})[str(int(y))] = round(float(x.mw[x.m >= 9].sum() / tot), 4)
    return out


if __name__ == "__main__":
    p = os.path.join(os.path.dirname(__file__), "fleet_targets.json")
    f = json.load(open(p))
    f["retire_after_peak_share"] = run(sys.argv[1])
    f["meta"]["retire_after_peak_share"] = ("share of each region x group x year's announced retirement MW with "
                                            "retirement month >= 9 (EIA-860M Sep 2026); those units count at that "
                                            "year's summer peak")
    json.dump(f, open(p, "w"), indent=1)
    for r, v in f["retire_after_peak_share"].items():
        print(r, {g: {y: s for y, s in yy.items() if s > 0 and int(y) <= 2031} for g, yy in v.items() if g in ("Coal", "Gas ST", "Gas CT", "Gas CC")})
