# Simulation 4: permit certainty across administrations

Current law starts inside a hostile term for wind and solar: the administration in office to January 2029 has held and slowed federal decisions on wind and solar since 2025 (the 2025 Interior memo requiring Secretary-level sign-off, DoD and FAA determinations delaying onshore wind, five offshore projects enjoined). The model applies this to January 2029 under current law: decisions due in the window are delayed, some held to its end, onshore wind's FAA/DoD clearance adds months, and permitted projects face a yearly halt hazard. After that, each change of administration hostile to a technology starts a new four-year term with the same hazard. Halt rates are per year and depend on the project's stage: a halt before construction is long and often fatal; one during construction is short and rarely fatal (2025: Revolution Wind and Empire Wind resumed within weeks). Offshore wind's rate is anchored on 2025's orders; others are ranges. Sec.1401 (no revoking or interfering with permits in effect) leaves a residual halt rate for its exceptions, by stage: during construction (stop-work orders, the case the section targets) central 15%, range 5-50%; before construction (revocations, agency-requested remands) central 60%, range 30-100%, because the enacted text adds an exception for action 'taken pursuant to any applicable law or regulation'. Sec.1402 (suits over unequal treatment of a project type) and Sec.1403(b) (one-year clock on permits needing no EA or EIS, with court enforcement) shrink the administration's delays and holds (central to 95% and 80% of current law: Sec.1402 claims reach only delays more than 60 days past the deadlines, after a 280-day wait, so little relief lands before January 2029).

## Halted GW by political path, and what Sec.1401-1403 add (BAAJA with vs without them)

| political path | halted GW, law | BAAJA w/o 1401-1403 | BAAJA | 1401-1403 gain: Renewable (new) | 1401-1403 gain: Fossil (gas) | 1401-1403 gain: Storage |
|---|---|---|---|---|---|---|
| random (default) | 10.3 | 10.4 | 5.0 | +2.0 [+0.9, +3.2] | +0.0 [+0.0, +0.2] | +0.1 [+0.0, +0.3] |
| always hostile to renewables | 10.9 | 11.1 | 5.5 | +2.1 [+1.0, +3.4] | +0.0 [+0.0, +0.0] | +0.1 [+0.0, +0.3] |
| always hostile to fossil | 9.6 | 9.7 | 4.3 | +2.0 [+0.9, +3.1] | +0.1 [+0.0, +0.4] | +0.1 [+0.0, +0.3] |

## Same comparison if the 2021-25 request mix and tax credits had continued (regime "2021-25")

| scenario | renewable GW | gas GW | storage GW | renewable share of new TWh |
|---|---|---|---|---|
| Current law | 738 [723, 754] | 208 [196, 219] | 278 [268, 286] | 63.4% |
| BAAJA | +6.0 [+4.0, +8.5] | +1.9 [+0.9, +2.9] | +0.4 [+0.1, +0.8] | +0.04 pts |
| BAAJA without Sec.1401-1403 | +2.3 [+0.9, +4.0] | +1.9 [+0.9, +2.9] | +0.3 [+0.0, +0.6] | -0.11 pts |

## Projects halted and cancelled, by technology (random politics; law vs BAAJA)

| technology | halted, law | halted, BAAJA | cancelled (courts or halts) |
|---|---|---|---|
| Gas | 3.2 | 1.2 | 0.9 -> 0.5 |
| Offshore wind | 10.7 | 5.4 | 3.0 -> 2.0 |
| Onshore wind | 3.1 | 1.4 | 1.0 -> 0.6 |
| Solar | 3.3 | 1.4 | 1.2 -> 0.6 |
| Transmission | 1.7 | 0.4 | 0.4 -> 0.1 |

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
| halt_mult_1401 | 0.3 / 1.0 | +3.5 / +2.9 | +3.8 / +3.7 | -7.0 / -3.6 | Sec.1401 before construction: residual halt rate (monthly hazard, not yearly probability) relative to current law [split by stage in the Dec 2026 review: was one multiplier, 0.1/0.35/1.0; earlier lowered from 0.5 (R1): 1401 blocks stop-work orders on fully permitted projects and (E) voids new actions against the five enjoined offshore projects; revocations may use exception (F) and agency-requested remands exception (A)]. The enacted text adds exception (F), action 'taken pursuant to any applicable law or regulation', which could cover stop-work orders like 2025's (issued under existing regulations); high = the exception swallows the rule, low = courts read it narrowly |
| halt_mult_1401_build | 0.05 / 0.5 | +3.2 / +3.1 | +3.8 / +3.8 | -6.1 / -3.5 | Sec.1401 during construction: residual stop-work rate relative to current law. 1401 bars interfering with permits in effect; exception (F) is a catch-all, but a stop-work order on a permitted project under construction is the core case the section targets, and 1401(b)(4)(E) voids the 2025 orders [J, permitting review Dec 2026] |
| admin_1402 | 0.8 / 1.0 | +3.3 / +3.2 | +3.8 / +3.8 | -5.3 / -5.3 | BAAJA: scale on admin_delay and admin_hold for EA/EIS decisions. Sec.1402 disparate-treatment claims cannot be filed before Sep 2027 (EA/EIS) and merits relief lands about late 2028, so before Jan 2029 it works mostly by deterrence; claims reach only delays >60 days past the deadlines (280-day wait for EA/EIS, 180 otherwise) [J on R1; central raised from 0.85 in the Dec 2026 review] |
| admin_1403 | 0.5 / 1.0 | +6.0 / +1.6 | +3.8 / +3.8 | -5.3 / -5.3 | BAAJA: scale for permits needing no EA/EIS, including DoD/FAA 'determinations' (Sec.1403(a)(2)). The 1-year clock runs from the latest complete application; a court must decide within 120 days and order a decision within 60, so relief reaches only delays beyond about 18 months [J; R1 proposed 0.25-0.8] |
| halt_mult_off (current law) | 0.5 / 1.6 | +3.0 / +3.4 | +3.8 / +3.8 | -3.6 / -6.6 | multiplier on the yearly halt hazard for offshore wind (HALT_YR, central 0.5/yr; range 0.25-0.8) |
| halt_mult_other (current law) | 0.33 / 3.3 | +3.2 / +3.3 | +3.8 / +3.8 | -4.6 / -7.6 | multiplier on the yearly halt hazard for other technologies (onshore wind 0.01-0.10/yr; solar 0-0.03; zero events for solar and storage in 2025-26) |
| p_kill_pre (current law) | 0.3 / 0.8 | +3.2 / +3.2 | +3.8 / +3.8 | -5.3 / -5.3 | P(cancelled | approval revoked or remanded before construction) [F: Lava Ridge killed; 4 remanded approvals, none built] |
| halt_len_pre (current law) | 12 / 26 | +3.2 / +3.2 | +3.8 / +3.8 | -5.3 / -5.3 | months of delay from a revocation or agency remand of a permitted project not yet under construction [F: SouthCoast remand open 13+ months; J: outlasts the term] |
| admin_hold_mult (current law) | 0.45 / 1.5 | +3.2 / +3.2 | +3.8 / +3.8 | -5.3 / -5.3 | scale on the share of in-window federal decisions not made before Jan 2029 (ADMIN_HOLD: solar 0.35, onshore wind 0.7, offshore wind 1.0, storage 0.15) [J on F: about 3-4 BLM solar decisions in 2026 vs ~11 renewable approvals a year 2021-24; no BLM wind decisions since Jan 2025] |
| admin_faa_delay (current law) | 2 / 12 | +2.3 / +4.0 | +3.8 / +3.8 | -5.3 / -5.3 | months added for onshore wind (all projects) needing DoD/FAA radar sign-off before Jan 2029 [F: Siting Clearinghouse frozen 7 May 2026, stayed nationwide 6 Aug 2026 (Renewable Northwest v. Hegseth, D. Or.; central lowered from 9); ~400 queued, ~30 agreements/yr; 2012-25 mean 491 days] |

## Reading of Sec.1403(a)(2): FAA/DoD determinations (BAAJA minus current law, random politics)

| reading | gain: Renewable (new) | gain: Fossil (gas) | gain: Storage |
|---|---|---|---|
| BAAJA, Sec.1403 reaches FAA/DoD determinations (central) | +3.2 [+2.0, +4.8] | +3.8 [+2.4, +5.6] | +0.3 [+0.0, +0.6] |
| BAAJA, FAA/DoD determinations not 'necessary' (1403 does not reach the radar delay) | +1.6 [+0.8, +3.1] | +3.8 [+2.4, +5.6] | +0.3 [+0.0, +0.6] |
