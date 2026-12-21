# Model description (ODD protocol)

This follows the ODD protocol for agent-based models (Overview, Design concepts, Details; Grimm et al. 2020 update).
Code references are to `baaja/`. Every parameter is tagged in `baaja/params.py` as data [D], with its source in
`data/SOURCES.md`, or assumption [A], with a low / central / high range (README, assumption register).

## 1. Purpose and patterns

**Purpose.** Estimate how S.5653, the Bipartisan American Affordability and Jobs Act of 2026 (BAAJA; Senate-passed
substitute to H.R. 2347, 19 Nov 2026; passed by the House 1 Dec 2026; signed into law 3 Dec 2026), changes US electricity supply from Nov 2026 to Oct 2041. The output is new
capacity by technology, region and year, and resource adequacy (on-peak accredited capacity against NERC reference margin levels), each
compared with current law in paired runs. The model is built to separate what the bill text and the data can size
from what depends on how agencies, FERC and RTOs implement it.

**Patterns the model must reproduce** (calibration targets and checks, section 7.8):
1. LBNL queue completion by technology and region (share of requests that reach operation).
2. LBNL request -> interconnection agreement times by request cohort, region by region, including MISO's lengthening
   from about 21 to about 45 months (2010-19 fitted, 2020-24 held out).
3. The timing of withdrawal: shares of 2015-19 requests withdrawn by 12, 24, 36 and 60 months, by region.
4. CEQ's count of environmental impact statements a year by technology; BLM filing -> NEPA notice times (MLRS).
5. NEPA case outcomes 2001-22: challenger mix, win rates, injunctions, vacatur, case length.
6. EIA-860 additions 2018-25, nationally and by region (backcast, not fitted), and EIA-860's 2024-25 additions in
   the first model year.
7. NERC 2025 LTRA anticipated reserve margins for 2026 (supply accounting check).

## 2. Entities, state variables and scales

| entity | number | state variables |
|---|---|---|
| **Project** (request) | ~10,000-20,000 per run | technology; request month `t0`; region (one of 9); ISO / non-ISO market; federal nexus; review kind (CE / EA / EIS); permit-decision month; sponsor withdrawal clock `W`; challenger type; sued / injunction / lost / vacated / killed; halted; signed-agreement month `tIA`; construction time; operation month `tCOD`; grid mode only: private value ($/kW), allocated upgrade cost, published-location flag, grid-withdrawal month `gwd`, entered or not |
| **Grid operator** (grid mode) | 9, one per LBNL region | cluster window `C`; serial or parallel studies; minimum study months `d`; throughput `K` (requests/month) and its adaptation rate; legacy queue; cluster in study and its finish month; GW signed since month 0; hosting room from transmission; Sec.2106 adoption (drawn once per RTO) |
| **Developer** (grid mode) | one per generation request | the project's value, cost and decision rules (section 7.5) |
| **Transmission project** | Poisson arrivals | as a project, without an interconnection queue; in grid mode its completion adds hosting room in a region |
| **Court / challenger** | implicit | per-suit draws of filing, timeliness, injunction, outcome, vacatur |
| **Administration** | 4 turnovers (2029, 2033, 2037, 2041) | hostile to renewables or to fossil projects (a political path per run) |
| **Region (supply)** | 9 | existing fleet by technology group and vintage, announced retirements, demand, firm transfers, reference margin |

Technologies: solar (106 MW per request), onshore wind (208), offshore wind (800), gas (222), storage (104),
geothermal (40), transmission, hydro relicensing (50). Sizes are LBNL medians (MW-weighted where relevant).

**Scales.** Time step one month; horizon 180 months (Nov 2026 - Oct 2041; supply reported by peak year 2027-2041).
Backcast: Jan 2010 - Dec 2025. Space: the nine LBNL regions (CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP,
Southeast, West), mapped to NERC assessment areas for demand. No geography within a region.

## 3. Process overview and scheduling

For each run (seed, political path, parameter set):

1. **Arrivals.** New requests by technology arrive as a Poisson process at the 2021-25 LBNL rate (or the 2025 rate in
   the second regime). Requests active in the LBNL queue at end-2025 are seeded with their observed ages and
   agreement status.
2. **Region and market.** Each request draws its region from LBNL request shares (2021-25 for new requests, the
   active queue for seeded ones; by request year in the backcast).
3. **Federal review** (projects with a federal nexus): review kind, months to the NEPA notice (intake), review
   length, ESA consultation, deadlines (current law or BAAJA), giving a permit-decision month.
4. **Sponsor withdrawal clock**: a regional monthly hazard of withdrawal for reasons outside the model.
5. **Grid access**, either
   - *exogenous* (Sims 1-6): a lognormal study time from LBNL request -> agreement times, shortened by the
     Sec.2106/2110 dials; or
   - *agents* (Sim 7): a monthly loop over months per region (operators run clusters; developers enter, stay or
     withdraw; transmission adds hosting room), section 7.5.
6. **Litigation** on projects still alive at their permit decision: suit, timeliness and standing (BAAJA), injunction,
   outcome, vacatur and remand, cancellation.
7. **Construction** starts at the later of permit and agreement and lasts the measured agreement -> operation time.
8. **Executive halts** at each hostile turnover hit permitted projects not yet online, with a delay and a chance of
   cancellation.
9. **Outcome.** A project is online if it was not withdrawn (clock ran out before construction, or a grid decision)
   or killed, and its operation month is within the horizon.
10. **Supply accounting** (post-processing): existing fleet minus retirements plus additions, firm capacity, reserve
    margin and shortfall against NERC's reference margin, by region and peak year.

Within the grid loop the order each month is: transmission completions update hosting room; the operator publishes
its expected wait; new requests decide whether to enter; throughput adapts; legacy requests are studied oldest first;
clusters whose window has closed (and, in serial regions, whose predecessor is finished) start; study results and
agreements are issued on their dates, and developers decide.

## 4. Design concepts

- **Basic principles.** A project reaches operation only through two parallel gates (federal permit, if any, and
  grid interconnection), and the time it waits exposes it to withdrawal. The bill acts by changing review times and
  types, litigation, halts and the interconnection process; its supply effect is the change in projects that finish.
- **Emergence.** In grid mode, study time, withdrawal, upgrade costs and entry are outcomes of queue volume, operator
  throughput, other developers' decisions and transmission build-out, not inputs. The national effect of Sec.2106
  emerges from which RTOs adopt and how many requests are deterred or kept.
- **Adaptation.** Developers stay if their allocated cost is below their value (raised by regional scarcity); they
  enter less when the published wait is longer and more when their region's projected shortfall grows; under
  Sec.2106(a)(3), in an RTO that changes its process, the share `screen_2106` of new requests least likely to complete
  within their technology and region do not enter (requests at published locations are exempt). Operators adapt throughput to
  the arrival rate.
- **Objectives.** Developers: proceed while expected value exceeds cost. Operators have no objective; they follow
  fitted rules.
- **Prediction.** Developers use the operator's published wait (backlog / throughput) and the firm capacity expected
  online 4 years ahead in their region (agreements signed so far, built on measured construction times).
- **Sensing.** Developers see their own cost at study results, the published wait, and regional scarcity; not other
  developers' values.
- **Interaction.** Through the operator: withdrawals raise re-study costs for those who stay; capacity signed raises
  later upgrade costs (`kappa`), net of transmission hosting room; a long backlog lengthens everyone's study and deters
  entry. Through supply: firm capacity signed lowers scarcity and so entry.
- **Stochasticity.** Every random draw is made for every project in every scenario in the same order (common random
  numbers); each decision uses its own uniform. Draws added in later versions use their own streams, so earlier
  results reproduce exactly. Current law and BAAJA with the same seed and political path differ only through the
  policy, which gives paired differences with far less noise than independent runs.
- **Collectives.** Clusters of requests studied together; RTOs as a group under Sec.2106.
- **Observation.** By technology, region and model year: GW online, completion, months to permit and to operation,
  suits, wins, vacatur, halts; grid mode adds study times, withdrawal by month, entry and costs; supply adds firm GW,
  reserve margins and shortfall below the reference margin. Results are means with 5-95% intervals over paired runs
  (seed noise) and over joint Latin-hypercube samples (all assumption ranges).

## 5. Initialization

Month 0 is Nov 2026. The LBNL active queue at end-2025 is seeded by technology with observed request ages and the
share holding a signed interconnection agreement; seeded projects with an agreement are part-way through construction
(time since agreement drawn from LBNL agreement dates). The existing fleet is EIA-860 (end-2025, plus EIA-860M through
Sep 2026 for announced retirements). In grid mode each operator starts from its fitted throughput carried to Nov 2026
at the 2025 arrival rate. The political path (which side each administration is hostile to) is drawn per run unless a
scenario fixes it.

## 6. Input data

All raw files are listed with URL, date and hash in `data/SOURCES.md`; extractors in `data/` write the JSON summaries
the model reads. Main sources: LBNL "Queued Up" (queue data through 2025) and interconnection cost studies; EIA-860,
860M and 923; NERC 2025 Long-Term Reliability Assessment; CEQ EIS timelines; BLM ePlanning and MLRS; a 1,821-case
NEPA litigation export (2001-22); FHWA/FTA statute-of-limitations litigation (natural experiment for the 150-day
limit); FWS habitat conservation plans; ERCOT and RTO queue benchmarks; the bill text (GovInfo, Senate PDFs).

## 7. Submodels

### 7.1 Arrivals and regions
Poisson arrivals at LBNL's 2021-25 average requests a year by technology (`regime="2025"`: 2025 requests).
Region by inverse CDF of request shares within the drawn ISO / non-ISO market (`model.draw_region`); backcast by
request year (`draw_region_by_year`).

### 7.2 Federal review
Federal nexus with probability by technology [D: federal hooks, BLM land, Corps permits, HCPs]. Review kind: EIS with
probability `p_eis` (calibrated to CEQ EIS counts), else EA with share `ea_share_nonEIS` [D], else CE. Review length
lognormal around kind medians [D: CEQ, BLM]. Federal-land intake: lognormal around the MLRS median (10.5 months).
BAAJA: Sec.1106 deadlines (1 year EA, 2 years EIS, +4 months) bind for a share `deadline_bind`; Sec.1105/1108 move a
share `ce_shift` of EAs to CEs; Sec.2102 reconductoring CEs; Sec.2229 geothermal; Sec.2213 caps federal-land intake
at 4 months where met (`comply_2213`; FLPMA rights-of-way only, so not geothermal leases); Sec.1403(b) 1-year CE cap,
binding with its own share `ce_cap_bind` (default `deadline_bind`); Sec.1202 hydro months outside NEPA. Current law:
FRA 2023 deadlines bind a share `deadline_bind_law`; their clock already starts at the completeness notice for
right-of-way applications (federal-land projects), which BAAJA extends to every application (`clock_from_complete`).
Hydro relicensing outside NEPA (`nonnepa_hydro`) reflects EPA's December 2026 s.401 rule.

### 7.3 Withdrawal clock
`W = ceil(log(1-u) / log(1-h))` months, with `h` the regional hazard fitted to LBNL completion (exogenous mode). In grid
mode the background clock has a first-year and a later hazard (`grid.pre_clock`), fitted in the backcast. Withdrawal
happens if `W` runs out before construction starts (wait = time to start + litigation and halt delay).

### 7.4 Litigation and halts
Suit probability by review kind and technology [D: district-court suits per BLM + DOE review, 2012-21; NEPA case
export]. Current law: injunction, challenger win (by challenger type, x1.6 for a deadline-truncated review), vacatur
and remand (12 months), cancellation after vacatur. Post-*Seven County* baseline (central, both runs): the NEPA part of challenger wins scaled
by `nepa_win_mult` (0.5), of vacaturs by `nepa_vac_mult` (0.5), of injunctions by `nepa_inj_mult` (0.4), suits by
`nepa_suit_mult` (0.9); the non-NEPA shares (`vac_nonNEPA`, `inj_nonNEPA`) are not scaled. BAAJA (Sec.1110/2201):
150-day limit for projects with an EA or EIS (late filers adapt by `late_adapt` [D]), comment exhaustion and direct injury (`exhaust_injury`), which
suits with a non-NEPA claim pass anyway (`claim_nonNEPA`), remand-only remedy for NEPA claims (fewer suits,
`suit_payoff`), vacatur and injunction only on non-NEPA grounds, injunction pauses capped (`inj_months_baaja`), remand
`remand_months_baaja`, appeals-court case length. Current administration (forward runs, to Jan 2029 = month 26,
`admin_until`): federal decisions on wind, solar and storage due in the window are delayed `admin_delay` months or held
to its end (`ADMIN_HOLD` by technology x `admin_hold_mult`); onshore wind's construction start is delayed
`admin_faa_delay` (FAA/DoD determinations); under BAAJA, Sec.1402 releases a held or delayed EA/EIS decision for a share `win_1402` of
sponsors `lit_1402` months after the first date a claim can be filed (deadline + 60 days, not before Sep 2027), and Sec.1403(b) scales those on permits needing no EA/EIS (and the FAA delay) by `admin_1403`. Halts: a yearly hazard
(`HALT_YR` by technology x `halt_mult_off`/`halt_mult_other` [D for offshore wind 2025]) over the current window and
over each later hostile four-year term (`TERM`), for permitted projects not yet online; a halt before construction lasts
`halt_len_pre` months and cancels with `p_kill_pre`, one during construction `halt_len_build` and `p_kill_build`;
Sec.1401 scales the hazard by stage: `halt_mult_1401` before construction and `halt_mult_1401_build` during it. Tax credits (regime "post-OBBBA", central): request rates by technology
change from month 26 (`REGIMES`), and wind and solar projects that lose the credit (not safe-harboured by the July 2026 construction deadline: share `safe` of seeded
projects with an agreement and `safe_noia` of those without, the 5% safe harbour having stayed open after Notice
2025-42 was vacated; new requests) have value scaled by `CREDIT_LOSS`; new storage requests carry the FEOC sourcing
value `feoc` (Notice 2026-15) until the phase-down and complete less often
(`CREDIT_COMPL`). Calibration runs with the 2021-25 settings (`CAL_ERA`), so none of these current-law changes is fitted
away.

### 7.5 Grid agents (`baaja/grid.py`)
- **Operator replay and fit.** Requests close into clusters every `C` months (12; ERCOT 1, individual studies). A
  serial operator starts a cluster when the previous one is done; it takes `max(d, live requests / K)` months, with a
  lognormal spread within the cluster. `K` follows the trailing 12-month arrival rate at rate `lambda`. `(d, K0,
  lambda, sigma)` are fitted by grid search on LBNL 2010-19 cohorts (MISO, CAISO, ERCOT each; other regions a pooled
  MISO+CAISO fit) to censoring-consistent medians and signed shares; 2020-24 cohorts are a holdout.
- **Developer value and cost.** Value per kW lognormal [D: LBNL P(complete | upgrade cost)], scaled by technology and
  region (`value_mult`, fitted so completion matches LBNL). LBNL's fit, `P(complete | c) = a x (1 - Phi((ln c - mu) /
  sigma))`, also gives a share `1 - a` of requests that do not complete at any cost (0.23 in RTO regions, 0.51 in the
  Southeast and West); those requests get no value (`value_a`, on by default), so a zero-cost draw is not on its own a
  route to completion. Because the background hazard removes some requests on top, the share `a` is fitted
  (`calibrate_grid`, `grid_cal["value_a"]`, ISO and non-ISO) so that the model's eventual completion of zero-cost
  requests with a study result in the 2010-19 backcast cohorts equals LBNL's 0.77 and 0.49. Upgrade cost lognormal by region, with LBNL's share of
  requests at zero cost paying nothing [D: LBNL cost studies], times `exp(kappa x (GW signed since 2026 - hosting
  room) / regional fleet GW)`. `kappa` is 0 / 2.17 / 5.14 (low / central / high): central is the median of MISO, SPP
  and PJM, the three cluster markets where LBNL costs rose between 2010-17 and 2018+ requests; high is PJM; low is 0,
  because three regions cannot pin the rate down. NYISO and the Southeast give negative rates and the West (3.7 GW
  connected over a 183 GW fleet) an implausibly large one, so they are not used. ERCOT has `kappa` = 0: it does not
  allocate network upgrades to generators, and its LBNL costs are point-of-interconnection only.
- **Decisions.** In cluster regions under the current process the first study result comes R = `restudy_months`
  before the agreement, and no sooner than 5 months (150 days) after the cluster study starts; between them is one
  re-study round. At the first result a developer whose cost is at or below value x exp(beta x change in scarcity)
  stays; one whose cost is above it holds its queue position for an exponential time with regional mean `exit_lag`
  and then withdraws. At re-study each remaining request's cost changes by a factor drawn from SPP's request-level
  changes between Phase 2 and the latest posting (325 requests with a positive Phase 2 cost; a fall to zero floored
  at $1/kW; scaled by `restudy_scale` on the log), times 1 + `restudy_rho` x (withdrawn MW share - SPP's median
  0.45); `data/spp_restudy.json`. A developer still holding its position when the re-study result comes stays and
  signs if its new cost is at or below its value; one whose cost rises above its value withdraws at the agreement
  stage. Requests already in the queue at end-2025 get the round's cost changes when studied, without extra delay.
  `hazard_pause_ia` (sensitivity) stops the background hazard during the round.
- **Entry.** Requests enter with probability `min(mult, 1)`, and extra candidate requests (up to `entry_max` x the base
  rate) enter with probability `(mult - 1) / (entry_max - 1)`, where `mult = (W_ref / W_pub)^entry_wait_elast x
  exp(scarcity_beta x change in scarcity)`, bounded to [0.2, `entry_max`] (the lower bound keeps at least a fifth of
  requests entering however long the published wait; an assumption). The scarcity signal uses central demand and
  supply assumptions, and is off in the backcast. Current law screens requests outside ERCOT (`q_min_law` = 0.25, range 0.10-0.40, the share of requests screened
  out by Order No. 2023's readiness deposits and withdrawal penalties) in both runs; SPP's CPP has its own screen
  (`screen_cpp_law` = 0.30).
- **Transmission.** Transmission projects through the same permitting and court pipeline; each completion adds
  `tx_hosting_gw` of room in a region drawn by generation request shares. Transmission already approved under current
  law adds room in its own region from July of its in-service year, in both runs, counted in project-equivalents of
  $0.57 billion (Tranche 1's cost per project). The central case counts MISO's LRTP Tranches 1 and 2.1, a step above
  MISO's historical pace; `planned_tx_scope` = "all" adds SPP's 2025 ITP and PJM's 2025 RTEP Window 1 at 500 kV and
  above (`data/planned_tx.json`), which may be part of the recurring expansion already in `kappa`; `planned_tx` = 0
  leaves approved transmission out (Sim 7 sensitivities). Only the bill's change in transmission
  relative to current law (same draws) moves costs; the historical pace is in `kappa`.
- **Bill.** Sec.2106 in RTOs that adopt (probability `adopt_2106`; with probability `adopt_corr_2106` one draw
  decides every RTO, otherwise each draws its own), from the rule month: a share
  `planned_share_2106` of new requests use a published location at a fixed fee (`fee_mult_2106` x the region's
  expected upgrade cost, zero-cost requests included, times the congestion multiplier; 1 = the fee recovers the
  expected cost; no cost shock, no re-study); one decision on the first-result cost, signed `sdp_gap_2106` months after the first result
  (the total-cost step of new s.228(a)(3)(C); never after the current-law agreement date) (the single decision point; `sdp_cost_2106` = True keeps the re-study cost change but takes the decision at the first result;
  `sdp_scope_2106` = "planned" limits the single decision to published-location requests); the share `screen_2106`
  of new requests least likely to complete relative to others of the same technology and region do not enter,
  standing for non-refundable security and withdrawal penalties. Requests that fail at any cost rank lowest (in
  random order), the rest by private value, so the screen first keeps out requests that would not complete at any
  cost; `screen_rank` = "value" ranks by value alone (sensitivity). An earlier version screened on an absolute chance (below 0.25); its units moved with the
  calibration, so it was replaced after the recalibrated results were seen, and it is kept as a sensitivity
  (`q_abs_2106`); the post-result hold shrinks by `lag_2106`. Requests made before the rule month keep the current
  process (an assumption: new s.228 has no transition clause). `ix_rule_month` (24 / 36 / 48) is an assumption; the
  statute gives FERC 18 months for the rule and providers 2 years to file. Sec.2110: throughput x (1 + `g_2110`) in RTOs, and x (1 + `g_2110` x public-utility share) in the Southeast and
  West, where non-public utilities (TVA, BPA, municipal systems, most cooperatives) are not bound by the pro forma
  procedures; not ERCOT. The dial version (`ix_cut`) is scaled the same way. Sec.2109: hosting room x (1 + `hosting_2109` x public-utility share) for transmission projects
  reaching operation from the rule month on, the model's lines and the approved MISO lines alike (`covered_2109`); FPA s.232(d) applies only to public utilities, and the share is the investor-owned share of the region's
  retail sales (EIA-861 2025, `data/pu_share.json`; ERCOT 0, its utilities being outside FERC's FPA transmission
  jurisdiction).

### 7.6 Construction
Agreement -> operation: LBNL measured medians by technology (2022-25). Exogenous mode for new requests: a build time
fitted to LBNL completion timing. Seeded projects past the usual time finish within a calibrated window.
Gas in forward runs: plants reach operation in the order they are ready, at most `GAS_CAP_GW` a model year (turbine
supply: low 15, central 39, high 53 GW a year from 2032; `gas_cap` 0 / 0.5 / 1, interpolated; in `LAW_KEYS`, so both
runs of a pair get the same value). A plant ready in a full year waits for the first year with room. The wait does
not feed back into withdrawal or the grid agents' scarcity signal. The cap is off in the backcast and in calibration
(`CAL_ERA`), and scales with `n_scale` (`docs/research/gas_turbines.md`).

### 7.7 Supply and adequacy (`baaja/supply.py`)
Existing fleet by region and group with announced retirements (share on schedule `ret_announced`; a retirement dated
September or later still counts at that year's summer peak, from EIA-860M months), five units held open by DOE section
202(c) orders counted until `doe202c_last` (2026 / 2028 / 2030), and an age hazard for coal, gas and oil past the
median retirement age (`ret_hazard_old`). Outside PJM, on-peak accredited capacity (`firm` in the code): dispatchable
at net summer capacity; wind, solar, storage at NERC 2025 on-peak shares, declining towards PJM's 2041/42 ELCC class
ratings by `elcc_decline` (MISO solar towards 0.40 / 0.25 / 0.10); a per-region factor to NERC's existing-certain
basis in 2026, applied to additions too where it is below 1 (MISO's accredited basis); plus NERC firm transfers.
Demand: NERC net internal demand, growth scaled by `demand_growth_mult`, extended past 2035 at the 2030-35 rate;
MISO's peak and UCAP margin from the 2026 OMS-MISO survey (2027-31, then `miso_tail_growth`), demand response moved to
the supply side of the margin; `miso_dlol` (central 1, FERC-approved from PY 2028/29) switches MISO to direct-LOL accreditation on both sides. PJM is on PJM's own
accredited basis: each group at its 2026 ELCC/RRS class rating for the delivery year (`pjm_rating`), the existing
fleet scaled by `pjm_scale`, demand response as supply at its rating, against FPR (`pjm_fpr` after 2036) x the 50/50
summer peak of PJM's 2026 load forecast. Shortfall = max(0, (1 + requirement) x demand - firm), with PJM's
requirement FPR - 1 and its shortfall in accredited MW.

### 7.8 Calibration, validation and uncertainty
- Calibration (`baaja/calibrate.py`): EIS probabilities to CEQ counts; regional withdrawal hazards to LBNL completion;
  overdue window to EIA-860's 2024-25 additions; grid operators to request -> agreement times; grid background hazards,
  post-result hold and value scales in the 2010-25 backcast to the 12-, 36- and 60-month withdrawal shares and
  completion (24 months a check).
- Validation (`baaja/validation.py`, `results/backcast.md`): EIA-860 2018-25 additions by technology and region, LBNL
  withdrawal timing of the same cohorts, 2020-23 holdout.
- Uncertainty (`baaja/uncertainty.py`): Latin hypercube over every assumption range (drawn so the central value is
  the median), each sample a paired current law / BAAJA run with its own seed and political path; variance shares from
  rank regression.

## 8. Reproducibility

`pip install -r requirements.txt`; `python run.py --all --runs 100` recalibrates and regenerates every result and
figure; `python run.py --uncertainty 400`; `python run.py --backcast`; `python -m pytest -q`. Seeds are fixed in the
code; the same commit and inputs give the same numbers. Raw downloads are not committed (`raw/`, git-ignored); their
hashes are in `data/SOURCES.md` and the extracted JSON summaries are committed.
