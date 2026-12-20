# Simulation 6: electricity supply and resource adequacy (regime "2021-25")

Supply = existing fleet (EIA-860, end-2025) minus retirements plus what the model's queue brings online, by LBNL region. Outside PJM, on-peak accredited capacity ("firm" below), peak demand and the reference margin level (RML, the reserve margin a region plans to) follow NERC's 2025 Long-Term Reliability Assessment (the 2026 assessment is due 27 Jan 2027); wind, solar and batteries count at an on-peak share that falls over time (central: halfway between NERC's 2025 national values and PJM's 2041/42 ratings; MISO solar to 0.25). MISO's peak and margin follow the 2026 OMS-MISO survey, moved to direct-LOL accreditation from 2028 (FERC-approved, ER24-1638) on both sides of the margin. PJM is on PJM's own accredited basis: every resource at its 2026 ELCC class rating for that delivery year, demand response as supply, against the forecast pool requirement times the 50/50 summer peak of PJM's January 2026 load forecast. PJM's firm MW and shortfall are therefore accredited (UCAP) MW, about 0.7 of installed-basis MW for an average resource. Until this version PJM mixed NERC's installed reserve margin with national on-peak shares, which counted solar about four times what PJM credits it. Five coal and gas-steam units held open by DOE section 202(c) orders (3.3 GW) run to summer 2028 (range 2026-2030); retirements dated after the summer peak count that summer. This simpler model has no feedback from scarcity to building, so surpluses in some regions are not self-correcting and shortfalls are not filled by new entry; the grid-agent model (Sim 7) adds an entry response. The model is summer-only: PJM's risk is now mostly winter (78-96% of expected unserved energy in PJM's 2029/30 study) and MISO's 2026 survey shows a smaller winter surplus than summer, which it cannot see.

## Current law: the United States

| peak year | peak demand GW | installed GW | renewable / gas / storage / coal+oil GW | firm GW (PJM accredited) | reserve margin % (excl. PJM) | regions below requirement (of 9) | shortfall GW | generation TWh |
|---|---|---|---|---|---|---|---|---|
| 2027 | 824 | 1326 | 429 / 515 / 79 / 191 | 966 | 21.2 [20.9, 21.6] | 1.8 | 6.8 [5.8, 7.6] | 4498 |
| 2030 | 898 | 1639 | 641 / 563 / 162 / 162 | 1069 | 27.1 [26.2, 28.0] | 2.7 | 13.4 [9.4, 16.7] | 5019 |
| 2035 | 984 | 2011 | 907 / 609 / 246 / 139 | 1158 | 30.6 [29.3, 31.8] | 3.3 | 43.0 [38.2, 47.0] | 5694 |
| 2041 | 1076 | 2381 | 1138 / 667 / 343 / 123 | 1230 | 29.1 [27.7, 30.5] | 4.6 | 78.2 [72.8, 83.9] | 6353 |

## Current law: by region (reserve margin, % of peak demand; 5th-95th percentile across runs)

PJM's margin and requirement are on its accredited basis (accredited MW over the 50/50 peak, against the forecast pool requirement minus 1), so both are negative: PJM is short when its margin is below its requirement.

| region | RML 2035 % | reserve margin 2030 % | reserve margin 2035 % | reserve margin 2041 % | runs below RML in 2035 | median first year below RML | shortfall 2035 GW |
|---|---|---|---|---|---|---|---|
| CAISO | 18.0 | 22.2 [20.5, 24.2] | 9.6 [7.5, 11.7] | -7.1 [-8.7, -5.1] | 100% | 2032 | 6.1 [4.6, 7.6] |
| ERCOT | 13.8 | 51.6 [47.9, 55.3] | 76.3 [71.7, 81.0] | 84.5 [79.2, 89.3] | 0% | - | 0.0 [0.0, 0.0] |
| ISO-NE | 13.0 | 12.0 [8.9, 15.3] | 13.8 [9.8, 17.8] | 11.2 [7.5, 16.1] | 35% | 2027 | 0.2 [0.0, 0.9] |
| MISO | 1.3 | -2.8 [-4.7, -0.9] | -1.8 [-4.3, 0.8] | -1.7 [-5.0, 1.5] | 97% | 2027 | 4.6 [0.7, 8.4] |
| NYISO | 15.0 | 22.9 [20.2, 25.6] | 19.7 [16.3, 22.5] | 12.7 [9.4, 16.0] | 1% | 2040 | 0.0 [0.0, 0.0] |
| PJM | -12.9 | -12.9 [-14.2, -11.3] | -27.7 [-28.7, -26.4] | -36.5 [-37.4, -35.6] | 100% | 2030 | 32.2 [29.3, 34.4] |
| SPP | 19.0 | 33.5 [29.4, 37.5] | 44.8 [38.6, 49.9] | 48.3 [41.4, 53.9] | 0% | - | 0.0 [0.0, 0.0] |
| Southeast | 15.0 | 32.8 [31.1, 34.8] | 34.9 [32.7, 37.5] | 36.0 [33.4, 38.8] | 0% | - | 0.0 [0.0, 0.0] |
| West | 12.8 | 39.4 [37.1, 41.7] | 40.6 [38.3, 43.3] | 35.7 [33.2, 38.0] | 0% | - | 0.0 [0.0, 0.0] |

## What BAAJA changes: the United States (difference from current law, paired)

| scenario | firm GW 2030 | firm GW 2035 | firm GW 2041 | shortfall GW 2035 | shortfall GW 2041 | regions below RML 2035 | TWh 2041 |
|---|---|---|---|---|---|---|---|
| BAAJA (data-sized provisions) | +1.0 [+0.4, +1.7] | +1.8 [+1.0, +2.8] | +2.8 [+1.7, +3.8] | -0.4 [-1.1, -0.0] | -0.7 [-1.3, -0.1] | -0.05 | +21 |
| BAAJA + Sec.2106 10% cut | +1.0 [+0.4, +1.7] | +5.0 [+3.7, +6.6] | +11.7 [+9.9, +13.3] | -2.8 [-3.9, -1.8] | -7.8 [-9.9, -4.7] | -0.23 | +72 |
| BAAJA + Sec.2106 high (25% cut) | +1.0 [+0.4, +1.7] | +11.6 [+10.0, +13.5] | +29.4 [+27.4, +31.8] | -7.2 [-9.2, -4.2] | -15.2 [-20.7, -10.9] | -0.76 | +172 |

## What BAAJA changes: by region in 2035 (mean difference from current law)

| region | BAAJA (data-sized provisions): firm GW / margin pts / shortfall GW (2035) | BAAJA + Sec.2106 10% cut: firm GW / margin pts / shortfall GW (2035) | BAAJA + Sec.2106 high (25% cut): firm GW / margin pts / shortfall GW (2035) |
|---|---|---|---|
| CAISO | +0.0 / +0.0 / -0.0 | +0.6 / +0.8 / -0.6 | +1.7 / +2.3 / -1.7 |
| ERCOT | +0.2 / +0.3 / +0.0 | +0.2 / +0.3 / +0.0 | +0.2 / +0.3 / +0.0 |
| ISO-NE | +0.1 / +0.2 / -0.0 | +0.4 / +1.6 / -0.1 | +1.2 / +4.5 / -0.2 |
| MISO | +0.1 / +0.1 / -0.1 | +1.5 / +1.0 / -1.4 | +4.2 / +2.8 / -3.4 |
| NYISO | +0.1 / +0.3 / +0.0 | +0.5 / +1.4 / -0.0 | +1.3 / +4.0 / -0.0 |
| PJM | +0.2 / +0.1 / -0.2 | +0.8 / +0.3 / -0.8 | +1.9 / +0.9 / -1.9 |
| SPP | +0.2 / +0.4 / +0.0 | +0.2 / +0.4 / +0.0 | +0.2 / +0.4 / +0.0 |
| Southeast | +0.4 / +0.2 / +0.0 | +0.4 / +0.2 / +0.0 | +0.4 / +0.2 / +0.0 |
| West | +0.4 / +0.3 / +0.0 | +0.4 / +0.3 / +0.0 | +0.4 / +0.3 / +0.0 |

## Sensitivity to the supply assumptions (each at its low and high end, others central; 2035)

| assumption | low / high | law: shortfall 2035 GW | law: regions below RML 2035 | data-sized BAAJA: shortfall change GW | + 10% Sec.2106: shortfall change GW | what it is |
|---|---|---|---|---|---|---|
| ret_hazard_old | 0.01 / 0.06 | 37 / 51 | 3.0 / 4.6 | -0.4 / -0.5 | -2.5 / -3.4 | annual retirement probability of coal, gas and oil units with no announced retirement once past the median age at retirement (coal 56, gas/oil 45 years) [A; ages D: EIA-860] |
| ret_announced | 0.9 / 1.0 | 40 / 43 | 3.2 / 3.3 | -0.4 / -0.4 | -2.7 / -2.8 | share of announced retirements (EIA-860/860M) that happen on schedule (ordinary slippage; DOE 202(c) orders are listed unit by unit, `doe202c_last`) |
| doe202c_last | 2026 / 2030 | 43 / 43 | 3.3 / 3.3 | -0.4 / -0.4 | -2.8 / -2.8 | last summer peak at which the five units held open by DOE 202(c) orders and counted as retiring in 2026 (Campbell, Schahfer, Culley: MISO; Eddystone 3-4: PJM; Craig 1: West; 3.33 GW summer) are still running; 2026 = orders lapse (Michigan v. DOE vacated the first Campbell order, 11 Sep 2026), 2028 = renewed to the end of the term [A; units D: DOE, EIA-860M] |
| elcc_decline | 0.0 / 1.0 | 35 / 55 | 1.9 / 4.5 | -0.3 / -0.5 | -2.0 / -3.2 | how far on-peak shares of wind, solar and batteries fall by 2041 outside PJM: 0 = NERC 2025 national values throughout, 1 = PJM's 2041/42 ELCC class ratings, linear in time; MISO solar falls to 0.40 / 0.25 / 0.10 (its summer DLOL rating is 0.40) [A] |
| demand_growth_mult | 0.5 / 1.5 | 4 / 108 | 1.0 / 4.5 | -0.2 / -0.5 | -0.7 / -3.4 | multiplier on forecast demand growth from 2026 (NERC 2025 LTRA; PJM 2026 load forecast; MISO 2026 survey) [A] |
| pjm_fpr | 0.0 / 1.0 | 43 / 43 | 3.3 / 3.3 | -0.4 / -0.4 | -2.8 / -2.8 | PJM forecast pool requirement after 2036/37, where the 2026 RRS stops: 0 = held at 0.865, 0.5 = half the 2030-36 trend (0.846 in 2041), 1 = the full trend (0.828) [A; to 2036 D] |
| pjm_scale | 0.97 / 1.03 | 47 / 39 | 3.3 / 3.3 | -0.4 / -0.4 | -2.8 / -2.8 | PJM existing fleet x class ratings vs PJM's own accredited total (146.9 vs 146.6 GW, 2028/29) [A] |
| miso_tail_growth | 0.011 / 0.03 | 41 / 53 | 3.2 / 3.4 | -0.4 / -0.4 | -2.4 / -2.9 | MISO peak growth per year after 2031 (MISO 2026 long-term load forecast range) [A] |
| miso_dlol | 0 / 1 | 64 / 43 | 3.4 / 3.3 | -0.4 / -0.4 | -2.7 / -2.8 | MISO direct-LOL accreditation from PY 2028/29: 1 = existing x 0.94-0.95, additions at DLOL summer class ratings, with the DLOL reserve margin (3.6% falling to 1.2%); 0 = status quo on both sides. Never mixed [A; ratios D: 2026 OMS-MISO survey] |

## Checks against NERC

Existing fleet firm capacity in 2026 vs NERC's existing-certain resources; the ratio is applied to the existing fleet so that reserve margins are on NERC's basis. PJM: the fleet at PJM's DY2028/29 class ratings after announced retirements vs PJM's own accredited total for that year (no scale applied centrally). NERC's anticipated reserve margin counts only Tier 1 additions (signed contracts, under construction), so it falls faster than the model's after 2028; PJM's and MISO's NERC margins are on a different basis from the model's.

| region | fleet firm GW 2026 (unscaled) | NERC existing-certain + transfers GW | scale applied | reserve margin 2030: NERC anticipated / model | 2035: NERC / model |
|---|---|---|---|---|---|
| CAISO | 67.5 | 76.4 | 1.13 | 42.7 / 22.2 | 33.3 / 9.6 |
| ERCOT | 112.4 | 93.9 | 0.83 | 29.9 / 51.6 | 22.8 / 76.3 |
| ISO-NE | 32.5 | 27.6 | 0.85 | 23.6 / 12.0 | 16.9 / 13.8 |
| MISO | 161.1 | 126.3 | 0.78 | 4.3 / -2.8 | -1.9 / -1.8 |
| NYISO | 42.3 | 37.4 | 0.87 | 22.5 / 22.9 | 15.4 / 19.7 |
| PJM | 149.9 | 146.6 | 1.00 | 13.9 / -12.9 | -0.3 / -27.7 |
| SPP | 67.3 | 71.5 | 1.06 | 22.6 / 33.5 | 16.0 / 44.8 |
| Southeast | 244.2 | 232.4 | 0.95 | 24.8 / 32.8 | 18.0 / 34.9 |
| West | 157.4 | 123.2 | 0.77 | 25.5 / 39.4 | 7.3 / 40.6 |
