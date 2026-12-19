"""EIA-860M gas: capacity planned for model years 1-2 (Nov 2026 - Oct 2028) and the in-window realisation of past
plans (gas planned in the December file of year Y for Y+1..Y+2, MW share operating by end Y+2 in the Dec 2025 file).
Usage: python data/extract_gas_window.py DIR  (DIR holds october_generator2026.xlsx and december_generatorYYYY.xlsx
for 2020-2025, from https://www.eia.gov/electricity/data/eia860m/). Writes keys into data/eia860m_targets.json."""
import json, os, sys
import pandas as pd

d = sys.argv[1]
gas = lambda df: df[df["Technology"].astype(str).str.contains("Natural Gas")]
key = lambda df: df["Plant ID"].astype(str) + "|" + df["Generator ID"].astype(str)
pl = gas(pd.read_excel(f"{d}/october_generator2026.xlsx", "Planned", header=2))
ym = pl["Planned Operation Year"] * 12 + pl["Planned Operation Month"]
win = float(pl["Nameplate Capacity (MW)"][(ym >= 2026 * 12 + 11) & (ym <= 2028 * 12 + 10)].astype(float).sum() / 1000)
op = gas(pd.read_excel(f"{d}/december_generator2025.xlsx", "Operating", header=2))
opk = dict(zip(key(op), op["Operating Year"] * 12 + op["Operating Month"]))
cohorts, P, R = {}, 0.0, 0.0
for y in (2020, 2021, 2022, 2023):
    p = gas(pd.read_excel(f"{d}/december_generator{y}.xlsx", "Planned", header=2))
    m = p["Planned Operation Year"] * 12 + p["Planned Operation Month"]
    w = p[(m > y * 12 + 12) & (m <= (y + 2) * 12 + 12)]
    mw = w["Nameplate Capacity (MW)"].astype(float)
    on = mw[[opk.get(k, 1e9) <= (y + 2) * 12 + 12 for k in key(w)]].sum()
    cohorts[str(y)] = dict(planned_GW=mw.sum() / 1000, online_GW=on / 1000); P += mw.sum(); R += on
f = os.path.join(os.path.dirname(__file__), "eia860m_targets.json")
t = json.load(open(f))
t["gas_window"] = dict(planned_GW_nov2026_oct2028=win, source="october_generator2026.xlsx",
                       realisation_in_2yr=R / P, cohorts=cohorts)
json.dump(t, open(f, "w"), indent=1)
print(json.dumps(t["gas_window"], indent=1))
