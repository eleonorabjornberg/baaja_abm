# Simulation 6: electricity supply and resource adequacy

Supply = existing fleet (EIA-860, end-2025) minus retirements plus what the model's queue brings online, by LBNL region. On-peak accredited capacity ("firm" below), peak demand and the reference margin level (RML, the reserve margin a region plans to) follow NERC's 2025 Long-Term Reliability Assessment. Wind, solar and batteries count at an on-peak share that falls over time (central: halfway between NERC's 2025 national values and PJM's 2041/42 ratings), except in PJM, whose reference margin is an installed-capacity margin that already rises as accreditation falls. This simpler model has no feedback from scarcity to building, so surpluses in some regions are not self-correcting and shortfalls are not filled by new entry; the grid-agent model (Sim 7) adds an entry response.

## Current law: the United States

| peak year | peak demand GW (NERC) | installed GW | renewable / gas / storage / coal+oil GW | firm GW | reserve margin % | regions below RML (of 9) | shortfall GW | generation TWh |
|---|---|---|---|---|---|---|---|---|
| 2027 | 820 | 1311 | 429 / 509 / 80 / 183 | 985 | 20.1 [19.8, 20.4] | 2.0 | 9.4 [8.6, 10.2] | 4437 |
| 2030 | 883 | 1633 | 652 / 549 / 162 / 159 | 1103 | 24.9 [24.3, 25.6] | 2.6 | 23.8 [21.2, 26.8] | 4992 |
| 2035 | 952 | 1952 | 875 / 593 / 235 / 139 | 1187 | 24.7 [23.7, 25.6] | 3.4 | 58.8 [55.2, 62.1] | 5573 |
| 2041 | 1044 | 2241 | 1052 / 637 / 319 / 123 | 1241 | 18.8 [17.8, 19.8] | 3.6 | 106.3 [102.2, 110.9] | 6060 |

## Current law: by region (reserve margin, % of peak demand; 5th-95th percentile across runs)

| region | RML 2035 % | reserve margin 2030 % | reserve margin 2035 % | reserve margin 2041 % | runs below RML in 2035 | median first year below RML | shortfall 2035 GW |
|---|---|---|---|---|---|---|---|
| CAISO | 18.0 | 22.7 [20.9, 24.7] | 11.6 [9.9, 13.8] | -4.6 [-6.3, -2.2] | 100% | 2033 | 4.6 [3.1, 5.9] |
| ERCOT | 13.8 | 48.9 [44.9, 52.8] | 65.7 [61.3, 69.6] | 66.8 [62.7, 71.4] | 0% | - | 0.0 [0.0, 0.0] |
| ISO-NE | 13.0 | 12.7 [9.7, 15.7] | 11.7 [8.3, 15.0] | 7.2 [3.4, 11.4] | 70% | 2027 | 0.5 [0.0, 1.3] |
| MISO | 8.9 | 4.1 [2.5, 5.8] | 8.4 [6.4, 10.7] | 9.2 [6.3, 11.6] | 66% | 2027 | 1.1 [0.0, 3.4] |
| NYISO | 15.0 | 24.1 [21.4, 27.2] | 23.4 [19.8, 26.4] | 18.0 [14.9, 21.1] | 0% | - | 0.0 [0.0, 0.0] |
| PJM | 35.1 | 16.0 [14.6, 17.5] | 8.7 [7.2, 10.4] | -1.3 [-3.0, 0.2] | 100% | 2028 | 52.6 [49.3, 55.6] |
| SPP | 19.0 | 29.6 [25.5, 33.3] | 30.3 [25.7, 34.8] | 22.9 [17.5, 28.3] | 0% | - | 0.0 [0.0, 0.0] |
| Southeast | 15.0 | 29.8 [28.3, 31.7] | 28.6 [26.9, 31.1] | 25.1 [23.2, 27.8] | 0% | - | 0.0 [0.0, 0.0] |
| West | 12.8 | 37.9 [35.8, 40.3] | 39.8 [37.4, 42.5] | 34.1 [31.7, 36.4] | 0% | - | 0.0 [0.0, 0.0] |

## What BAAJA changes: the United States (difference from current law, paired)

| scenario | firm GW 2030 | firm GW 2035 | firm GW 2041 | shortfall GW 2035 | shortfall GW 2041 | regions below RML 2035 | TWh 2041 |
|---|---|---|---|---|---|---|---|
| BAAJA (data-sized provisions) | +0.4 [+0.1, +0.7] | +2.4 [+1.7, +3.1] | +4.3 [+3.5, +5.2] | -0.7 [-1.2, -0.4] | -1.3 [-2.0, -0.8] | -0.08 | +18 |
| BAAJA + Sec.2106 10% cut | +0.4 [+0.1, +0.7] | +6.9 [+5.5, +8.2] | +16.4 [+14.3, +18.7] | -3.4 [-4.6, -2.3] | -8.5 [-10.8, -6.8] | -0.55 | +72 |
| BAAJA + Sec.2106 ceiling (42% cut) | +0.4 [+0.1, +0.7] | +31.4 [+29.3, +34.0] | +79.1 [+75.8, +83.1] | -14.9 [-18.4, -12.2] | -39.9 [-43.9, -36.8] | -1.49 | +341 |

## What BAAJA changes: by region in 2035 (mean difference from current law)

| region | BAAJA (data-sized provisions): firm GW / margin pts / shortfall GW (2035) | BAAJA + Sec.2106 10% cut: firm GW / margin pts / shortfall GW (2035) | BAAJA + Sec.2106 ceiling (42% cut): firm GW / margin pts / shortfall GW (2035) |
|---|---|---|---|
| CAISO | +0.2 / +0.2 / -0.2 | +0.7 / +1.0 / -0.7 | +3.7 / +5.1 / -3.5 |
| ERCOT | +0.4 / +0.5 / +0.0 | +0.4 / +0.5 / +0.0 | +0.4 / +0.5 / +0.0 |
| ISO-NE | +0.1 / +0.4 / -0.1 | +0.4 / +1.6 / -0.2 | +2.1 / +8.0 / -0.4 |
| MISO | +0.2 / +0.1 / -0.1 | +1.3 / +0.9 / -0.7 | +7.3 / +5.4 / -1.1 |
| NYISO | +0.2 / +0.5 / +0.0 | +0.7 / +2.0 / +0.0 | +3.4 / +10.1 / +0.0 |
| PJM | +0.3 / +0.2 / -0.3 | +1.8 / +0.9 / -1.8 | +9.8 / +4.9 / -9.8 |
| SPP | +0.1 / +0.1 / +0.0 | +0.7 / +1.1 / +0.0 | +3.9 / +6.0 / +0.0 |
| Southeast | +0.3 / +0.2 / +0.0 | +0.3 / +0.2 / +0.0 | +0.3 / +0.2 / +0.0 |
| West | +0.6 / +0.5 / +0.0 | +0.6 / +0.5 / +0.0 | +0.6 / +0.5 / +0.0 |

## Sensitivity to the supply assumptions (each at its low and high end, others central; 2035)

| assumption | low / high | law: shortfall 2035 GW | law: regions below RML 2035 | data-sized BAAJA: shortfall change GW | + 10% Sec.2106: shortfall change GW | what it is |
|---|---|---|---|---|---|---|
| ret_hazard_old | 0.01 / 0.06 | 53 / 67 | 2.5 / 4.1 | -0.6 / -0.8 | -2.8 / -4.1 | annual retirement probability of coal, gas and oil units with no announced retirement once past the median age at retirement (coal 56, gas/oil 45 years) [A; ages D: EIA-860] |
| ret_announced | 0.6 / 1.0 | 52 / 59 | 2.6 / 3.4 | -0.6 / -0.7 | -2.7 / -3.4 | share of announced retirements (EIA-860/860M) that happen on schedule; low = delays such as the 2025 DOE 202(c) orders keeping coal units open |
| elcc_decline | 0.0 / 1.0 | 53 / 78 | 1.0 / 4.1 | -0.4 / -0.7 | -1.8 / -3.8 | how far on-peak shares of wind, solar and batteries fall by 2041: 0 = NERC 2025 national values throughout, 1 = PJM's 2041/42 preliminary ELCC class ratings, linear in time (not in PJM, whose installed reserve margin already rises with the mix) |
| demand_growth_mult | 0.5 / 1.5 | 18 / 121 | 1.0 / 4.5 | -0.4 / -0.8 | -1.8 / -4.4 | multiplier on NERC's forecast growth in net internal demand (2026-35 path, extended to 2041 at the 2030-35 rate) |

## Checks against NERC

Existing fleet firm capacity in 2026 vs NERC's existing-certain resources; the ratio is applied to the existing fleet so that reserve margins are on NERC's basis. NERC's anticipated reserve margin counts only Tier 1 additions (signed contracts, under construction), so it falls faster than the model's after 2028.

| region | fleet firm GW 2026 (unscaled) | NERC existing-certain + transfers GW | scale applied | reserve margin 2030: NERC anticipated / model | 2035: NERC / model |
|---|---|---|---|---|---|
| CAISO | 67.5 | 76.4 | 1.13 | 42.7 / 22.7 | 33.3 / 11.6 |
| ERCOT | 112.4 | 93.9 | 0.83 | 29.9 / 48.9 | 22.8 / 65.7 |
| ISO-NE | 32.5 | 27.6 | 0.85 | 23.6 / 12.7 | 16.9 / 11.7 |
| MISO | 161.1 | 126.3 | 0.78 | 4.3 / 4.1 | -1.9 / 8.4 |
| NYISO | 42.3 | 37.4 | 0.87 | 22.5 / 24.1 | 15.4 / 23.4 |
| PJM | 196.7 | 189.7 | 0.96 | 13.9 / 16.0 | -0.3 / 8.7 |
| SPP | 67.3 | 71.5 | 1.06 | 22.6 / 29.6 | 16.0 / 30.3 |
| Southeast | 244.2 | 232.4 | 0.95 | 24.8 / 29.8 | 18.0 / 28.6 |
| West | 157.4 | 123.2 | 0.77 | 25.5 / 37.9 | 7.3 / 39.8 |
