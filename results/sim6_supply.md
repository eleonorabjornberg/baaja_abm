# Simulation 6: electricity supply and resource adequacy

Supply = existing fleet (EIA-860, end-2025) minus retirements plus what the model's queue brings online, by LBNL region. Outside PJM, on-peak accredited capacity ("firm" below), peak demand and the reference margin level (RML, the reserve margin a region plans to) follow NERC's 2025 Long-Term Reliability Assessment (the 2026 assessment is due 27 Jan 2027); wind, solar and batteries count at an on-peak share that falls over time (central: halfway between NERC's 2025 national values and PJM's 2041/42 ratings; MISO solar to 0.25). MISO's peak and margin follow the 2026 OMS-MISO survey, moved to direct-LOL accreditation from 2028 (FERC-approved, ER24-1638) on both sides of the margin. PJM is on PJM's own accredited basis: every resource at its 2026 ELCC class rating for that delivery year, demand response as supply, against the forecast pool requirement times the 50/50 summer peak of PJM's January 2026 load forecast. PJM's firm MW and shortfall are therefore accredited (UCAP) MW, about 0.7 of installed-basis MW for an average resource. Until this version PJM mixed NERC's installed reserve margin with national on-peak shares, which counted solar about four times what PJM credits it. Five coal and gas-steam units held open by DOE section 202(c) orders (3.3 GW) run to summer 2028 (range 2026-2030); retirements dated after the summer peak count that summer. This simpler model has no feedback from scarcity to building, so surpluses in some regions are not self-correcting and shortfalls are not filled by new entry; the grid-agent model (Sim 7) adds an entry response. The model is summer-only: PJM's risk is now mostly winter (78-96% of expected unserved energy in PJM's 2029/30 study) and MISO's 2026 survey shows a smaller winter surplus than summer, which it cannot see.

## Current law: the United States

| peak year | peak demand GW | installed GW | renewable / gas / storage / coal+oil GW | firm GW (PJM accredited) | reserve margin % (excl. PJM) | regions below requirement (of 9) | shortfall GW | generation TWh |
|---|---|---|---|---|---|---|---|---|
| 2027 | 824 | 1322 | 430 / 510 / 79 / 191 | 962 | 20.7 [20.4, 21.0] | 1.9 | 7.3 [6.5, 8.0] | 4483 |
| 2030 | 898 | 1614 | 614 / 567 / 160 / 162 | 1066 | 27.0 [26.0, 28.0] | 2.9 | 16.0 [12.1, 19.4] | 4956 |
| 2035 | 984 | 1950 | 786 / 692 / 223 / 139 | 1198 | 35.7 [34.4, 37.1] | 3.2 | 40.0 [37.4, 42.7] | 5681 |
| 2041 | 1076 | 2247 | 896 / 824 / 293 / 123 | 1308 | 38.3 [36.7, 39.7] | 4.0 | 77.1 [74.2, 79.9] | 6319 |

## Current law: by region (reserve margin, % of peak demand; 5th-95th percentile across runs)

PJM's margin and requirement are on its accredited basis (accredited MW over the 50/50 peak, against the forecast pool requirement minus 1), so both are negative: PJM is short when its margin is below its requirement.

| region | RML 2035 % | reserve margin 2030 % | reserve margin 2035 % | reserve margin 2041 % | runs below RML in 2035 | median first year below RML | shortfall 2035 GW |
|---|---|---|---|---|---|---|---|
| CAISO | 18.0 | 21.8 [20.0, 23.5] | 8.9 [7.1, 10.6] | -8.2 [-10.2, -6.5] | 100% | 2032 | 6.5 [5.4, 7.9] |
| ERCOT | 13.8 | 51.6 [48.2, 54.5] | 82.4 [76.8, 86.9] | 95.9 [91.4, 100.7] | 0% | - | 0.0 [0.0, 0.0] |
| ISO-NE | 13.0 | 10.8 [8.1, 13.7] | 9.1 [5.9, 13.2] | 3.8 [-0.1, 8.4] | 93% | 2027 | 1.1 [0.0, 1.9] |
| MISO | 1.3 | -3.2 [-5.3, -0.9] | 6.3 [3.2, 9.4] | 12.2 [8.7, 15.9] | 1% | 2027 | 0.0 [0.0, 0.0] |
| NYISO | 15.0 | 22.1 [20.5, 24.5] | 15.8 [13.2, 19.6] | 6.0 [3.2, 8.9] | 31% | 2036 | 0.1 [0.0, 0.6] |
| PJM | -12.9 | -13.8 [-14.9, -12.6] | -27.8 [-28.9, -26.9] | -35.9 [-37.0, -35.0] | 100% | 2030 | 32.3 [30.3, 34.8] |
| SPP | 19.0 | 35.1 [30.8, 39.1] | 60.2 [54.0, 67.8] | 75.7 [67.6, 84.2] | 0% | - | 0.0 [0.0, 0.0] |
| Southeast | 15.0 | 33.3 [31.4, 35.2] | 42.3 [39.4, 44.5] | 49.0 [45.3, 52.2] | 0% | - | 0.0 [0.0, 0.0] |
| West | 12.8 | 37.8 [35.5, 40.2] | 40.1 [37.0, 43.0] | 36.0 [33.1, 39.0] | 0% | - | 0.0 [0.0, 0.0] |

## What BAAJA changes: the United States (difference from current law, paired)

| scenario | firm GW 2030 | firm GW 2035 | firm GW 2041 | shortfall GW 2035 | shortfall GW 2041 | regions below RML 2035 | TWh 2041 |
|---|---|---|---|---|---|---|---|
| BAAJA (data-sized provisions) | +1.3 [+0.7, +2.1] | +2.8 [+1.8, +3.9] | +4.3 [+3.2, +5.9] | -0.3 [-0.7, +0.0] | -0.3 [-0.7, -0.0] | -0.04 | +23 |
| BAAJA + Sec.2106 10% cut | +1.3 [+0.7, +2.1] | +6.3 [+4.8, +7.9] | +13.3 [+11.4, +16.1] | -1.6 [-2.3, -0.9] | -4.1 [-5.3, -3.2] | -0.17 | +62 |
| BAAJA + Sec.2106 high (25% cut) | +1.3 [+0.7, +2.1] | +13.0 [+10.9, +15.5] | +30.2 [+27.5, +33.9] | -4.0 [-5.1, -3.0] | -11.5 [-13.1, -10.1] | -0.55 | +132 |

## What BAAJA changes: by region in 2035 (mean difference from current law)

| region | BAAJA (data-sized provisions): firm GW / margin pts / shortfall GW (2035) | BAAJA + Sec.2106 10% cut: firm GW / margin pts / shortfall GW (2035) | BAAJA + Sec.2106 high (25% cut): firm GW / margin pts / shortfall GW (2035) |
|---|---|---|---|
| CAISO | +0.0 / +0.1 / -0.0 | +0.5 / +0.7 / -0.5 | +1.4 / +2.0 / -1.4 |
| ERCOT | +0.4 / +0.4 / +0.0 | +0.4 / +0.4 / +0.0 | +0.4 / +0.4 / +0.0 |
| ISO-NE | +0.1 / +0.2 / -0.0 | +0.3 / +1.1 / -0.3 | +0.8 / +3.0 / -0.7 |
| MISO | +0.3 / +0.2 / -0.0 | +2.3 / +1.5 / -0.0 | +6.0 / +4.0 / -0.0 |
| NYISO | +0.0 / +0.1 / -0.0 | +0.2 / +0.7 / -0.1 | +0.7 / +2.2 / -0.1 |
| PJM | +0.2 / +0.1 / -0.2 | +0.7 / +0.3 / -0.7 | +1.8 / +0.8 / -1.8 |
| SPP | +0.5 / +0.7 / +0.0 | +0.5 / +0.7 / +0.0 | +0.5 / +0.7 / +0.0 |
| Southeast | +0.9 / +0.4 / +0.0 | +0.9 / +0.4 / +0.0 | +0.9 / +0.4 / +0.0 |
| West | +0.5 / +0.4 / +0.0 | +0.5 / +0.4 / +0.0 | +0.5 / +0.4 / +0.0 |

## Sensitivity to the supply assumptions (each at its low and high end, others central; 2035)

| assumption | low / high | law: shortfall 2035 GW | law: regions below RML 2035 | data-sized BAAJA: shortfall change GW | + 10% Sec.2106: shortfall change GW | what it is |
|---|---|---|---|---|---|---|
| ret_hazard_old | 0.01 / 0.06 | 36 / 47 | 2.8 / 4.0 | -0.2 / -0.3 | -1.4 / -1.8 | annual retirement probability of coal, gas and oil units with no announced retirement once past the median age at retirement (coal 56, gas/oil 45 years) [A; ages D: EIA-860] |
| ret_announced | 0.9 / 1.0 | 39 / 40 | 3.2 / 3.2 | -0.3 / -0.3 | -1.6 / -1.6 | share of announced retirements (EIA-860/860M) that happen on schedule (ordinary slippage; DOE 202(c) orders are listed unit by unit, `doe202c_last`) |
| doe202c_last | 2026 / 2030 | 40 / 40 | 3.2 / 3.2 | -0.3 / -0.3 | -1.6 / -1.6 | last summer peak at which the five units held open by DOE 202(c) orders and counted as retiring in 2026 (Campbell, Schahfer, Culley: MISO; Eddystone 3-4: PJM; Craig 1: West; 3.33 GW summer) are still running; 2026 = orders lapse (Michigan v. DOE vacated the first Campbell order, 11 Sep 2026), 2028 = renewed to the end of the term [A; units D: DOE, EIA-860M] |
| elcc_decline | 0.0 / 1.0 | 32 / 51 | 1.4 / 4.0 | -0.2 / -0.3 | -0.8 / -1.6 | how far on-peak shares of wind, solar and batteries fall by 2041 outside PJM: 0 = NERC 2025 national values throughout, 1 = PJM's 2041/42 ELCC class ratings, linear in time; MISO solar falls to 0.40 / 0.25 / 0.10 (its summer DLOL rating is 0.40) [A] |
| demand_growth_mult | 0.5 / 1.5 | 4 / 99 | 1.3 / 5.0 | -0.2 / -0.5 | -0.7 / -4.0 | multiplier on forecast demand growth from 2026 (NERC 2025 LTRA; PJM 2026 load forecast; MISO 2026 survey) [A] |
| pjm_fpr | 0.0 / 1.0 | 40 / 40 | 3.2 / 3.2 | -0.3 / -0.3 | -1.6 / -1.6 | PJM forecast pool requirement after 2036/37, where the 2026 RRS stops: 0 = held at 0.865, 0.5 = half the 2030-36 trend (0.846 in 2041), 1 = the full trend (0.828) [A; to 2036 D] |
| pjm_scale | 0.97 / 1.03 | 44 / 36 | 3.2 / 3.2 | -0.3 / -0.3 | -1.6 / -1.6 | PJM existing fleet x class ratings vs PJM's own accredited total (146.9 vs 146.6 GW, 2028/29) [A] |
| miso_tail_growth | 0.011 / 0.03 | 40 / 42 | 3.2 / 4.0 | -0.3 / -0.4 | -1.6 / -3.0 | MISO peak growth per year after 2031 (MISO 2026 long-term load forecast range) [A] |
| miso_dlol | 0 / 1 | 56 / 40 | 4.2 / 3.2 | -0.5 / -0.3 | -3.5 / -1.6 | MISO direct-LOL accreditation from PY 2028/29: 1 = existing x 0.94-0.95, additions at DLOL summer class ratings, with the DLOL reserve margin (3.6% falling to 1.2%); 0 = status quo on both sides. Never mixed [A; ratios D: 2026 OMS-MISO survey] |

## Checks against NERC

Existing fleet firm capacity in 2026 vs NERC's existing-certain resources; the ratio is applied to the existing fleet so that reserve margins are on NERC's basis. PJM: the fleet at PJM's DY2028/29 class ratings after announced retirements vs PJM's own accredited total for that year (no scale applied centrally). NERC's anticipated reserve margin counts only Tier 1 additions (signed contracts, under construction), so it falls faster than the model's after 2028; PJM's and MISO's NERC margins are on a different basis from the model's.

| region | fleet firm GW 2026 (unscaled) | NERC existing-certain + transfers GW | scale applied | reserve margin 2030: NERC anticipated / model | 2035: NERC / model |
|---|---|---|---|---|---|
| CAISO | 67.5 | 76.4 | 1.13 | 42.7 / 21.8 | 33.3 / 8.9 |
| ERCOT | 112.4 | 93.9 | 0.83 | 29.9 / 51.6 | 22.8 / 82.4 |
| ISO-NE | 32.5 | 27.6 | 0.85 | 23.6 / 10.8 | 16.9 / 9.1 |
| MISO | 161.1 | 126.3 | 0.78 | 4.3 / -3.2 | -1.9 / 6.3 |
| NYISO | 42.3 | 37.4 | 0.87 | 22.5 / 22.1 | 15.4 / 15.8 |
| PJM | 149.9 | 146.6 | 1.00 | 13.9 / -13.8 | -0.3 / -27.8 |
| SPP | 67.3 | 71.5 | 1.06 | 22.6 / 35.1 | 16.0 / 60.2 |
| Southeast | 244.2 | 232.4 | 0.95 | 24.8 / 33.3 | 18.0 / 42.3 |
| West | 157.4 | 123.2 | 0.77 | 25.5 / 37.8 | 7.3 / 40.1 |
