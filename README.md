# baaja_abm

Agent-based model of what the **Bipartisan American Affordability and Jobs Act of 2026 (BAAJA)**, introduced as S.5653 and
passed by the Senate on 19 Nov 2026 as a substitute to H.R. 2347 and by the House unchanged on 1 Dec 2026, and signed into law on 3 Dec 2026, would do to
US electricity supply through Nov 2041: what gets built (**renewables vs gas**), and whether each region keeps enough
firm capacity to meet peak demand. Personal experiment, not peer reviewed.
Parameters come from data wherever data exist; the rest are listed below as assumptions with ranges, and each
simulation shows how its result moves across those ranges.

**Write-up (Phase 4):** [`docs/brief.md`](docs/brief.md) is the methods and results brief, with figures, limits, a
reproducibility note and a comparison with published estimates (Rhodium, RFF, SEIA). [`docs/ODD.md`](docs/ODD.md) is the
full model description in ODD form (Grimm et al. 2020).

## The seven simulations
Each one maps a research question to bill sections (`docs/bill_question_map.md`), runs paired against current law
(same seeds and political draws), and reports renewable vs gas. Numbers: mean [5th, 95th percentile] over 100 runs.

| # | Simulation | Bill sections | Result file |
|---|---|---|---|
| 1 | Permitting and build-out time | 1105-1109, 1202, 1302, 1403(b), 2102, 2213, 2229 | `results/sim1_permitting.md` |
| 2 | Litigation: how much, by whom, outcome | 1110, 2201 (+ state courts outside the bill) | `results/sim2_litigation.md` |
| 3 | Grid access | 2106, 2110 | `results/sim3_grid.md` |
| 4 | Permit certainty across administrations | 1401, 1402, (1203, 1204 permit terms) | `results/sim4_certainty.md` |
| 5 | Utility vs merchant decision control | 2104-2108 | `results/sim5_decision_control.md` |
| 6 | Supply and resource adequacy by region and year | all of the above | `results/sim6_supply.md` |
| 7 | Grid access as interacting agents (Phase 2) | 2106, 2109, 2110 (+ 2101, 2102, 2214 through transmission) | `results/sim7_grid_agents.md` |

## Results

Numbers from the full rerun of 21 Dec 2026 on the text signed into law on 3 Dec (see `docs/bill_question_map.md`).
The brief, [`docs/brief.md`](docs/brief.md), has the full account with figures and limits; every number below comes
from the result file named with it. Intervals are the 5th-95th percentile across 100 paired runs unless noted.

**Current law.** About 900 GW [882, 917] of new capacity comes online by Nov 2041 with the grid agents of Sim 7
(`results/sim7_grid_agents.md`). The simpler model of Sims 1-6 brings about 1,090 GW: renewables 493 GW, gas 365 GW,
storage 228 GW, with renewables 39% of new-build generation (`results/sim1_permitting.md`). Current law is the law of
December 2026: SPP's Consolidated Planning Process (in force 1 March 2026), Order No. 2023's readiness deposits, the
OBBBA credit deadlines, the current administration's holds on wind and solar to January 2029, courts after *Seven
County*, and gas no faster than turbine supply allows.

**Sec.2106 decides the sign** (`results/sec2106_decomposition.md`, brief section 4.1). The bill requires each RTO's
study process to have "a single decision point" without saying what that point replaces. With every RTO changing its
process:

| reading of the single decision point | GW by Nov 2041 vs current law |
|---|---|
| a request decides once, on its first-result cost (17-month current-law re-study) | -19.4 [-24.5, -14.5] |
| the same, with an 8-month re-study | -20.7 |
| every RTO copies SPP's process: a fixed network charge at the region's median cost, nothing re-studied | -45.2 |
| only requests at the published locations skip the re-study | +4.0 |
| requests learn their re-studied cost and decide once, signing when they would under current law | +5.2 |
| requests learn their re-studied cost but decide and sign at the first result | +10.3 |

If no RTO changes its process, which FERC may allow under the new s.228(d), the permitting, court and permit-certainty
provisions and Sec.2109 add **+3.4 GW [+2.1, +4.7]** (renewables +1.7, gas +1.1, storage +0.6). With each RTO
changing with probability one half, on the first-result reading, the result is -7.0 GW [-22.5, +4.3]; the
probability of one half is a convention and no forecast. With SPP's measured re-study changes halved in log terms, the
central case becomes +1.5 GW (20 paired runs), and the brief (sections 4.7 and 6) gives the reasons the negative
numbers are likely too negative.

**PJM case study** (`results/pjm_case.md`, brief section 4.7, two-page note `docs/pjm_note.md`). PJM's Transition
Cycle 1 posted cost estimates for the same 306 requests (62.6 GW) four times in 24 months. Applied in PJM alone,
binding at the first estimate and signing at once adds +3.8 GW by 2041 on SPP's re-study changes and +7.1 GW on PJM's;
signing when requests would today, the same rule gives -4.0 and -0.8 GW. It gains capacity once the wait from first
result to agreement exceeds about 17 months (SPP's changes) or 10 months (PJM's).

**Timing and regions.** Little changes before 2033: the bill gives FERC 18 months for its rule and RTOs two years to
file, and the model starts reformed studies at three years. On the first-result reading with every RTO changing, the
bill is ahead by 1.0 GW in 2034 and behind from 2035; of the new requests in RTO regions, 20.7 GW fewer are
online by 2041 but 38.6 GW fewer ever complete. MISO (-6.8 GW) and PJM (-6.4 GW) lose most; MISO takes 7.2 of the
10.3 GW on the reading that keeps the re-studied cost.

**Adequacy** (brief section 4.6). Under current law the national shortfall below NERC's Reference Margin Levels is
7 GW in 2027, 43 GW [40, 47] in 2035 and 78 GW in 2041; 32 GW of the 2035 shortfall is in PJM, on PJM's accredited
basis. The bill changes the 2035 shortfall by 0.1 GW or less (no RTO, probability one half, every RTO) and raises the 2041 shortfall by
3.6 GW with every RTO on the first-result reading. It does not close the gap on any reading.

**The simpler model (Sims 1-6).** These runs size each provision on its own, with Sec.2106 as a dial on RTO study
time instead of the grid agents:
1. Permitting (Sim 1, `results/sim1_permitting.md`): renewables +0.9 GW [+0.5, +1.4], gas +3.4, storage +0.2.
   Sec.1204's s.404 change for gas plants (+1.3 GW of gas) and the categorical-exclusion provisions are the largest
   single provisions; Sec.2213's right-of-way deadlines, read as the statute words them, add 0.1 GW.
2. Litigation (Sim 2, `results/sim2_litigation.md`): after *Seven County* the court provisions alone add 0.1 GW of
   renewables; all data-sized provisions together add renewables +2.5, gas +3.5, storage +0.3 GW.
3. Grid access (Sim 3, `results/sim3_grid.md`): a 10% cut in RTO study time gives +27.4 GW in total, ERCOT's pace
   (an 18% cut) +46.7 GW. Nothing measured picks a point between no change and ERCOT's pace; Sim 7 replaces this dial.
4. Permit certainty (Sim 4, `results/sim4_certainty.md`): Secs. 1401-1403 cut halted capacity from 10.3 to 6.4 GW in
   a random political future, worth renewables +1.5 GW [+0.6, +2.8].
5. Decision control (Sim 5, `results/sim5_decision_control.md`): who owns the capacity the bill adds, utility or
   merchant, by region.
6. Supply and adequacy (Sim 6, `results/sim6_supply.md`): the current-law shortfall is 7 GW in 2027, 40 GW in 2035
   and 77 GW in 2041, mostly in PJM and later CAISO; the data-sized provisions reduce the 2035 shortfall by 0.2 GW.

**All assumption ranges at once** (`results/uncertainty.md`, 400 Latin-hypercube samples, median [5th, 95th]):
data-sized provisions +5.8 GW [+1.7, +10.4], with turbine supply the largest source of variance (28%); grid agents
with their assumptions drawn, first-result reading, +1.2 GW [-28.5, +19.3], where whether RTOs change their process
accounts for 52% of the variance.

## Validation
Backcast, current law, Jan 2010 to Dec 2025, with LBNL requests by year and each request's region drawn from LBNL's
requests by region in its request year (`results/backcast.md`, `python run.py --backcast`). Both grid models are run
on the same requests; EIA-860 additions by region use nameplate capacity (regions sum to the national total within 2%).

| 2018-25 additions, model / EIA-860 | solar | onshore wind | gas | storage |
|---|---|---|---|---|
| Exogenous grid (Sims 1-6) | 0.82 | 1.00 | 0.84 | 1.08 |
| Grid agents (Sim 7) | 0.68 | 0.83 | 0.81 | 0.43 |

- **By region** the error is larger than nationally: weighted mean absolute log ratio across regions 0.42 (exogenous)
  and 0.52 (agents). Both models put too little solar and storage in ERCOT and CAISO and too much in PJM, ISO-NE and
  NYISO, because regions are drawn from where requests were made, not where projects finished; the Southeast's
  gas is about a third of EIA's 16 GW (not yet explained; utility-built plants may be under-counted in the queue data).
- **The agents' storage and solar shortfall** is timing: 2020-22 storage and solar requests take 62-66 months from
  request to operation in the agents (39-60 with the exogenous grid), so many finish after 2025. Most of the gap is
  in CAISO and ERCOT and is the same gap as "completed projects are not selected for short waits" (known limits).
- **Withdrawal timing of 2015-19 requests** (fitted at 12, 36 and 60 months): the agents match LBNL by region within
  0.02 at 12 and 36 months, and within 0.08 at 24 months (not fitted). At 60 months MISO is 0.74 vs 0.62 even with its
  hold at the bound (CAISO, ISO-NE and MISO hold at the 240-month bound). The exogenous model withdraws 0.42-0.73 of requests by month 12 (data 0.09-0.58).
- **Holdout (2020-23 requests, used in no fit)** is mixed: the agents withdraw too fast in CAISO (0.59 vs 0.12 by month
  12) and PJM (0.30 vs 0.13), too slowly in NYISO (0.40 vs 0.72) and the West (0.09 vs 0.33). PJM's own queue file
  confirms LBNL's shift (0.28 of 2015-19 requests withdrawn within 12 months, 0.11 of 2020-23 requests).
- Model year 1 (Nov 2026-Oct 2027) matches EIA-860's 2024-25 average additions by technology (a calibrated window for
  seeded projects already overdue). Request -> agreement times are fitted to LBNL 2010-19 cohorts and checked on 2020-21
  (Sim 7).

## Data register ([D])
| What | Source | Extractor -> file |
|---|---|---|
| arrivals, active queue end-2025, interconnection times, completion, time to COD, built sizes (2022-25 CODs), hybrid storage, ISO vs non-ISO | LBNL Queued Up data file through 2025 (CC BY 4.0) | `extract_lbnl.py`, `extract_engine_inputs.py` |
| federal nexus by technology | EIA-860 2025 plants x BLM Surface Management Agency; federal balancing areas; USACE individual permits (placebo-netted); RUS awards | `extract_federal_nexus.py`, `combine_federal_hooks.py` |
| EIS counts and durations by technology | CEQ EIS Timeline Data 2010-2024 | `extract_ceq_eis.py` |
| challenger mix, win rates, filing delays, injunctions, vacatur, case length | case-level NEPA litigation export (1,821 cases, 2001-22) | `extract_nepa_cases.py` |
| Corps standard-permit processing time | USACE ORM final individual permits | `extract_engine_inputs.py` |
| adaptation to a 150-day limit | FHWA/FTA highway/transit suits (150-180 day limit) vs other NEPA suits, case-level export | `extract_limitation_experiment.py` |
| interconnection bracket for Sec.2106 | LBNL request -> agreement times, ERCOT vs CAISO/MISO | `extract_interconnection_benchmark.py` |
| late-stage completion, planned pipeline | EIA-860M Dec 2021 and Sep 2026 | `extract_eia860m.py` |
| right-of-way intake time (filing -> NEPA notice) | BLM MLRS solar development grants with filing dates (459 cases; 60 clean base cases) | `extract_mlrs_filing.py` |
| BLM solar right-of-way outcomes (check) | BLM MLRS solar development grants (741 cases): 9.6% of resolved applications authorized vs 8.9% model completion for federal-nexus solar | `extract_mlrs.py` |
| wind habitat conservation plans | Dryad doi:10.5061/dryad.59zw3r2kf file list x EIA-860 | `extract_wind_hcp.py` |
| federal actions against wind/solar 2025-26 | Sabin Climate Backtracker | `extract_backtracker.py` |
| state vs federal venue of renewable opposition | Sabin Center 2026 contested projects and restrictions | `extract_permits_opposition.py` |
| BLM energy NEPA actions: review type, durations, suit rates (with the case data) | BLM ePlanning export (2,594 actions) | `extract_blm_eplanning.py` |
| DOE EAs and EISs | DOE NEPA document lists | `extract_permits_opposition.py`, `combine_federal_hooks.py` |
| EIS litigation rates by sector | Bennon & Wilson 2023 (53 ELR 10836); RFF | `params.LIT_EIS` |
| retirement ages, annual additions, ownership | EIA-860 2025 | `extract_engine_inputs.py`, `extract_federal_nexus.py` |
| capacity factors | EIA Electric Power Monthly; NREL ATB (offshore wind) | `params.CF` |
| bill text | GovInfo BILLS-119s5653is; Senate-passed substitute KAT26804 V62 | `docs/bill_question_map.md` |
| regions: request shares, completion by region, time since signed IA, IA -> operation | LBNL Queued Up through 2025 | `extract_regions.py` -> `region_targets.json` |
| grid agents: request -> agreement time by region and cohort (2010-24), withdrawal timing (2015-19 cohorts), completion by type and region, network-upgrade cost and completion by cost (MISO, PJM, SPP, NYISO, ISO-NE, CAISO) | LBNL Queued Up through 2025; LBNL interconnection cost studies | `extract_grid.py` -> `grid_targets.json`; fitted in `calibrate.calibrate_grid` |
| existing fleet, announced retirements, vintages, capacity factors | EIA-860 2025, EIA-860M Sep 2026, EIA-923 2025 | `extract_fleet.py` -> `fleet_targets.json` |
| peak demand, firm transfers, existing-certain capacity, reference margins | NERC 2025 Long-Term Reliability Assessment | `extract_demand.py` -> `demand_targets.json` |
| capacity credit of wind, solar, storage | NERC 2025 LTRA (2026); PJM preliminary ELCC class ratings DY2028-42 (2041) | `supply.ONPEAK_2026`, `ONPEAK_2041_PJM` |
| first-year additions (seeded queue timing) | EIA-860 2024-25 additions | `calibrate.overdue_targets` |

Raw files supplied by you (LBNL, USACE, NEPA cases, Sabin, DOE, RUS) are not committed; the extractors regenerate
the JSON summaries in `data/` from them.

## Assumption register ([A], low / central / high)
| key | low | central | high | what it is |
|---|---|---|---|---|
| `ea_share_nonEIS` | 0.32 | 0.53 | 0.67 | share of non-EIS reviews that are EAs. **From data**: BLM ePlanning (central: actions naming >= 20 MW; low: all energy actions) |
| `intake_pub` | 8.3 | 10.5 | 16.0 | median months from federal-land right-of-way filing to NEPA notice, current law. **From data**: BLM MLRS filing dates (n=60), range = 90% CI of the median; projects draw around it (log-sd 1.39) |
| `intake_oth` | 1 | 3 | 6 | months from application to start of review, other federal nexus |
| `nonnepa_hydro` | 36 | 48 | 60 | hydro relicensing months outside NEPA |
| `lit_ea` | 0.0025 | 0.005 | 0.01 | P(sued given EA) for gas and hydro only: all-sector case data x ~10,000 EAs/yr (CEQ estimate) |
| `lit_data_mult` | 0.5 | 0.75 | 1.0 | scale on the **data-based** EA/CE suit rates for renewables (4.8% / 1.4%) and transmission (8.6% / 0.8%): district-court suits / BLM + DOE reviews 2012-21; < 1 because other agencies' reviews are missing from the denominator |
| `lit_ce` | 0.0001 | 0.0002 | 0.0005 | P(sued given CE) |
| `p_kill_vac` | 0.1 | 0.2 | 0.4 | P(project cancelled given permit vacated) |
| `remand_months` | 6 | 12 | 18 | delay after vacatur, current law |
| `delay_weight` | 0 | 1 | 1 | weight of litigation/halt delay in the sponsor's withdrawal clock |
| `halt_len`, `p_kill_halt`, `halt_mult_other` | 4, 0.1, 0.5 | 8, 0.25, 1 | 12, 0.5, 2 | executive halts (offshore wind's probability is from 2025 data) |
| `deadline_bind` | 0.10 | 0.30 | 0.55 | Sec.1106: share of over-deadline reviews cut to deadline + slack (current law `deadline_bind_law` 0 / 0.05 / 0.30, from the EPA EIS database) |
| `ce_shift` | 0 | 0.1 | 0.25 | Sec.1105/1108: EAs that become CEs |
| `recond_ce` | 0.1 | 0.25 | 0.5 | Sec.2102: transmission EAs that become CEs |
| `geo_ce` | 0.5 | 0.85 | 1.0 | Sec.2229: geothermal reviews that stop being major actions |
| `intake_pub_baaja` | 3 | 4 | 6 | Sec.2213: months to start of review on federal land |
| `comply_2213` | 0.25 | 0.5 | 1.0 | Sec.2213: share of new federal-land applications whose deadlines are met (no enforcement mechanism) |
| `nonnepa_hydro_baaja` | 30 | 36 | 42 | Sec.1202: hydro months outside NEPA |
| `late_adapt` | 0.26 | 0.39 | 1.0 | Sec.1110/2201: late filers who file within 150 days instead. **From data**: FHWA/FTA limitation natural experiment (`data/limitation_experiment.json`) |
| `exhaust_injury` | 0.6 | 0.8 | 0.95 | Sec.1110: timely suits passing comment exhaustion + direct injury |
| `suit_payoff` | 0.4 | 0.6 | 1.0 | Sec.1110: suits filed when the only remedy is remand, relative to now |
| `inj_nonNEPA` | 0 | 0.3 | 0.5 | Sec.1110: injunctions resting on non-NEPA laws (still allowed) |
| `nepa_win_mult`, `nepa_vac_mult`, `nepa_inj_mult` | 0.3, 0.35, 0.2 | 0.5, 0.5, 0.4 | 0.75, 0.7, 0.7 | court baseline after *Seven County* (May 2025): challengers' NEPA win, vacatur and injunction rates relative to 2001-22, in both runs (agencies win most NEPA cases decided since the ruling) |
| `nepa_suit_mult` | 0.65 | 0.9 | 1.0 | court baseline after *Seven County*: NEPA suits filed relative to 2001-22, in both runs (environmental suits against the US: 141 in FY2026 vs 138 a year in FY2020-23) |
| `lit_months_baaja` | 8 | 12 | 16.4 | Sec.1110/2201: months in litigation under appeals-court jurisdiction |
| `halt_mult_1401` | 0.38 | 0.69 | 1.0 | Sec.1401 before construction: residual halt rate; **from data**: share of 2025-26 halts its exceptions would still allow (`docs/research/halts_1401.md`) |
| `halt_mult_1401_build` | 0.05 | 0.38 | 1.0 | Sec.1401 during construction, same source |
| `win_1402`, `lit_1402` | 0.5, 1 | 0.7, 4 | 0.9, 12 | Sec.1402: share of held EA/EIS sponsors who win, months from filing to relief (filing from deadline + 60 days, not before Sep 2027) |
| `ix_2110`, `ix_2106` | 0, 0 | 0, 0 | 0.05, 0.42 | interconnection study-time cuts; 2110 all providers, 2106 RTO/ISO markets only. Sec.2106 ceiling **from data**: ERCOT's pace vs CAISO/MISO (`data/interconnection_benchmark.json`); Sim 3 sweeps 0-42% |
| `ix_rule_month` | 24 | 36 | 48 | months until the rules affect studies |
| `ret_hazard_old` | 0.01 | 0.03 | 0.06 | Supply: annual retirement probability of coal, gas, oil units past the median retirement age (ages from EIA-860) with no announced date |
| `ret_announced` | 0.6 | 1.0 | 1.0 | Supply: share of announced retirements that happen on schedule (low = delays like the 2025 DOE 202(c) orders) |
| `elcc_decline` | 0 | 0.5 | 1 | Supply: how far wind, solar, storage capacity credit falls by 2041, from NERC 2025 national values (0) to PJM's 2041/42 ratings (1) |
| `demand_growth_mult` | 0.5 | 1.0 | 1.5 | Supply: multiplier on NERC's forecast demand growth |
| `entry_wait_elast` | 0 | 0.3 | 1.0 | Grid agents: elasticity of new requests to the published wait |
| `scarcity_beta` | 0 | 1 | 3 | Grid agents: developer value and entry rise with the region's projected shortfall (4 years ahead) |
| `kappa` | 0 | 2.17 | 5.14 | Grid agents: growth of upgrade cost with capacity signed (0 in ERCOT, which does not allocate network upgrades to generators). **From data**: LBNL cost studies, 2018+ vs 2010-17 requests |
| `restudy_rho`, `restudy_months` | 0, 8 | 0.1, 17 | 0.6, 29 | Grid agents: re-study cost change per withdrawn share above SPP's median; months from first result to agreement in cluster regions. **From data**: SPP DISIS postings, clusters 2016-23, Phase 2 to latest restudy posting (censored; low 8 = Order No. 2023's pro forma 150-day restudy plus 90-day facilities study) |
| `restudy_scale` | 0.5 | 1 | 1.5 | Grid agents: scale on the request-level log cost change at re-study, drawn from SPP's changes between Phase 2 and the latest posting. **From data**: SPP DISIS |
| `tx_hosting_gw` | 0.5 | 1.5 | 3.0 | Grid agents: GW of interconnection room added by one transmission project |
| `adopt_2106` | 0 | 0.5 | 1.0 | Sec.2106(d): chance that an RTO's process changes rather than being found compliant, drawn per RTO |
| `planned_share_2106` | 0.25 | 0.5 | 0.9 | Sec.2106(a)(2): share of requests able to use a published location |
| `screen_2106` | 0.25 | 0.30 | 0.5 | Sec.2106(a)(3): share of new requests that non-refundable security and withdrawal penalties keep out, those least likely to complete within their technology and region, including current law's screen |
| `q_min_law`, `screen_cpp_law` | 0.10, 0.25 | 0.25, 0.30 | 0.40, 0.40 | current law: share of requests screened out by Order No. 2023's readiness deposits (not ERCOT), and by SPP's Consolidated Planning Process |
| `sdp_gap_2106` | 3 | 5 | 8 | Sec.2106: months from a request's first study result to its signing decision |
| `adopt_corr_2106` | 0.3 | 0.7 | 0.95 | Sec.2106(d): correlation of the RTOs' adoption draws (FERC rules on all of them under one standard) |
| `lag_2106` | 0 | 0.5 | 1.0 | Sec.2106(a)(3): how long a developer holds its queue position after an adverse study result, relative to current law (withdrawal penalties shorten it; 0 = leaves at once) |
| `fee_mult_2106` | 0.8 | 1.0 | 1.5 | Sec.2106(a)(2): fixed fee as a multiple of the region's median upgrade cost |
| `g_2110` | 0 | 0 | 0.25 | Sec.2110: study throughput gain (the bill sets no target); outside RTOs scaled by the public-utility share |
| `hosting_2109` | 0 | 0.1 | 0.3 | Sec.2109: extra hosting room per transmission project |
| `p_cont` | 0.25 | 0.5 | 1.0 | OBBBA continuity: chance that a safe-harbored wind or solar project placed in service after its four-year continuity deadline loses the credit |
| `admin_1403` | 0.5 | 0.8 | 1.0 | Sec.1403: scale on administration delays to permits needing no EA/EIS, FAA determinations included (1 = no effect; current law 1) |
| `admin_faa_delay` | 1 | 3 | 6 | current law: months DoD/FAA radar review adds to onshore wind before Jan 2029 (FAA case archive) |
| `gas_cap` | 0 | 0.5 | 1 | turbine supply: US gas additions a year, low 15 GW, central 12-39 GW rising to 2032, high to 53 GW (`GAS_CAP_GW`, `docs/research/gas_turbines.md`); in both runs |

Other assumptions without a range: transmission and hydro-relicensing arrival rates; offshore wind (800 MW) and
geothermal (40 MW) project sizes; EIS litigation rates for offshore wind, hydro and storage; relative court-loss odds
of a truncated review (1.6); halt probabilities other than offshore wind.

## Known limits
- **Onshore wind's federal nexus is a lower bound.** With wind habitat conservation plans added (+2.7 points), it is
  7-9%; FWS publishes no list of specific eagle permits, so the true share is somewhat higher.
- **EA/CE data are BLM and DOE only.** Corps, USFS and FWS reviews are missing, so EA/CE suit rates are scaled down by a range.
- **Backcast fit is national, not regional** (Validation): regional additions miss by about 40-50% on average, and the
  grid agents' 2018-25 storage is 0.41 of EIA's.
- **Gas pipelines and LNG are not simulated**; Sim 2 compares their litigation (10 NEPA cases a year vs 4 for renewables) from data.
- **No prices or emissions.** In Sims 1-6 arrivals stay at the 2021-25 average (or 2025's mix); only Sim 7's grid
  agents let new requests respond to waits and regional scarcity. Demand is NERC's forecast, not modeled.
- **Supply is capacity accounting, not dispatch**: firm capacity at on-peak shares against NERC's reference margins; no
  hourly reliability model, no imports beyond NERC's firm transfers.
- **Regions are LBNL's nine**, matched to NERC assessment areas; CAISO and the West differ most from NERC's areas.
- **Transmission MW enter only through Sim 7's grid agents** (hosting room per finished project, an assumption range);
  Sims 1-6 keep the earlier treatment, where transmission provisions change only transmission projects' own timing.
- **Grid agents, fit gaps** (`results/sim7_grid_agents.md`, `results/backcast.md`):
  - completed projects take longer from request to operation than LBNL's medians, because a longer wait does not
    raise withdrawal in the model, so completed projects are not selected for short waits; in the backcast this
    pushes 2020-22 storage and solar past 2025;
  - withdrawal timing is fitted in the backcast with a first-year and a later background hazard and a hold after an
    adverse study result; the hold sits at its 20-year bound in CAISO, ISO-NE and MISO, i.e. those requests
    stay in the queue rather than withdraw, and MISO still withdraws too much by month 60;
  - signing is too fast out of sample: MISO's 2021 cohort is 62% signed by Dec 2025 in the model against 36%, and
    PJM's pooled settings sign 99% of its 2020 cohort against 3%;
  - the re-study round is fitted to SPP alone, with clusters that predate Order No. 2023;
  - SPP and the West have no queue data of their own and use pooled operator settings that fit poorly.
- **`lag_2106` has no effect on GW**: in the grid agents a developer's decision to leave is made at the study result;
  the hold only delays when the withdrawal is recorded. Sec.2106(a)(3)'s penalties act through `screen_2106` alone.
- **Suit counts differ between grid models**: with the agents, more requests stay alive to a federal decision, so
  current-law suits 2026-41 are 185 (exogenous 119) and BAAJA's cut in suits is larger.
- **Courts after *Seven County* (May 2025)** rest on decisions since the ruling and a weak proxy for filings
  (`nepa_win_mult`, `nepa_suit_mult`); no case-level data after 2022 were available.
- **Gas turbine supply** is a cap with no feedback: a gas plant waits for a slot and neither withdraws nor changes
  the grid agents' scarcity signal; the US share of deliveries is inferred from orders.

## Run
```bash
pip install -r requirements.txt
python run.py --all --runs 100    # calibrate, backcast, seven simulations -> results/, figures/
python run.py --recalibrate-grid --sim 7 --runs 100   # refit the grid agents only, then Sim 7
python run.py --uncertainty 400   # all assumption ranges at once -> results/uncertainty.md
python run.py --backcast          # 2010-25 backcast, both grid models -> results/backcast.md
python run.py --decomposition --runs 100   # where the Sec.2106 gain comes from -> results/sec2106_decomposition.md
python run.py --brief-figures     # figures for docs/brief.md from results/*.json -> figures/brief_*.png
python run.py --pjm-case --runs 100   # PJM case study (decision timing, cost information) -> results/pjm_case.md
python -m baaja.pjm_figure        # PJM TC1 cost revisions and exits -> figures/pjm_tc1.png
python3 -I data/extract_pjm_tc1.py raw/pjm_tc1   # rebuild data/pjm_tc1.json from the PJM postings
python -m baaja.brief_numbers      # renders docs/brief.md from docs/brief_src.md and results/*.json
python run.py --sim 3 --runs 50   # one simulation, reusing results/calibration.json
python -m pytest -q
```

`run.py` keeps its work in `main()` behind an `if __name__ == "__main__":` guard, so the worker processes that
multiprocessing starts on macOS and Windows (which re-import the script) do not rerun it.

## Layout
`baaja/params.py` parameters, data hooks, assumption register · `baaja/model.py` engine · `baaja/calibrate.py` ·
`baaja/experiments.py` paired runs, sweeps · `baaja/validation.py` 2010-25 backcast by region · `baaja/supply.py` fleet, demand, adequacy · `baaja/uncertainty.py`
joint sampling · `baaja/grid.py` grid operators and developers (Phase 2) · `baaja/sims/` the seven simulations · `baaja/plots.py` ·
`baaja/brief_figures.py` figures for the brief · `data/` extractors and JSON targets · `docs/bill_question_map.md` · `docs/ODD.md` ·
`docs/brief.md` · `legacy/` v1 and the original v3.

## License
Code is under the MIT License ([`LICENSE`](LICENSE)). The brief, the other documents in `docs/`, the figures and the
story site's text and images (`story/`) are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): reuse
them with credit to Eleonora Björnberg. The source data in `data/` stay under their publishers' terms, listed in
[`data/SOURCES.md`](data/SOURCES.md).
