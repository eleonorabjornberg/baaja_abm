# Simulation 7: grid access as an agent-based system

Interconnection is no longer a drawn study time. Each region's grid operator studies requests in clusters (ERCOT: one by one) at a throughput fitted to LBNL request-to-agreement times and adapting to the arrival rate; developers enter on the published wait and on their region's projected capacity shortfall, and leave at study results when the allocated network-upgrade cost exceeds their private value (both from LBNL cost data). Upgrade costs rise as capacity is signed and fall as transmission is built. Sec.2106 becomes published locations with a fixed fee and a single decision point in RTOs that change their process (drawn per RTO); Sec.2110 a throughput multiplier (0 by default: the bill does not size it); Sec.2109 extra hosting per transmission line built after the rule. Every scenario is paired with current law under the same agents. Numbers: mean [5th, 95th percentile] across 100 runs, GW online by Nov 2041.

## What the grid sections add (difference from current law, grid agents)

New capacity excludes relicensed hydro (existing plants kept in service), shown separately. 'BAAJA' draws each RTO's adoption of a new Sec.2106 process with probability 0.5, so its interval mostly reflects which RTOs adopt; the 'without Sec.2106' and 'adopted by every RTO' rows bound it. 'Without Sec.2106' keeps Sec.2109's extra hosting room and Titles I-II.

| scenario (grid agents) | renewable GW | gas GW | storage GW | new capacity GW | relicensed hydro GW (not new) | on-peak accredited GW 2035 | shortfall GW 2035 | shortfall GW 2041 |
|---|---|---|---|---|---|---|---|---|
| BAAJA | -4.8 [-14.4, +2.3] | +1.8 [-0.4, +5.2] | -4.0 [-11.1, +0.9] | -7.0 [-22.5, +4.3] | +0.7 [+0.4, +1.0] | +0.4 [-0.5, +1.1] | -0.0 [-0.8, +0.7] | +1.6 [-0.4, +4.3] |
| BAAJA without Sec.2106 | +1.7 [+0.8, +2.8] | +1.1 [+0.2, +2.0] | +0.6 [+0.2, +1.1] | +3.4 [+2.1, +4.7] | +0.7 [+0.4, +1.0] | +0.5 [+0.1, +0.8] | -0.1 [-0.5, +0.0] | -0.2 [-0.5, -0.0] |
| BAAJA without Sec.2109 hosting | -5.9 [-15.3, +1.2] | +0.9 [-1.1, +4.5] | -4.5 [-11.5, +0.2] | -9.4 [-24.3, +1.6] | +0.7 [+0.4, +1.0] | +0.2 [-0.7, +0.9] | +0.0 [-0.7, +0.8] | +1.7 [-0.2, +4.4] |
| Sec.2106 only | -6.5 [-15.7, +0.0] | +0.7 [-1.4, +4.2] | -4.6 [-11.6, +0.0] | -10.4 [-25.7, +0.0] | +0.0 [+0.0, +0.0] | -0.1 [-1.1, +0.6] | +0.1 [-0.6, +0.8] | +1.8 [+0.0, +4.6] |
| BAAJA, Sec.2106 adopted by every RTO | -12.7 [-15.6, -10.3] | +3.0 [+0.0, +6.2] | -9.7 [-11.6, -8.0] | -19.4 [-24.5, -14.5] | +0.7 [+0.4, +1.0] | +0.3 [-0.7, +1.3] | +0.0 [-0.8, +0.8] | +3.6 [+2.5, +4.7] |
| BAAJA + Sec.2110 throughput +25% | -0.2 [-11.3, +8.6] | +8.8 [+5.1, +12.5] | -0.9 [-8.6, +4.5] | +7.7 [-11.7, +23.3] | +0.7 [+0.4, +1.0] | +10.3 [+7.7, +12.6] | -1.3 [-4.1, +0.3] | +1.6 [-0.4, +4.3] |

## Timing: new capacity online, cumulative difference from current law

Sec.2106 and Sec.2110 apply from the rule month (ix_rule_month, central 40 months after enactment: an assumption; the statute gives FERC 18 months for the rule and providers 2 years to file), to requests made from then on; requests already in the queue keep the current process.

| year (to Nov) | current law: new GW online that year | BAAJA: cumulative GW vs current law | BAAJA without Sec.2106: cumulative GW vs current law | BAAJA, Sec.2106 adopted by every RTO: cumulative GW vs current law |
|---|---|---|---|---|
| 2028 | 89 | +0.1 [+0.0, +0.3] | +0.1 [+0.0, +0.3] | +0.1 [+0.0, +0.3] |
| 2030 | 90 | +1.0 [+0.3, +1.9] | +1.0 [+0.3, +1.9] | +1.0 [+0.3, +1.9] |
| 2032 | 64 | +0.6 [+0.1, +1.4] | +0.6 [+0.1, +1.4] | +0.6 [+0.1, +1.4] |
| 2033 | 58 | +0.6 [+0.1, +1.4] | +0.6 [+0.1, +1.4] | +0.6 [+0.0, +1.4] |
| 2035 | 50 | +0.3 [-1.4, +1.6] | +0.9 [+0.3, +1.7] | -0.4 [-1.8, +1.1] |
| 2038 | 47 | -2.9 [-10.9, +2.6] | +1.9 [+0.9, +2.9] | -8.6 [-12.5, -4.3] |
| 2041 | 45 | -7.0 [-22.5, +4.3] | +3.4 [+2.1, +4.7] | -19.4 [-24.5, -14.5] |

## Exogenous study times vs grid agents

Sims 1-6 draw each request's study time; here it comes out of the queue. The two current laws differ mainly through upgrade-cost growth with capacity signed (kappa: compare its low end, 0, in the sensitivity table) and through study results that remove projects whose upgrade costs exceed their value.

| grid model | current law new GW 2041 | BAAJA minus current law, new GW | renewable GW | gas GW | storage GW |
|---|---|---|---|---|---|
| exogenous study times (Sims 1-6) | 1087 [1069, 1106] | +6.4 [+4.5, +8.2] | +2.5 [+1.4, +3.8] | +3.5 [+2.2, +5.1] | +0.3 [+0.1, +0.6] |
| grid agents (this simulation) | 900 [882, 917] | -7.0 [-22.5, +4.3] | -4.8 [-14.4, +2.3] | +1.8 [-0.4, +5.2] | -4.0 [-11.1, +0.9] |

### Current law: capacity shortfall below reference margins

With grid agents, developers respond to their region's projected shortfall, so surpluses and shortfalls are no longer fixed by the request mix, but fewer projects get through the queue overall. Supply accounting as in Sim 6: PJM's firm MW and shortfall are on PJM's accredited (UCAP) basis.

| grid model | shortfall GW 2027 | shortfall GW 2035 | shortfall GW 2041 | regions below reference margin, 2035 |
|---|---|---|---|---|
| exogenous study times (Sims 1-6) | 7 [6, 8] | 40 [37, 43] | 77 [74, 80] | 3.3 [3.0, 4.0] |
| grid agents (this simulation) | 7 [7, 8] | 43 [40, 47] | 78 [75, 81] | 3.7 [3.0, 4.0] |

| region | reserve margin 2035: exogenous / agents | shortfall GW 2035: exogenous / agents |
|---|---|---|
| CAISO | 9% / 6% | 6.5 / 8.5 |
| ERCOT | 82% / 63% | 0.0 / 0.0 |
| ISO-NE | 9% / 7% | 1.0 / 1.5 |
| MISO | 6% / 1% | 0.0 / 1.3 |
| NYISO | 16% / 18% | 0.1 / 0.0 |
| PJM | -28% / -28% | 32.3 / 32.0 |
| SPP | 60% / 31% | 0.0 / 0.0 |
| Southeast | 42% / 33% | 0.0 / 0.0 |
| West | 40% / 30% | 0.0 / 0.0 |

## By region (requests made in the first five model years, Nov 2026 to Oct 2031; mean across runs)

| region | law: requests/yr | law: months to agreement | law: share signed | law: withdrawn at results | law: GW online 2041 | BAAJA: requests/yr | BAAJA: months | BAAJA: share signed | BAAJA: GW | 2106 everywhere: GW |
|---|---|---|---|---|---|---|---|---|---|---|
| CAISO | 95 | 38 | 0.13 | 0.21 | 32 | -1 | -0.4 | -0.005 | -0.8 | -1.8 |
| ERCOT | 385 | 26 | 0.20 | 0.62 | 198 | +0 | +0.0 | +0.000 | +0.2 | +0.2 |
| ISO-NE | 61 | 30 | 0.17 | 0.44 | 16 | -1 | -0.3 | -0.007 | -0.8 | -2.2 |
| MISO | 331 | 33 | 0.13 | 0.40 | 158 | -3 | -0.0 | -0.004 | -2.1 | -6.8 |
| NYISO | 119 | 30 | 0.11 | 0.41 | 23 | -1 | -0.3 | -0.006 | -1.5 | -3.5 |
| PJM | 229 | 30 | 0.16 | 0.47 | 100 | -2 | -0.4 | -0.005 | -3.0 | -6.4 |
| SPP | 13 | 26 | 0.64 | 0.21 | 47 | +0 | +0.0 | +0.000 | +0.2 | +0.2 |
| Southeast | 253 | 30 | 0.24 | 0.20 | 150 | +0 | +0.0 | +0.000 | +0.2 | +0.2 |
| West | 385 | 41 | 0.18 | 0.47 | 177 | +0 | -0.0 | +0.000 | +0.7 | +0.7 |

## Validation

### Grid operators: months from request to signed agreement, by request year (LBNL)

Fitted on 2010-19 cohorts; 2020-24 cohorts are a holdout. Error: mean squared log ratio of median months plus squared difference in the share signed by Dec 2025, by cohort. Regions without reliable agreement dates take the joint MISO+CAISO fit.

| region | operator | cluster months / mode | min study months | fit error 2010-19 | holdout error 2020-24 | fit cohorts: model/data median months | holdout cohorts: model/data |
|---|---|---|---|---|---|---|---|
| CAISO | own fit | 12/serial | 33 | 0.05 | 0.04 | 2010: 42/35; 2014: 45/42; 2017: 39/44; 2019: 43/35 | 2020: 38/44; 2021: 39/50 |
| ERCOT | own fit | 1/parallel | 27 | 0.09 | 0.07 | 2014: 26/31; 2017: 24/20; 2019: 26/20 | 2020: 23/21; 2021: 26/24; 2022: 22/21; 2023: 20/18; 2024: 15/15 |
| ISO-NE | pooled (MISO+CAISO) | 12/serial | 24 | 0.06 | 0.26 | 2014: 31/17; 2019: 48/33 | 2020: 59/31 |
| MISO | own fit | 12/serial | 15 | 0.05 | 0.08 | 2010: 25/21; 2014: 23/20; 2017: 36/33; 2019: 44/45 | 2020: 45/51; 2021: 45/48 |
| NYISO | pooled (MISO+CAISO) | 12/serial | 24 | 0.05 | 0.13 | 2017: 41/42; 2019: 57/40 | - |
| PJM | pooled (MISO+CAISO) | 12/serial | 24 | 0.29 | 0.24 | 2014: 27/36; 2017: 31/44; 2019: 35/26 | - |
| SPP | pooled (MISO+CAISO) | 12/serial | 24 | 0.70 | 0.56 |  | - |
| Southeast | pooled (MISO+CAISO) | 12/serial | 24 | 0.52 | 0.00 |  | - |
| West | pooled (MISO+CAISO) | 12/serial | 24 | 0.72 | 0.46 | 2010: 36/12; 2014: 31/12; 2017: 43/27; 2019: 50/27 | 2020: 49/22; 2021: 50/22 |

### Developers: share of requests withdrawn by months after request (2015-19 cohorts vs model requests of Nov 2026 to Oct 2031)

Withdrawal is fitted in the 2010-25 backcast, where model and data cohorts are the same requests (Phase 3; results/backcast.md): a first-year hazard, a later hazard and a hold after an adverse study result, by region, to LBNL's 12-, 36- and 60-month shares; 24 months is a check. This table shows the forward cohorts of the first five model years under current law next to the 2015-19 data for comparison only: the queue they face is different, so they need not match. In CAISO, ISO-NE and MISO the fitted hold reaches its 20-year bound: developers with an adverse result stay in the queue past 2025, and the data cannot tell a long hold from never withdrawing. Sec.2106(a)(3)'s single decision point and withdrawal penalties shorten the hold (lag_2106).

| region | withdrawn by 12 months: model / data | withdrawn by 24 months: model / data | withdrawn by 36 months: model / data | withdrawn by 60 months: model / data |
|---|---|---|---|---|
| CAISO | 0.58 / 0.58 | 0.62 / 0.60 | 0.66 / 0.65 | 0.71 / 0.69 |
| ERCOT | 0.10 / 0.10 | 0.17 / 0.17 | 0.25 / 0.24 | 0.40 / 0.35 |
| ISO-NE | 0.29 / 0.29 | 0.40 / 0.40 | 0.50 / 0.50 | 0.62 / 0.59 |
| MISO | 0.16 / 0.16 | 0.39 / 0.43 | 0.56 / 0.56 | 0.73 / 0.62 |
| NYISO | 0.40 / 0.39 | 0.50 / 0.52 | 0.59 / 0.59 | 0.70 / 0.69 |
| PJM | 0.30 / 0.30 | 0.37 / 0.42 | 0.47 / 0.48 | 0.60 / 0.59 |
| SPP | 0.13 / 0.14 | 0.16 / 0.23 | 0.24 / 0.27 | 0.34 / 0.58 |
| Southeast | 0.47 / 0.46 | 0.55 / 0.58 | 0.61 / 0.61 | 0.67 / 0.71 |
| West | 0.09 / 0.09 | 0.22 / 0.24 | 0.35 / 0.42 | 0.62 / 0.68 |

| region | background withdrawal hazard, %/month: first 12 months | after 12 months, to construction | mean hold after an adverse study result, months |
|---|---|---|---|
| CAISO | 7.01 | 0.78 | 240 |
| ERCOT | 0.83 | 0.55 | 99 |
| ISO-NE | 2.80 | 1.43 | 240 |
| MISO | 1.43 | 2.68 | 240 |
| NYISO | 4.18 | 1.46 | 206 |
| PJM | 2.94 | 0.83 | 97 |
| SPP | 1.21 | 0.14 | 14 |
| Southeast | 5.12 | 1.35 | 126 |
| West | 0.81 | 1.26 | 39 |

### Developers: value relative to LBNL's P(complete | cost) fit

One scale per technology and region, fitted so completion of new requests matches the regional LBNL targets. Values below 1 mean fewer requests complete than LBNL's cost-completion relation alone implies.

| technology | region | value scale (fitted to completion) |
|---|---|---|
| Gas | all (pooled) | 1.05 |
| Gas | ERCOT | 0.28 |
| Gas | MISO | 2.21 |
| Gas | SPP | 0.41 |
| Gas | Southeast | 148.37 |
| Gas | West | 2.70 |
| Geothermal | all (pooled) | 2.30 |
| Geothermal | West | 1.34 |
| Offshore wind | all (pooled) | 0.01 |
| Onshore wind | all (pooled) | 0.33 |
| Onshore wind | ERCOT | 0.11 |
| Onshore wind | MISO | 0.31 |
| Onshore wind | NYISO | 1.54 |
| Onshore wind | SPP | 0.14 |
| Onshore wind | West | 0.92 |
| Solar | CAISO | 0.33 |
| Solar | ERCOT | 0.06 |
| Solar | ISO-NE | 1.20 |
| Solar | MISO | 0.11 |
| Solar | NYISO | 0.23 |
| Solar | PJM | 0.06 |
| Solar | SPP | 0.01 |
| Solar | Southeast | 2.97 |
| Solar | West | 0.70 |
| Storage | CAISO | 0.16 |
| Storage | ERCOT | 0.01 |
| Storage | ISO-NE | 0.13 |
| Storage | MISO | 0.01 |
| Storage | NYISO | 0.04 |
| Storage | PJM | 0.01 |
| Storage | SPP | 0.01 |
| Storage | Southeast | 148.37 |
| Storage | West | 2.35 |

### Time from request to operation, completed projects

Known gap: in the agents model, waiting longer does not make a request more likely to withdraw (the background hazard is small and fitted to withdrawal timing), so completed projects are not selected for short waits as in the data and their median time to operation is longer than LBNL's. This lowers current-law GW by 2041 relative to the exogenous model; the bill's effect is a paired difference under the same agents.

| technology | LBNL median months request -> operation (completed) | exogenous grid (model) | grid agents (model) |
|---|---|---|---|
| Solar | 62 | 61 | 64 |
| Onshore wind | 52 | 50 | 66 |
| Gas | 37 | 38 | 49 |
| Storage | - | 41 | 63 |

### Developers: completion by allocated network-upgrade cost (ISO regions)

LBNL counts requests resolved by 2024 (completed vs withdrawn); the model counts every 2026-41 request that received a study result, so the level differs; the gradient is the check.

| allocated cost $/kW | model: share completing | LBNL: share completing (resolved requests) | LBNL n |
|---|---|---|---|
| 0-10 | 0.44 | 0.80 | 426 |
| 10-50 | 0.17 | 0.67 | 476 |
| 50-100 | 0.11 | 0.59 | 365 |
| 100-200 | 0.11 | 0.42 | 297 |
| 200-400 | 0.04 | 0.18 | 225 |
| 400+ | 0.01 | 0.07 | 306 |

## Sensitivity: grid assumptions at the low and high end of their ranges (20 paired runs each)

kappa's low end is 0 (upgrade cost does not rise with capacity signed): it shows how much of the gap between the agents' current law and the exogenous model comes from cost growth.

| assumption | low / high | BAAJA minus current law, new GW | current law new GW | what it is |
|---|---|---|---|---|
| entry_wait_elast (current law) | 0.0 / 1.0 | -3.8 / -3.2 | 873 / 956 | elasticity of new requests to the published wait for a study result |
| scarcity_beta (current law) | 0.0 / 3.0 | -3.0 / -4.6 | 901 / 897 | developer value and entry rise by exp(beta x change in the region's projected capacity shortfall as a share of peak demand, 4 years ahead) |
| kappa (current law) | 0.0 / 5.14 | -6.1 / +0.1 | 951 / 850 | growth of network-upgrade cost with capacity signed, per share of the regional fleet [D: LBNL cost data, 2018+ vs 2010-17 requests; central = median of MISO, SPP, PJM, high = PJM, low = 0; not ERCOT] |
| restudy_rho (current law) | 0.0 / 0.6 | -3.3 / -2.0 | 902 / 887 | re-study: cost change for remaining requests per unit withdrawn MW share above SPP's median (0.45), on top of SPP's request-level changes [D: SPP, slope of cluster cost ratio on withdrawn share through the origin, 0.11, s.e. about 0.8; zero not excluded] |
| restudy_scale (current law) | 0.5 / 1.5 | +1.5 / -7.0 | 858 / 932 | re-study: scale on the request-level log change in upgrade cost, drawn from SPP's changes from Phase 2 to the latest posting [D: data/spp_restudy.json, 325 requests; median -0.17, 10th and 90th percentiles -2.85 and +0.51] |
| restudy_months (current law) | 8 / 29 | -3.6 / -3.1 | 900 / 900 | months from the first complete study result to the agreement in cluster regions under the current process [D: SPP, Phase 2 to the latest restudy posting, censored, median of 8 clusters 16.8, high 28.7 (SPP's active-queue file gives no agreement dates); low 8 = Order No. 2023's pro forma 150-day cluster restudy plus 90-day facilities study] |
| q_min_law (current law) | 0.1 / 0.4 | -3.4 / -2.5 | 894 / 894 | Order No. 2023 readiness deposits and withdrawal penalties: share of would-be requests kept out (least likely to complete), FERC-jurisdictional providers, current law [J on F, R4: exits before the first study PJM Cycle 1 ~12-22%, MISO DPP-2023 ~50%, SPP 2024 >30%, CAISO C15 -53%, discounted for exits already counted as dated withdrawals] |
| screen_cpp_law (current law) | 0.25 / 0.4 | -3.1 / -3.1 | 900 / 900 | SPP's Consolidated Planning Process (current law from 1 Mar 2026): share of requests its non-refundable security and withdrawal forfeiture keep out, inclusive of q_min_law [J; same design as Sec.2106(a)(3), so the same central as screen_2106, but a separate current-law parameter so the bill's screen never reaches SPP] |
| tx_hosting_gw (current law) | 0.5 / 3.0 | -5.1 / -1.0 | 890 / 916 | GW of interconnection room added by one transmission project |
| adopt_corr_2106 (bill) | 0.3 / 0.95 | -5.4 / -2.2 | 900 / 900 | Sec.2106(d): probability that one FERC strictness draw decides adoption in every RTO at once (Order No. 2023 compliance outcomes were alike across RTOs) [D: all six first Order 2023 and Order 845 compliance orders were 'partially complies', p=0.031 under independence; posterior median 0.70-0.79, 5th pct 0.20-0.35; research note interconnection, Dec 2026]; 0 = independent per RTO (previous specification) |
| sdp_gap_2106 (bill) | 3.0 / 8.0 | -2.4 / -3.8 | 900 / 900 | Sec.2106 single decision point: months from the first study result to signing (s.228(a)(3)(C) total-cost step) [D: ERCOT median 4.2 after full study (n=95), ISO-NE ~5 from interim report, PJM TC1 3-5, MISO tariff 5.5-8.5, SPP CPP 2-6.5; was 4/6/8] |
| adopt_2106 (bill) | 0.0 / 1.0 | +3.4 / -19.3 | 900 / 900 | Sec.2106(d): probability that an RTO's process changes rather than being found compliant, drawn per RTO [A; check: under Order No. 2023 FERC accepted each of the five RTO filings only in part and required further filings, so outcomes were alike across RTOs; independence per RTO understates that] |
| planned_share_2106 (bill) | 0.25 / 0.9 | -3.4 / -2.6 | 900 / 900 | Sec.2106(a)(2): share of requests able to use a published location |
| screen_2106 (bill) | 0.25 / 0.5 | -2.8 / -7.2 | 900 / 900 | Sec.2106(a)(3): share of requests that non-refundable security and withdrawal penalties keep out, inclusive of current law's q_min_law (increment 0 / 0.05 / 0.25) [R4], those least likely to complete within their technology and region [A; check: LBNL 12-month withdrawal shares of 2015-19 requests in FERC RTOs run 0.14 (SPP) to 0.58 (CAISO), median about 0.3; Johnston, Liu and Yang find deposits deter mainly such quick leavers] |
| lag_2106 (bill) | 0.0 / 1.0 | -3.1 / -3.1 | 900 / 900 | Sec.2106(a)(3): months a developer holds its queue position after an adverse study result, relative to current law, with a single decision point and withdrawal penalties (0 = leaves at once) |
| fee_mult_2106 (bill) | 0.8 / 1.5 | -2.9 / -3.4 | 900 / 900 | Sec.2106(a)(2): fixed fee as a multiple of the region's expected (mean) upgrade cost, zero-cost requests included; 1 = the fee recovers expected upgrade cost |
| g_2110 (bill) | 0.0 / 0.25 | -3.1 / +11.5 | 900 / 900 | Sec.2110: study throughput gain (rulemaking with no target) |
| hosting_2109 (bill) | 0.0 / 0.3 | -5.6 / +1.7 | 900 / 900 | Sec.2109: extra hosting room per transmission project (advanced transmission technologies) |

### Current law with an entry screen

Sec.2106(a)(3)'s non-refundable security and withdrawal penalties are modelled as an entry screen: in an RTO that changes its process, the share screen_2106 (central 0.30, inclusive of current law's 0.25) of new requests least likely to complete, ranked within their technology and region, do not enter (requests that fail at any cost rank lowest, the rest by private value). Order 2023 already requires readiness deposits and withdrawal penalties, so current law screens out a share q_min_law (central 0.25) in both runs; the second row removes it, to show how much of Sec.2106's screening effect is already in place. The third row is the previous specification, an absolute threshold (enter only if the chance that upgrade cost comes in below value is at least 0.25). It was replaced after the recalibration because that chance is in units the calibration moves: where a fitted value scale sits at its lower bound, almost no request passes.

| entry screens | current law new GW | BAAJA minus current law | every RTO adopts Sec.2106 |
|---|---|---|---|
| current law 0.25 share screened (Order 2023); Sec.2106 0.3 (central) | 900 | -3.1 | -19.3 |
| no current-law screen; Sec.2106 0.3 | 887 | -2.5 | -14.2 |
| Sec.2106: absolute screen at 0.25 (previous specification) | 900 | -9.4 | -36.8 |

## Planned transmission under current law

MISO's LRTP Tranches 1 and 2.1 (data/planned_tx.json) add hosting room in both runs from July of their in-service years, converted to transmission project-equivalents at the average cost of a Tranche 1 project. They are a step above MISO's historical pace. SPP's 2025 ITP and PJM's 2025 RTEP (500 kV and above) are counted only in the second row, because upgrade-cost growth (kappa) is fitted to the cost of 2018 and later requests against 2010-17 requests, per GW reaching operation in 2014-21, which already includes recurring regional expansion. The third row leaves approved transmission out.

| approved transmission (both runs) | current law new GW | BAAJA minus current law | every RTO adopts Sec.2106 |
|---|---|---|---|
| MISO LRTP Tranches 1 and 2.1 (central) | 900 | -3.1 | -19.3 |
| with SPP's 2025 ITP and PJM's 2025 RTEP | 907 | -2.8 | -19.0 |
| left out | 885 | -4.4 | -20.6 |
