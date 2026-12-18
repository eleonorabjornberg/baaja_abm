# Simulation 6: electricity supply and resource adequacy (regime "2025")

Supply = existing fleet (EIA-860, end-2025) minus retirements plus what the model's queue brings online, by LBNL region. On-peak accredited capacity ("firm" below), peak demand and the reference margin level (RML, the reserve margin a region plans to) follow NERC's 2025 Long-Term Reliability Assessment. Wind, solar and batteries count at an on-peak share that falls over time (central: halfway between NERC's 2025 national values and PJM's 2041/42 ratings), except in PJM, whose reference margin is an installed-capacity margin that already rises as accreditation falls. This simpler model has no feedback from scarcity to building, so surpluses in some regions are not self-correcting and shortfalls are not filled by new entry; the grid-agent model (Sim 7) adds an entry response.

## Current law: the United States

| peak year | peak demand GW (NERC) | installed GW | renewable / gas / storage / coal+oil GW | firm GW | reserve margin % | regions below RML (of 9) | shortfall GW | generation TWh |
|---|---|---|---|---|---|---|---|---|
| 2027 | 820 | 1311 | 429 / 509 / 80 / 183 | 985 | 20.1 [19.8, 20.3] | 1.9 | 9.3 [8.5, 10.1] | 4436 |
| 2030 | 883 | 1639 | 652 / 558 / 159 / 159 | 1109 | 25.6 [24.8, 26.5] | 2.6 | 21.8 [18.2, 25.7] | 5023 |
| 2035 | 952 | 1961 | 848 / 655 / 210 / 139 | 1221 | 28.3 [27.2, 29.3] | 2.9 | 59.4 [55.2, 63.0] | 5732 |
| 2041 | 1044 | 2243 | 978 / 764 / 268 / 123 | 1312 | 25.6 [24.7, 26.7] | 3.9 | 111.7 [107.5, 115.1] | 6357 |

## Current law: by region (reserve margin, % of peak demand; 5th-95th percentile across runs)

| region | RML 2035 % | reserve margin 2030 % | reserve margin 2035 % | reserve margin 2041 % | runs below RML in 2035 | median first year below RML | shortfall 2035 GW |
|---|---|---|---|---|---|---|---|
| CAISO | 18.0 | 22.7 [20.9, 24.5] | 10.9 [8.3, 13.2] | -5.7 [-7.9, -3.8] | 100% | 2032 | 5.1 [3.5, 7.0] |
| ERCOT | 13.8 | 49.8 [46.1, 53.2] | 72.6 [67.7, 77.6] | 81.6 [76.3, 86.5] | 0% | - | 0.0 [0.0, 0.0] |
| ISO-NE | 13.0 | 12.5 [8.9, 16.3] | 9.4 [5.2, 14.0] | 3.3 [-0.8, 7.7] | 91% | 2027 | 1.0 [0.0, 2.1] |
| MISO | 8.9 | 5.4 [3.5, 7.7] | 15.7 [13.0, 18.5] | 23.8 [20.3, 27.1] | 0% | 2027 | 0.0 [0.0, 0.0] |
| NYISO | 15.0 | 23.6 [20.6, 26.4] | 20.1 [16.3, 23.0] | 12.8 [9.9, 15.9] | 0% | 2040 | 0.0 [0.0, 0.0] |
| PJM | 35.1 | 16.3 [15.0, 17.6] | 8.3 [6.8, 9.9] | -2.8 [-4.2, -1.3] | 100% | 2028 | 53.3 [50.2, 56.5] |
| SPP | 19.0 | 31.3 [27.0, 35.2] | 41.3 [34.9, 46.0] | 43.4 [36.1, 51.4] | 0% | - | 0.0 [0.0, 0.0] |
| Southeast | 15.0 | 30.7 [28.8, 32.6] | 33.9 [30.9, 36.5] | 35.7 [32.7, 38.9] | 0% | - | 0.0 [0.0, 0.0] |
| West | 12.8 | 38.5 [36.5, 40.6] | 41.8 [38.9, 45.0] | 38.4 [34.8, 41.4] | 0% | - | 0.0 [0.0, 0.0] |

## What BAAJA changes: the United States (difference from current law, paired)

| scenario | firm GW 2030 | firm GW 2035 | firm GW 2041 | shortfall GW 2035 | shortfall GW 2041 | regions below RML 2035 | TWh 2041 |
|---|---|---|---|---|---|---|---|
| BAAJA (data-sized provisions) | +0.5 [+0.2, +1.1] | +2.4 [+1.4, +3.4] | +4.4 [+3.3, +5.5] | -0.5 [-0.9, -0.1] | -1.0 [-1.6, -0.6] | -0.02 | +18 |
| BAAJA + Sec.2106 10% cut | +0.5 [+0.2, +1.1] | +7.2 [+5.6, +8.7] | +16.5 [+14.0, +18.6] | -2.3 [-3.1, -1.6] | -6.6 [-7.8, -5.2] | -0.08 | +69 |
| BAAJA + Sec.2106 ceiling (42% cut) | +0.5 [+0.2, +1.1] | +31.4 [+28.4, +34.0] | +75.8 [+70.9, +81.2] | -11.8 [-13.8, -10.0] | -32.5 [-35.3, -29.6] | -0.68 | +321 |

## What BAAJA changes: by region in 2035 (mean difference from current law)

| region | BAAJA (data-sized provisions): firm GW / margin pts / shortfall GW (2035) | BAAJA + Sec.2106 10% cut: firm GW / margin pts / shortfall GW (2035) | BAAJA + Sec.2106 ceiling (42% cut): firm GW / margin pts / shortfall GW (2035) |
|---|---|---|---|
| CAISO | +0.1 / +0.2 / -0.1 | +0.6 / +0.8 / -0.6 | +2.9 / +4.0 / -2.9 |
| ERCOT | +0.4 / +0.4 / +0.0 | +0.4 / +0.4 / +0.0 | +0.4 / +0.4 / +0.0 |
| ISO-NE | +0.1 / +0.3 / -0.1 | +0.3 / +1.0 / -0.2 | +1.5 / +5.5 / -0.9 |
| MISO | +0.3 / +0.2 / +0.0 | +1.8 / +1.4 / +0.0 | +9.5 / +7.0 / +0.0 |
| NYISO | +0.1 / +0.3 / +0.0 | +0.4 / +1.2 / +0.0 | +2.1 / +6.2 / +0.0 |
| PJM | +0.3 / +0.1 / -0.3 | +1.5 / +0.7 / -1.5 | +8.0 / +4.0 / -8.0 |
| SPP | +0.2 / +0.3 / +0.0 | +1.2 / +1.8 / +0.0 | +6.1 / +9.2 / +0.0 |
| Southeast | +0.5 / +0.2 / +0.0 | +0.5 / +0.2 / +0.0 | +0.5 / +0.2 / +0.0 |
| West | +0.6 / +0.5 / +0.0 | +0.6 / +0.5 / +0.0 | +0.6 / +0.5 / +0.0 |

## Sensitivity to the supply assumptions (each at its low and high end, others central; 2035)

| assumption | low / high | law: shortfall 2035 GW | law: regions below RML 2035 | data-sized BAAJA: shortfall change GW | + 10% Sec.2106: shortfall change GW | what it is |
|---|---|---|---|---|---|---|
| ret_hazard_old | 0.01 / 0.06 | 55 / 66 | 2.6 / 3.6 | -0.4 / -0.5 | -2.2 / -2.5 | annual retirement probability of coal, gas and oil units with no announced retirement once past the median age at retirement (coal 56, gas/oil 45 years) [A; ages D: EIA-860] |
| ret_announced | 0.6 / 1.0 | 54 / 59 | 2.9 / 2.9 | -0.5 / -0.5 | -2.3 / -2.3 | share of announced retirements (EIA-860/860M) that happen on schedule; low = delays such as the 2025 DOE 202(c) orders keeping coal units open |
| elcc_decline | 0.0 / 1.0 | 54 / 70 | 1.3 / 3.8 | -0.3 / -0.5 | -1.6 / -2.6 | how far on-peak shares of wind, solar and batteries fall by 2041: 0 = NERC 2025 national values throughout, 1 = PJM's 2041/42 preliminary ELCC class ratings, linear in time (not in PJM, whose installed reserve margin already rises with the mix) |
| demand_growth_mult | 0.5 / 1.5 | 18 / 113 | 1.3 / 4.0 | -0.3 / -0.7 | -1.5 / -3.3 | multiplier on NERC's forecast growth in net internal demand (2026-35 path, extended to 2041 at the 2030-35 rate) |

## Checks against NERC

Existing fleet firm capacity in 2026 vs NERC's existing-certain resources; the ratio is applied to the existing fleet so that reserve margins are on NERC's basis. NERC's anticipated reserve margin counts only Tier 1 additions (signed contracts, under construction), so it falls faster than the model's after 2028.

| region | fleet firm GW 2026 (unscaled) | NERC existing-certain + transfers GW | scale applied | reserve margin 2030: NERC anticipated / model | 2035: NERC / model |
|---|---|---|---|---|---|
| CAISO | 67.5 | 76.4 | 1.13 | 42.7 / 22.7 | 33.3 / 10.9 |
| ERCOT | 112.4 | 93.9 | 0.83 | 29.9 / 49.8 | 22.8 / 72.6 |
| ISO-NE | 32.5 | 27.6 | 0.85 | 23.6 / 12.5 | 16.9 / 9.4 |
| MISO | 161.1 | 126.3 | 0.78 | 4.3 / 5.4 | -1.9 / 15.7 |
| NYISO | 42.3 | 37.4 | 0.87 | 22.5 / 23.6 | 15.4 / 20.1 |
| PJM | 196.7 | 189.7 | 0.96 | 13.9 / 16.3 | -0.3 / 8.3 |
| SPP | 67.3 | 71.5 | 1.06 | 22.6 / 31.3 | 16.0 / 41.3 |
| Southeast | 244.2 | 232.4 | 0.95 | 24.8 / 30.7 | 18.0 / 33.9 |
| West | 157.4 | 123.2 | 0.77 | 25.5 / 38.5 | 7.3 / 41.8 |
