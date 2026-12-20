# Simulation 4: permit certainty across administrations

Current law starts inside a hostile term for wind and solar: the administration in office to January 2029 has held and slowed federal decisions on wind and solar since 2025 (the 2025 Interior memo requiring Secretary-level sign-off, DoD and FAA determinations delaying onshore wind, five offshore projects enjoined). The model applies this to January 2029 under current law: decisions due in the window are delayed, some held to its end, onshore wind's FAA/DoD clearance adds months, and permitted projects face a yearly halt hazard. After that, each change of administration hostile to a technology starts a new four-year term with the same hazard. Halt rates are per year and depend on the project's stage: a halt before construction is long and often fatal; one during construction is short and rarely fatal (2025: Revolution Wind and Empire Wind resumed within weeks). Offshore wind's rate is anchored on 2025's orders; others are ranges. Sec.1401 (no revoking or interfering with permits in effect) leaves a residual halt rate for its exceptions, by stage, set from the 2025-26 record (the share of that period's halts its exceptions would still allow): during construction (stop-work orders and suspensions) central 38%, range 5-100%; before construction (revocations, agency-requested remands) central 69%, range 38-100%. The range runs from a narrow reading of the exception for action 'taken pursuant to any applicable law or regulation' to its literal text. Sec.1402 (suits over unequal treatment of a project type) is modelled by its dates: a claim on an EA/EIS decision can be filed once it is more than 60 days past its FRA deadline and no earlier than 280 days after enactment (month 10, September 2027); a share 70% of held sponsors win (range 50%-90%) and the decision follows 4 months after filing (range 1-12; 2025-26 suits won relief in three weeks to three months). Sec.1403(b) (one-year clock on permits needing no EA or EIS, with court enforcement) scales those delays and holds to 80% of current law.

## Halted GW by political path, and what Sec.1401-1403 add (BAAJA with vs without them)

| political path | halted GW, law | BAAJA w/o 1401-1403 | BAAJA | 1401-1403 gain: Renewable (new) | 1401-1403 gain: Fossil (gas) | 1401-1403 gain: Storage |
|---|---|---|---|---|---|---|
| random (default) | 10.2 | 10.3 | 6.4 | +1.5 [+0.6, +2.8] | +0.0 [+0.0, +0.2] | +0.1 [+0.0, +0.3] |
| always hostile to renewables | 10.8 | 10.9 | 6.9 | +1.6 [+0.6, +2.9] | +0.0 [+0.0, +0.0] | +0.1 [+0.0, +0.3] |
| always hostile to fossil | 9.7 | 9.8 | 5.9 | +1.5 [+0.6, +2.7] | +0.1 [+0.0, +0.4] | +0.1 [+0.0, +0.3] |

## Same comparison if the 2021-25 request mix and tax credits had continued (regime "2021-25")

| scenario | renewable GW | gas GW | storage GW | renewable share of new TWh |
|---|---|---|---|---|
| Current law | 744 [730, 762] | 208 [196, 219] | 278 [268, 286] | 63.6% |
| BAAJA | +4.8 [+2.7, +7.4] | +1.7 [+0.9, +2.9] | +0.4 [+0.1, +0.8] | +0.00 pts |
| BAAJA without Sec.1401-1403 | +2.1 [+0.8, +3.6] | +1.7 [+0.9, +2.9] | +0.2 [+0.0, +0.5] | -0.10 pts |

## Projects halted and cancelled, by technology (random politics; law vs BAAJA)

| technology | halted, law | halted, BAAJA | cancelled (courts or halts) |
|---|---|---|---|
| Gas | 3.2 | 1.7 | 0.9 -> 0.5 |
| Offshore wind | 10.7 | 6.9 | 3.0 -> 2.3 |
| Onshore wind | 2.8 | 1.6 | 0.8 -> 0.6 |
| Solar | 3.3 | 1.7 | 1.2 -> 0.6 |
| Transmission | 1.6 | 0.7 | 0.6 -> 0.1 |

## Plant lifetimes (EIA-860 retired generators)

Plants built from 2026 do not reach retirement age before 2041, so lifetimes do not change the 2041 totals. The bill's operating-permit terms (NPDES 10 years, Sec.1203) matter for existing gas plants' renewals, which this model does not track.

| technology | median age at retirement | MW-weighted mean | GW retired since 2015 |
|---|---|---|---|
| Coal | 56 | 50 | 84.4 |
| Gas | 45 | 46 | 35.8 |
| Geothermal | 23 | 26 | 0.3 |
| Hydro | 86 | 64 | 0.8 |
| Onshore wind | 21 | 22 | 1.0 |
| Solar | 8 | 9 | 0.1 |
| Storage | 7 | 5 | 0.4 |

## Sensitivity (all provisions; other values central)

| assumption | low / high | renewable GW gain | gas GW gain | halted GW change | what it is |
|---|---|---|---|---|---|
| halt_mult_1401 | 0.38 / 1.0 | +2.8 / +2.3 | +3.5 / +3.5 | -5.4 / -2.4 | Sec.1401 before construction: residual halt rate (monthly hazard, not yearly probability) relative to current law [split by stage in the Dec 2026 review: was one multiplier, 0.1/0.35/1.0; earlier lowered from 0.5 (R1): 1401 blocks stop-work orders on fully permitted projects and (E) voids new actions against the five enjoined offshore projects; revocations may use exception (F) and agency-requested remands exception (A)]. The enacted text adds exception (F), action 'taken pursuant to any applicable law or regulation', which could cover stop-work orders like 2025's (issued under existing regulations); high = the exception swallows the rule, low = courts read it narrowly |
| halt_mult_1401_build | 0.05 / 1.0 | +2.6 / +2.5 | +3.5 / +3.5 | -5.8 / -1.2 | Sec.1401 during construction: residual stop-work rate relative to current law. 1401 bars interfering with permits in effect; exception (F) is a catch-all, but a stop-work order on a permitted project under construction is the core case the section targets; 1401(b)(4)(E) does not void the 2025 orders, it requires the same judge's leave for new action against an enjoined project [D on the 2025-26 record: of 8 construction-stage halts (Empire, Revolution, the five Dec 2025 585.417(b) suspensions, the Oct 2026 Revolution remand motion), the share exception (F) would still allow: 0 narrow, 0.38 central (express regulation satisfies F, agency bears its trigger), 1.0 broad (text of F with the (c) savings clause); research note halts_1401, Dec 2026; was 0.05/0.15/0.5] |
| win_1402 | 0.5 / 0.9 | +2.5 / +2.6 | +3.5 / +3.5 | -3.8 / -3.8 | BAAJA: share of EA/EIS decisions held or delayed by the administration whose sponsor wins a Sec.1402 claim (pattern of disparate treatment, delay >60 days past the FRA deadline) [J on D: courts enjoined all five Dec 2025 offshore suspensions, the 2026 DoD Clearinghouse freeze (Renewable Northwest v. Hegseth) and DOI's review rules for Renew Northeast members; 1402 adds a statistical-pattern burden and an 'intentional course of action' element, so not every claim wins] |
| lit_1402 | 1 / 12 | +2.6 / +2.4 | +3.5 / +3.5 | -3.8 / -3.8 | BAAJA: months from a Sec.1402 filing to injunctive relief (1402(c)(2)(A)(i): 'injunctive relief, as provided by applicable Federal law', so preliminary injunctions) [D: 2025-26 renewable suits won relief in 21-42 days (suspensions) to 3 months (Clearinghouse); high allows merits-stage relief] |
| admin_1403 | 0.5 / 1.0 | +4.2 / +1.5 | +3.5 / +3.5 | -3.8 / -3.8 | BAAJA: scale for permits needing no EA/EIS, including DoD/FAA 'determinations' (Sec.1403(a)(2)). The 1-year clock runs from the latest complete application; a court must decide within 120 days and order a decision within 60, so relief reaches only delays beyond about 18 months [J; R1 proposed 0.25-0.8] |
| halt_mult_off (current law) | 0.5 / 1.6 | +2.4 / +2.6 | +3.5 / +3.5 | -2.5 / -4.2 | multiplier on the yearly halt hazard for offshore wind (HALT_YR, central 0.5/yr; range 0.25-0.8) |
| halt_mult_other (current law) | 0.33 / 3.3 | +2.5 / +2.6 | +3.5 / +3.5 | -3.3 / -5.4 | multiplier on the yearly halt hazard for other technologies (onshore wind 0.01-0.10/yr; solar 0-0.03; zero events for solar and storage in 2025-26) |
| p_kill_pre (current law) | 0.3 / 0.8 | +2.5 / +2.6 | +3.5 / +3.5 | -3.8 / -3.8 | P(cancelled | approval revoked or remanded before construction) [F: Lava Ridge killed; 4 remanded approvals, none built] |
| halt_len_pre (current law) | 12 / 26 | +2.5 / +2.5 | +3.5 / +3.5 | -3.8 / -3.8 | months of delay from a revocation or agency remand of a permitted project not yet under construction [F: SouthCoast remand open 13+ months; J: outlasts the term] |
| admin_hold_mult (current law) | 0.45 / 1.5 | +2.5 / +2.6 | +3.5 / +3.5 | -3.9 / -3.8 | scale on the share of in-window federal decisions not made before Jan 2029 (ADMIN_HOLD: solar 0.35, onshore wind 0.7, offshore wind 1.0, storage 0.15) [J on F: about 3-4 BLM solar decisions in 2026 vs ~11 renewable approvals a year 2021-24; no BLM wind decisions since Jan 2025] |
| admin_faa_delay (current law) | 1 / 6 | +2.0 / +3.2 | +3.5 / +3.5 | -3.8 / -3.8 | months added for onshore wind (all projects) needing DoD/FAA radar sign-off before Jan 2029 [D: FAA OE/AAA turbine archive, 93,553 cases 2019-26: determinations fell from 615/month (2024) to 244 (Feb-Aug 2025) and 214 (Jun-Oct 2026), with catch-up between; cumulative displacement averages +1.1 months, about 12 for the ~quarter of projects needing DoD mitigation, so central 3; low 1 if the 6 Aug 2026 stay holds, high 6 for another 5-7-month freeze; research note deadlines_faa, Dec 2026; central was 6] [F: Siting Clearinghouse frozen 7 May 2026, stayed nationwide 6 Aug 2026 (Renewable Northwest v. Hegseth, D. Or.; central lowered from 9); ~400 queued, ~30 agreements/yr; 2012-25 mean 491 days] |

## Reading of Sec.1403(a)(2): FAA/DoD determinations (BAAJA minus current law, random politics)

| reading | gain: Renewable (new) | gain: Fossil (gas) | gain: Storage |
|---|---|---|---|
| BAAJA, Sec.1403 reaches FAA/DoD determinations (central) | +2.5 [+1.4, +3.8] | +3.5 [+2.2, +5.1] | +0.3 [+0.1, +0.6] |
| BAAJA, FAA/DoD determinations not 'necessary' (1403 does not reach the radar delay) | +1.6 [+0.7, +2.7] | +3.5 [+2.2, +5.1] | +0.3 [+0.1, +0.6] |
