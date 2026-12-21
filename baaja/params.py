"""v5 parameters: every value is [D] (from data, source given) or an entry in ASSUMPTIONS (low, central, high).

Data files (data/*.json) are produced by the extractors in data/; see README for sources.
Time: month 0 = Nov 2026 (forward runs) or Jan 2010 (backcast). Horizon T months.
"""
import json as _json
import os as _os

_D = _os.path.join(_os.path.dirname(__file__), "..", "data")
_load = lambda f: _json.load(open(_os.path.join(_D, f)))
LBNL, ENGINE, NEXUS, CEQ, CASES = (_load("lbnl_targets.json"), _load("engine_inputs.json"),
                                   _load("federal_nexus_combined.json"), _load("ceq_eis_targets.json"),
                                   _load("nepa_case_targets.json"))
FED = _load("federal_nexus_targets.json")
LIMIT = _load("limitation_experiment.json")["late_adapt"]   # [D] highway/transit 150-180 day limit vs other NEPA suits
IXB = _load("interconnection_benchmark.json")              # [D] ERCOT vs CAISO/MISO request -> IA times
BLM = _load("blm_eplanning_targets.json")                  # [D] BLM ePlanning energy NEPA register
E860M = _load("eia860m_targets.json")                      # [D] EIA-860M late-stage completion, planned pipeline
MLRSF = _load("mlrs_filing_targets.json")["intake_months"]  # [D] BLM MLRS solar ROW filing -> notice
RGN = _load("region_targets.json")                          # [D] LBNL requests by region (Phase 1)
REGIONS = RGN["meta"]["regions_iso"] + RGN["meta"]["regions_non_iso"]
RTO_IDX = [REGIONS.index(r) for r in RGN["meta"]["ferc_rto"]]   # Sec.2106 reaches these (not ERCOT)


def _region_share(t):
    out = {}
    for kind in ("new", "active"):
        out[kind] = {}
        for m, names in ((0, RGN["meta"]["regions_iso"]), (1, RGN["meta"]["regions_non_iso"])):
            sh = RGN["types"][t][f"{kind}_share"][str(m)]
            w = [sh[r] for r in names]; tot = sum(w) or 1.0
            out[kind][m] = ([REGIONS.index(r) for r in names], list(__import__("numpy").cumsum([x / tot for x in w])))
    return out


REGION_SHARE = {t: _region_share(t) for t in RGN["types"]}
# requests by request year and region (backcast only) [D]: {type: {year: (region indices, cumulative shares)}}
REGION_BY_YEAR = {t: {int(y): ([REGIONS.index(r) for r in c], [sum(list(c.values())[:i + 1]) / sum(c.values()) for i in range(len(c))])
                      for y, c in v.get("requests_by_year", {}).items() if sum(c.values()) > 0}
                  for t, v in RGN["types"].items()}
NON_ISO_IDX = [REGIONS.index(r) for r in RGN["meta"]["regions_non_iso"]]
SINCE_IA = {t: v["since_ia_quantiles"] for t, v in RGN["types"].items() if v.get("since_ia_quantiles")}   # [D]
IA_TO_COD = {t: v["ia_to_cod_median_recent"] for t, v in RGN["types"].items() if v.get("ia_to_cod_median_recent")}  # [D]
_GAS2025 = ENGINE["lbnl"]["arrivals_by_year"]["Gas"]["2025"] / 12 / LBNL["types"]["Gas"]["arr_per_month"]
MIN_N = 30

T = 180
TURNOVERS = [26, 74, 122, 170]            # Jan 2029, 2033, 2037, 2041
BACKCAST = dict(T=192, start_year=2010, turnovers=[84, 132, 180], politics=["renew", "fossil", "renew"])

# ---- assumptions: (low, central, high, note). Everything not listed here is [D]. -----------------------------
ASSUMPTIONS = {
    # permitting
    "ea_share_nonEIS":   (round(BLM["ea_share_nonEIS"]["all"], 2), round(BLM["ea_share_nonEIS"]["project"], 2), 0.67,
                          "share of non-EIS federal reviews that are EAs (rest CEs/DNAs) [D: BLM ePlanning; central = actions "
                          "naming >= 20 MW (n=49), low = all energy actions, high = central + 95% binomial margin]"),
    "intake_pub":        (round(MLRSF["median_ci90"][0], 1), round(MLRSF["median"], 1), round(MLRSF["median_ci90"][1], 1),
                          "median months from federal-land right-of-way filing to the NEPA notice, current law [D: BLM "
                          "MLRS solar grants, n=60; range = 90% bootstrap CI of the median; each project draws its own "
                          "intake around this median with the observed log-sd]"),
    "intake_oth":        (1, 3, 6, "months from application to start of review, other federal nexus"),
    "nonnepa_hydro":     (30, 40, 54, "hydro relicensing months outside NEPA (s.401 certification, license terms) [EPA s.401 "
                          "rule, 91 FR 79846, 4 Dec 2026, effective 2 Feb 2027: no withdraw-and-resubmit (121.6(e)), "
                          "6-month default period; lowered from 36/48/60]"),
    "lit_ea":            (0.0025, 0.005, 0.01, "P(sued | EA) for gas and hydro: all-sector case data x ~10,000 EAs/yr (CEQ estimate)"),
    "lit_ce":            (0.0001, 0.0002, 0.0005, "P(sued | CE) for gas and hydro: same method, ~100,000 CEs/yr"),
    "lit_data_mult":     (0.5, 0.75, 1.0, "scale on the energy-specific EA/CE suit rates (renewables, transmission) [D: suits / "
                          "BLM + DOE reviews, 2012-21]; < 1 because other agencies' reviews are missing from the denominator"),
    "p_kill_vac":        (0.1, 0.2, 0.4, "P(project cancelled | permit vacated)"),
    "remand_months":     (6, 12, 18, "delay after vacatur, current law"),
    "delay_weight":      (0.0, 1.0, 1.0, "weight of litigation/halt delay in the sponsor's withdrawal clock"),
    # executive halts, by stage [F: 2025-26 record, research note R1 (19 Dec 2026): seven stop-work orders on the five
    # offshore projects under construction lasted 21-42 days (median 31), six enjoined, none cancelled; approvals of
    # permitted projects not yet built were revoked (Lava Ridge, killed) or sent back on the agency's motion
    # (SouthCoast, open 13+ months)]
    "halt_len_build":    (1, 2, 4, "months of delay from a halt during construction [F: median stoppage 1.0 month; J: +1 "
                          "month for vessel and installation-window knock-ons]"),
    "p_cont":            (0.25, 0.5, 1.0, "P(a safe-harbored wind/solar project placed in service after its continuity "
                          "deadline loses the credit) (the four-year safe harbor; past it, the continuous-construction "
                          "test is case by case and permitting, grid and litigation delays count as excusable) [J on F: "
                          "Notice 2013-29 s.4.06 and later notices; research note credits_pipeline, Dec 2026]"),
    "gas_cap":           (0.0, 0.5, 1.0, "US gas additions a year that turbine supply allows: 0 = low, 0.5 = central, "
                          "1 = high path of GAS_CAP_GW, interpolated [3P/G: GE Vernova 20 GW/yr run rate Q3 2026, 24 GW "
                          "2028, 30 GW 2030 (8-K 22 Jul 2026); Siemens 15-16 GW FY2026; IEA <80 GW global 2025; US 43-50% "
                          "of orders; ~18 months shipment to operation; CoBank 15-20 GW/yr, Wood Mackenzie ~12.6 GW/yr; "
                          "research note gas_turbines, Dec 2026]"),
    "halt_len_pre":      (12, 18, 26, "months of delay from a revocation or agency remand of a permitted project not yet "
                          "under construction [F: SouthCoast remand open 13+ months; J: outlasts the term]"),
    "p_kill_build":      (0.0, 0.03, 0.10, "P(cancelled | halted during construction) [F: 0 of 5 after 7 events]"),
    "p_kill_pre":        (0.3, 0.5, 0.8, "P(cancelled | approval revoked or remanded before construction) [F: Lava Ridge "
                          "killed; 4 remanded approvals, none built]"),
    "halt_mult_off":     (0.5, 1.0, 1.6, "multiplier on the yearly halt hazard for offshore wind (HALT_YR, central 0.5/yr; "
                          "range 0.25-0.8)"),
    "halt_mult_other":   (0.33, 1.0, 3.3, "multiplier on the yearly halt hazard for other technologies (onshore wind "
                          "0.01-0.10/yr; solar 0-0.03; zero events for solar and storage in 2025-26)"),
    # the current administration, Nov 2026 - Jan 2029 (research note R1): decisions before a permit
    "admin_delay":       (3, 6, 12, "months added to each federal decision on wind, solar and storage due Nov 2026 - Jan "
                          "2029 [F: BLM solar freeze Jul-Dec 2025 ~5 months; eagle permits paused ~12 months; IPaC 6-9 "
                          "months; J: Renew Northeast v. DOI (D. Mass., 21 Apr 2026) injunction covers members only]"),
    "admin_hold_mult":   (0.45, 1.0, 1.5, "scale on the share of in-window federal decisions not made before Jan 2029 "
                          "(ADMIN_HOLD: solar 0.35, onshore wind 0.7, offshore wind 1.0, storage 0.15) [J on F: about 3-4 "
                          "BLM solar decisions in 2026 vs ~11 renewable approvals a year 2021-24; no BLM wind decisions "
                          "since Jan 2025]"),
    "admin_faa_delay":   (1, 3, 6, "months added for onshore wind (all projects) needing DoD/FAA radar sign-off before "
                          "Jan 2029 [D: FAA OE/AAA turbine archive, 93,553 cases 2019-26: determinations fell from 615/month (2024) to 244 (Feb-Aug 2025) and 214 (Jun-Oct 2026), with catch-up between; cumulative displacement averages +1.1 months, about 12 for the ~quarter of projects needing DoD mitigation, so central 3; low 1 if the 6 Aug 2026 stay holds, high 6 for another 5-7-month freeze; research note deadlines_faa, Dec 2026; central was 6] [F: Siting Clearinghouse frozen 7 May 2026, stayed nationwide 6 Aug 2026 (Renewable Northwest v. Hegseth, D. Or.; central lowered from 9); ~400 queued, ~30 "
                          "agreements/yr; 2012-25 mean 491 days]"),
    "win_1402":          (0.5, 0.7, 0.9, "BAAJA: share of EA/EIS decisions held or delayed by the administration whose sponsor "
                          "wins a Sec.1402 claim (pattern of disparate treatment, delay >60 days past the FRA deadline) [J on "
                          "D: courts enjoined all five Dec 2025 offshore suspensions, the 2026 DoD Clearinghouse freeze "
                          "(Renewable Northwest v. Hegseth) and DOI's review rules for Renew Northeast members; 1402 adds a "
                          "statistical-pattern burden and an 'intentional course of action' element, so not every claim wins]"),
    "lit_1402":          (1, 4, 12, "BAAJA: months from a Sec.1402 filing to injunctive relief (1402(c)(2)(A)(i): "
                          "'injunctive relief, as provided by applicable Federal law', so preliminary injunctions) [D: "
                          "2025-26 renewable suits won relief in 21-42 days (suspensions) to 3 months (Clearinghouse); "
                          "high allows merits-stage relief]"),
    "admin_1403":        (0.5, 0.8, 1.0, "BAAJA: scale for permits needing no EA/EIS, including DoD/FAA "
                          "'determinations' (Sec.1403(a)(2)). The 1-year clock runs from the latest complete application; "
                          "a court must decide within 120 days and order a decision within 60, so relief reaches only "
                          "delays beyond about 18 months [J; R1 proposed 0.25-0.8]"),
    # BAAJA levers whose size the text does not fix
    # FRA 2023 deadlines (NEPA s.107(g): EA 1 year, EIS 2 years) under current law [R3: CEQ reports 153 EAs and 2 EISs
    # missed Jun 2023-Jun 2025 and 164 EAs and 4 EISs Jun 2025-Jun 2026; agencies extend unilaterally; no sponsor
    # petitions found; no significant post-FRA effect on EIS times in CEQ data]
    "deadline_bind_law": (0.0, 0.05, 0.30, "current law: share of over-deadline EA/EIS reviews cut to deadline + slack [D: EPA EIS database, NOIs Jun 2023-Jun 2024: 7 of 30 EISs past 24 months finished by month 32 (23%) vs 26-34% before the FRA, so no measurable cut; one sponsor petition (Signal Peak, dismissed); high 0.30 allows the speed-up seen at 18-24 months; was 0/0.10/0.25]"),
    "deadline_slack_law": (6, 8, 12, "current law: months past the deadline at which a binding review ends"),
    "deadline_bind":     (0.10, 0.30, 0.55, "Sec.1106: share of over-deadline EA/EIS reviews cut to deadline + slack "
                          "(extensions need the sponsor's consent; courts 'shall' give injunctive relief, rule within 120 "
                          "days and order a decision within 60; the 'statutory obligations' exception is broad) [J on D: bind = P(sponsor withholds consent or sues) x P(agency finishes within the slack); the first is ~0.01 under the FRA and taken as 0.3-0.6 under 1106's consent rule (no data: new law), the second 0.5-0.8 from FAST-41's 60% of milestones met in-quarter (FY24Q4-FY26Q2); product 0.15-0.48; was 0.20/0.40/0.70]"),
    "deadline_slack":    (2, 4, 7, "Sec.1106: months past the deadline at which a binding review ends"),
    "intake_pub_eis":    (18, 26, 35, "current law: months from right-of-way filing to the NOI for EIS projects on federal "
                          "land [R3: BLM Federal Register sample of 8 (2015-21 filings) median ~26; Columbia median 35 "
                          "(n=5)]; EA/CE projects keep the MLRS intake"),
    "intake_agency_share": (0.3, 0.5, 0.7, "share of federal-land intake that is agency time (screening, cost recovery, "
                            "contractor procurement, staff queue) rather than applicant time [J, R3: no dataset splits them]"),
    "gas_404":           (0.0, 0.15, 0.40, "Sec.1204 (s.404(e)(3)-(4)): share of gas Corps individual-permit reviews that "
                          "move to nationwide-permit level (Corps FY2024: 55 vs 253 days); 404(e)(4)'s mandated NWPs cover "
                          "linear work, not plant sites [J, R3]"),
    "ce_shift":          (0.0, 0.10, 0.25, "Sec.1105/1108: share of EAs that become CEs"),
    "recond_ce":         (0.10, 0.25, 0.50, "Sec.2102: extra share of transmission EAs that become CEs"),
    "geo_ce":            (0.1, 0.3, 0.6, "Sec.2229: share of geothermal reviews that become non-major actions. It covers the "
                          "listed s.390(b) activities (small disturbances, re-drilled wells, corridor pipelines and lines), "
                          "not the power plant [F: EPAct 2005 s.390 as amended; lowered from 0.5/0.85/1.0]"),
    "intake_pub_baaja":  (4, 4, 6, "Sec.2213: cap on the agency's months from filing to the NOI for EIS projects on "
                          "federal land (30-day completeness + 90-day NOI)"),
    "comply_2213":       (0.25, 0.5, 0.8, "Sec.2213: share of new federal-land applications whose intake deadlines are met. "
                          "Same range as Sec.1106 (deadline_bind); 2213 has no sponsor petition or court order to enforce it, "
                          "so its compliance is not assumed higher than 1106's"),
    "nonnepa_hydro_baaja": (30, 36, 48, "Sec.1202: hydro months outside NEPA with the s.401 clock [the 1-year cap already "
                            "exists and withdraw-and-resubmit is kept, so the cut rests on the 90-day completeness "
                            "step, the evidence standard and the scope limit; high = no change (R3)]"),
    "late_adapt":        (round(LIMIT["low"], 2), round(LIMIT["central"], 2), LIMIT["high"],
                          "Sec.1110/2201: share of would-be late filers who file within 150 days instead [D: FHWA/FTA "
                          "limitation natural experiment, data/limitation_experiment.json; high end = all late highway "
                          "suits lacked a notice]"),
    "exhaust_injury":    (0.6, 0.8, 0.95, "Sec.1110: share of timely suits that pass comment exhaustion + direct injury"),
    "suit_payoff":       (0.4, 0.6, 1.0, "Sec.1110: suits filed relative to current law when the only remedy is remand"),
    "inj_nonNEPA":       (0.10, 0.25, 0.45, "share of injunctions that rest on statutes BAAJA leaves intact (not NEPA, NHPA "
                          "s.106 or CWA s.404) [J, R2]; under current law the rest scales with nepa_inj_mult"),
    # court baseline after Seven County Infrastructure Coalition v. Eagle County (U.S., May 2025), which told courts to
    # defer to agencies on NEPA scope and said a flawed review need not void the approval [research note R2, 19 Dec
    # 2026: agencies won over 80% of 44 decisions (WilmerHale, Jun 2026); appellate wins 54% of 16 before vs 92% of 13
    # after (NAEP 2025), 13 of 15 in 2026; all 6 energy appellate decisions found for the agency; "only three"
    # vacaturs by Mar 2026 (Bloomberg Law); no NEPA preliminary injunction on an energy project found in 2025-26].
    # Multipliers on the 2001-22 case rates (challengers win 29%, 69% of energy remands vacated, injunctions in 9.5%
    # of energy cases), NEPA part only; [J] from partial tallies.
    "nepa_win_mult":     (0.3, 0.5, 0.75, "challengers' NEPA win rate after Seven County relative to 2001-22"),
    "nepa_vac_mult":     (0.35, 0.5, 0.7, "share of NEPA losses vacated (remand with vacatur) relative to 2001-22's 69%"),
    "nepa_inj_mult":     (0.2, 0.4, 0.7, "NEPA injunction rate relative to 2001-22"),
    "nepa_suit_mult":    (0.65, 0.9, 1.0, "NEPA suits filed relative to 2001-22 rates [F: environmental suits against "
                          "the US flat, 141 in FY2026 vs 138 in FY2020-23; weak proxy]"),
    "vac_nonNEPA":       (0.15, 0.30, 0.50, "share of past energy vacaturs resting on statutes BAAJA leaves intact (ESA, "
                          "FLPMA, OCSLA, CWA s.401, MBTA, Eagle Act); BAAJA bars vacatur and injunctions for NEPA "
                          "(1110), NHPA s.106 (2301) and CWA s.404 (1205) [J, R2]"),
    "claim_nonNEPA":     (0.30, 0.45, 0.65, "BAAJA: share of suits carrying a claim outside 1110's exhaustion and "
                          "direct-injury rules [J, R2: 30-65% of energy suits]"),
    "remand_months_baaja": (4, 6, 9, "BAAJA: months of delay after a surviving (non-NEPA) vacatur, with 2201(e)'s 180-day "
                            "remand schedule"),
    "inj_months_baaja":  (3, 6, 9, "BAAJA: cap on months an injunction pauses a project (1110(c)(5)(B): limited to the "
                          "time needed to correct the violation)"),
    "lit_months_baaja":  (8, 12, 16.4, "Sec.1110/2201: months in litigation with appeals-court original jurisdiction + expedited review"),
    "halt_mult_1401_build": (0.05, 0.38, 1.0, "Sec.1401 during construction: residual stop-work rate relative to "
                          "current law. 1401 bars interfering with permits in effect; exception (F) is a catch-all, "
                          "but a stop-work order on a permitted project under construction is the core case the section "
                          "targets; 1401(b)(4)(E) does not void the 2025 orders, it requires the same judge's leave for new action against an enjoined project [D on the 2025-26 record: of 8 construction-stage halts (Empire, Revolution, the five Dec 2025 585.417(b) suspensions, the Oct 2026 Revolution remand motion), the share exception (F) would still allow: 0 narrow, 0.38 central (express regulation satisfies F, agency bears its trigger), 1.0 broad (text of F with the (c) savings clause); research note halts_1401, Dec 2026; was 0.05/0.15/0.5]"),
    "halt_mult_1401":    (0.38, 0.69, 1.0, "Sec.1401 before construction: residual halt rate (monthly hazard, not yearly "
                          "probability) relative to current law [split "
                          "by stage in the Dec 2026 review: was one multiplier, 0.1/0.35/1.0; earlier "
                          "lowered from 0.5 (R1): 1401 blocks stop-work orders on fully permitted projects and (E) voids new "
                          "actions against the five enjoined offshore projects; revocations may use exception (F) and "
                          "agency-requested remands exception (A)]. The enacted "
                          "text adds exception (F), action 'taken pursuant to any applicable law or regulation', which "
                          "could cover stop-work orders like 2025's (issued under existing regulations); high = the "
                          "exception swallows the rule, low = courts read it narrowly"),
    "ix_law_level":      (0.0, 0.5, 1.0, "current-law request-to-agreement time for requests from Nov 2026, position "
                          "between the low (0), central (0.5) and high (1) columns of IX_LAW (FERC RTOs after Order No. "
                          "2023 compliance, PJM Cycle 1, MISO ER26-3813, CAISO C15, SPP's CPP) [J on F: research note R4]"),
    "ix_2110":           (0.0, 0.0, 0.10, "Sec.2110: interconnection study time cut (text sets no target; high raised from 0.05 in the Dec 2026 grid review)"),
    "ix_2106":           (0.0, 0.0, 0.25,
                          "Sec.2106: study-time cut from consolidated planning, Transmission Organizations except SPP "
                          "(already a consolidated process, s.228(d)) [J, R4: ERCOT 23 months against current-law RTO "
                          "times of about 28 (mean of PJM, MISO, CAISO, NYISO, ISO-NE centrals) leaves a gap of 0.19; "
                          "central 0: no measured effect of past reforms and s.228(d) (R4's 0.10 = adoption 0.5 x 0.19 "
                          "is a row in Sim 3); high rounds 0.19 up for the extra decision points current law "
                          "keeps. The previous ceiling 0.42 compared ERCOT with 2015-19 CAISO/MISO requests, not current "
                          "law]"),
    "ix_rule_month":     (30, 40, 54, "months until Sec.2106/2110 rules affect studies [A; R4: FERC rule within 18 months, "
                          "RTO filings within 24, then review; check: Order No. 2023 (28 Jul "
                          "2023) took 20-24 months to the first compliance orders for CAISO, ISO-NE, NYISO, PJM and SPP, "
                          "each accepted in part with further filings; filings at 24 months under s.228 plus 11-14 months "
                          "to an order gives 35-38]"),
    "build_months":      (None, None, None, "post-IA months to operation: calibrated to LBNL time to COD, not assumed"),
}
A = {k: v[1] for k, v in ASSUMPTIONS.items()}   # central values
# current-law request-to-agreement time for requests from Nov 2026, as a multiplier on the technology median (LBNL,
# 2015+ requests pooled over all regions, 32.9 months for solar) [R4, 19 Dec 2026]: FERC RTOs low / central / high
# (central request -> agreement months over 32.9: PJM 28, MISO 30, CAISO 30, NYISO 30, ISO-NE 24, SPP 14, the CPP's
# 180-day study and one decision point) [J on tariff schedules; no post-Order 2023 cohort has yet signed]; other
# regions from their own 2015+ solar medians over the pooled median [D: region_targets.json]
_RS = RGN["types"]["Solar"]["ia_months_median"]; _PS = LBNL["types"]["Solar"]["ix_median"]
IX_LAW = {"PJM": (0.67, 0.85, 1.20), "MISO": (0.67, 0.91, 1.28), "CAISO": (0.67, 0.91, 1.34), "NYISO": (0.73, 0.91, 1.22),
          "ISO-NE": (0.55, 0.73, 1.09), "SPP": (0.27, 0.43, 0.67),
          **{r: (round(_RS[r] / _PS, 2),) * 3 for r in ("ERCOT", "Southeast", "West")}}
IX_LAW_SIGMA = (0.30, 0.40, 0.55)   # log-sd in cluster RTOs (one restudy caps, one decision point) [J, R4]
# remaining gap between ERCOT and the current-law time of the five RTOs Sec.2106 changes (SPP excluded): the most a
# consolidated process could cut if it brought them to ERCOT's pace [J on D; R4 s.3]
_RTO5 = ("PJM", "MISO", "CAISO", "NYISO", "ISO-NE")
IX_GAP_LAW = {lev: round(1 - IX_LAW["ERCOT"][0] / (sum(IX_LAW[r][j] for r in _RTO5) / 5), 2)
              for j, lev in enumerate(("low", "central", "high"))}
IX_CPP_TEMPLATE = 0.45   # full adoption of SPP's CPP design (~14 months on paper vs ~28): unproven sensitivity [J, R4]

# ---- technologies ---------------------------------------------------------------------------------------------
_eis_all = CEQ["meta"]["all_eis_median_months"]


def _ceq(t, key):
    v = CEQ["types"].get(t)
    return v[key] if v else None


TYPES = {}
for t, d in LBNL["types"].items():
    TYPES[t] = dict(arr=d["arr_per_month"],
                    mw=round(d["mw_built_recent"]) if d.get("n_built_recent", 0) >= MIN_N else (round(d["mw_built"]) if d["n_built"] >= MIN_N else None),
                    ix_med=d["ix_median"] if d["n_ix"] >= MIN_N else 40.0, ix_sigma=d["ix_logsd"] if d["n_ix"] >= MIN_N else 0.5,
                    completion_target=d["completion"], cod_target=d["cod_median"] if d["n_cod"] >= MIN_N else None, ix=True)
TYPES["Offshore wind"]["mw"] = 800        # [A] 3 built projects only; current BOEM projects are 700-1,100 MW
TYPES["Geothermal"]["mw"] = 40            # [A] 10 built projects
# storage includes battery components of hybrid requests [D] LBNL (54.9 requests/month, 117 MW built)
_h = ENGINE["lbnl"]["hybrid_storage"]; _s = TYPES["Storage"]
_s["mw"] = round((_s["arr"] * _s["mw"] + _h["req_per_month_2021_25"] * _h["mw_built_mean"]) / (_s["arr"] + _h["req_per_month_2021_25"]))
_s["arr"] += _h["req_per_month_2021_25"]
# storage completion: v5 raised the target from LBNL's 2000-20 cohort (9.1%) to solar's x the EIA-860M late-stage
# ratio (13.4%) because the backcast ran at 0.37-0.54 of EIA additions. That shortfall came from the 62-month
# post-IA time (below). With the measured 29 months, LBNL's own completion rate gives a backcast of 1.14 (2018-25),
# so Phase 1 returns to the direct measure [D]; the 860M-ratio value is kept for reference.
TYPES["Storage"]["completion_target_lbnl_2000_20"] = TYPES["Storage"]["completion_target"]
TYPES["Storage"]["completion_target_860m_ratio"] = TYPES["Solar"]["completion_target"] * E860M["storage_vs_solar"]
TYPES["Storage"]["completion_target"] = TYPES["Storage"]["completion_target_lbnl_2000_20"]
# storage: the 2015-18 request -> COD cohort (34 projects) predates the battery boom and implied 62 months from IA to
# COD; batteries reaching operation 2022-25 took a median 29 months [D: LBNL, n=49]. Post-IA time is set to that value
# instead of being calibrated (Phase 1).
TYPES["Storage"]["cod_target_lbnl_2015_18"] = TYPES["Storage"]["cod_target"]
TYPES["Storage"]["cod_target"] = None
# ---- demand/policy regimes: requests per technology relative to the 2021-25 mean [D] LBNL ----------------------
# "2025": each technology at its 2025 request rate. 2025 mixes data-center demand (gas x2.1, geothermal x2.2) with
# federal policy (tax-credit phase-outs, actions against wind/solar: solar x0.65, offshore wind x0.1); the data
# cannot separate the two. Transmission and hydro relicensing have no request data and stay at 1.
def _ratio2025(t):
    a = ENGINE["lbnl"]["arrivals_by_year"][t]
    return a["2025"] / (sum(a[str(y)] for y in range(2021, 2026)) / 5)
_hy = ENGINE["lbnl"]["hybrid_storage"]["arrivals_by_year"]
_st = ENGINE["lbnl"]["arrivals_by_year"]["Storage"]
REGIMES = {"2021-25": {}, "2025": {t: _ratio2025(t) for t in ("Gas", "Geothermal", "Offshore wind", "Onshore wind", "Solar")}}
REGIMES["2025"]["Storage"] = (_st["2025"] + _hy["2025"]) / (sum(_st[str(y)] + _hy[str(y)] for y in range(2021, 2026)) / 5)
# "post-OBBBA" (central from Dec 2026): the One Big Beautiful Bill Act (P.L. 119-21, 4 Jul 2025) ends 45Y/48E for
# wind and solar that began construction after 4 Jul 2026 and are placed in service after 2027; storage and geothermal
# keep full credits for construction starting through 2033. Request rates per technology, months 0-26 (to Jan 2029)
# and after, relative to the 2021-25 mean [J on F: LBNL 2025 rates, PJM Cycle 1, MISO DPP-2026, ERCOT 60-day
# application counts 2026, post-OBBBA build forecasts (BNEF, WoodMac/SEIA, REPEAT, CEEPR, Rhodium); research note
# R5, 19 Dec 2026]. "2021-25" (credits as before) and "2025" stay as sensitivities.
def _pw(a, b):
    return [(0, a), (26, b)]
_OBBBA = {   # technology: ((2027-28, 2029+) low, central, high)
    "Solar": ((0.40, 0.35), (0.50, 0.50), (0.70, 0.85)), "Onshore wind": ((0.50, 0.35), (0.75, 0.60), (0.95, 0.90)),
    "Offshore wind": ((0.0, 0.0), (0.0, 0.10), (0.10, 0.50)), "Storage": ((0.60, 0.55), (0.80, 0.75), (1.0, 1.0)),
    "Gas": ((1.8, 1.2), (2.5, 2.0), (3.5, 3.0)), "Geothermal": ((1.0, 1.0), (2.0, 2.0), (3.0, 3.0))}
for _k, _lab in enumerate(("post-OBBBA-low", "post-OBBBA", "post-OBBBA-high")):
    REGIMES[_lab] = {t: _pw(*v[_k]) for t, v in _OBBBA.items()}
# sensitivity: credits restored for requests from Feb 2029 (month 27; a new Congress from Jan 2027 cannot restore them
# without the President's signature before then: H.R. 7977 and the American Energy Dominance Act did not pass) -
# post-OBBBA request rates to month 27, then wind and solar at their 2021-25 rates with full credits [J; research note credits_pipeline]
RESTORE_MONTH = 27
# US gas capacity that turbine supply allows to reach operation, GW per model year (Nov-Oct; year k ~ calendar
# 2027+k), low / central / high; held at the last value after 2032 [research note docs/research/gas_turbines.md]
GAS_CAP_GW = {"low": (7, 12, 15, 15, 15, 15), "central": (12, 24, 31, 35, 38, 39), "high": (18, 31, 39, 45, 50, 53)}
REGIMES["post-OBBBA, restored 2029"] = {t: ([(0, v[1][0]), (26, v[1][1]), (RESTORE_MONTH, 1.0)] if t in ("Solar", "Onshore wind", "Offshore wind")
                                             else REGIMES["post-OBBBA"][t]) for t, v in _OBBBA.items()}   # gas, storage, geothermal unchanged
# value of a request that will not get the credit, relative to calibration (2000-20 cohorts mostly had PTC/ITC)
# [J: R5; low/central/high], with the share of seeded projects holding a signed agreement that are safe-harbored
# (begun construction by 4 Jul 2026: about 170-190 GWac solar of 256 GW with an IA; wind 16-23 of 76 GW) [F-2/J]
# `safe_noia`: seeded projects without a signed agreement that also began construction by 4 Jul 2026. Oregon
# Environmental Council v. IRS (D.D.C. 25-cv-4400, 6 Jun 2026) vacated Notice 2025-42, so the 5% physical-work
# safe harbor of the earlier notices stayed open to the deadline; no appeal was filed [F: ECF 50; J for the shares].
# Storage: Notice 2026-15 (12 Feb 2026) applies the FEOC material-assistance rules to storage beginning construction
# after 2025, so new storage requests carry `feoc` from month 0 and the phase-down value from month 50 [F/J].
CREDIT_LOSS = {"Solar": dict(value=(0.6, 0.85, 1.0), safe=0.70, safe_noia=0.15, from_month=0),
               "Onshore wind": dict(value=(0.15, 0.35, 0.7), safe=0.25, safe_noia=0.10, from_month=0),
               "Offshore wind": dict(value=(0.15, 0.35, 0.7), safe=0.25, safe_noia=0.0, from_month=0),
               "Storage": dict(value=(0.8, 0.9, 1.0), safe=1.0, safe_noia=1.0, from_month=50, feoc=0.95)}
# Sec.1105 reading (new NEPA 106(a)(5)): share of projects by region sited in a state with a NEPA-like review
# statute (CA CEQA, NY SEQRA, WA SEPA, MA MEPA, MN MEPA, MT MEPA) [J: state lists from CEQ's state-NEPA page, weighted
# roughly by where the region's queue sits]; used only in Sim 1's functional-equivalence row (`fe_1105`)
# continuity safe harbor: construction start year of safe-harbored wind/solar (2024, 2025, by 4 Jul 2026) [J: no public
# split; research note credits_pipeline, Dec 2026] and the model month at the end of the fourth calendar year after it
CONT_START_SHARE = (0.10, 0.50, 0.40)
CONT_DEADLINE = (26.0, 38.0, 50.0)           # end-2028, end-2029, end-2030 (month 0 = Nov 2026)
FILE_1402 = 1.1 + 280 / 30.4   # model month of the first Sec.1402 filing for EA/EIS permits (enactment 3 Dec 2026 + 280 days)
STATE_SEPA = {"CAISO": 1.0, "NYISO": 1.0, "ISO-NE": 0.5, "West": 0.3, "MISO": 0.1}
CREDIT_REGIMES = ("post-OBBBA-low", "post-OBBBA", "post-OBBBA-high", "post-OBBBA, restored 2029")
# completion with the dial (no value structure): from a value multiplier, using the grid agents' value-cost fit
# [J: R5's approximation from data/grid_targets.json]: value x (0.3, 0.5, 0.8, 1) -> completion x
CREDIT_COMPL = {"x": [0.0, 0.3, 0.5, 0.8, 1.0], "ISO": [0.0, 0.65, 0.80, 0.94, 1.0], "non-ISO": [0.0, 0.49, 0.68, 0.89, 1.0]}
TYPES["Transmission"] = dict(arr=2.0, mw=0, ix=False, completion_target=None, cod_target=None, ix_med=0, ix_sigma=.5)  # [A] arrivals
TYPES["Hydro relicense"] = dict(arr=2.5, mw=50, ix=False, completion_target=None, cod_target=None, ix_med=0, ix_sigma=.5)  # [A]

_n = NEXUS["types"]
_WHCP = _load("wind_hcp_targets.json")["hcp_share_MW"]   # [D] wind HCPs (ESA s.10 permits with NEPA), none overlap other hooks
for t, ty in TYPES.items():
    ty["nex"] = sum(_n[t]["combined_net"]) / 2 if t in _n else (0.6 if t == "Transmission" else 1.0)   # [D] / [A] transmission / statute hydro
    ty["nex_range"] = tuple(_n[t]["combined_net"]) if t in _n else ((0.4, 0.8) if t == "Transmission" else (1.0, 1.0))
    if t == "Onshore wind":
        ty["nex"] += _WHCP; ty["nex_range"] = tuple(x + _WHCP for x in ty["nex_range"])
    ty["eis_target"] = _ceq(t, "eis_per_year") or 0.0        # [D] CEQ final EISs/yr 2015-24
    m, n_all = _ceq(t, "median_months_noi_to_feis"), _ceq(t, "n_all") or 0
    ty["eis_med"] = m if (m and n_all >= 10) else _eis_all  # [D] CEQ by technology if n >= 10, else all EISs (37 mo)
    _bm = BLM["median_months"].get(t, {})                   # [D] BLM ePlanning medians where n >= 20, else DOE EA 12 / USFS CE 4
    ty["ea_med"] = _bm["EA"]["median"] if _bm.get("EA", {}).get("n", 0) >= 20 else 12.0
    ty["ce_med"] = _bm["CE"]["median"] if _bm.get("CE", {}).get("n", 0) >= 20 else 4.0
    # Sec.2213 eligible projects (Energy Act of 2020 s.3101(4), with "or store" added by Sec.2213(d)): wind, solar,
    # geothermal and storage on federal land. Only the federal-land share of the nexus files a FLPMA right-of-way;
    # the rest of the nexus (federal balancing areas, Corps permits, RUS, wind HCPs) keeps the generic intake [D]
    ty["pub"] = t in ("Solar", "Onshore wind", "Geothermal", "Storage")
    if ty["pub"]:
        _f = FED["types"][t]
        _land = (_f["federal_land_share_MW_buf0"] + _f["federal_land_share_MW_buf1000"]) / 2
        ty["land_frac"] = min(1.0, _land / ty["nex"])     # share of the nexus that is a federal-land right-of-way
    else:
        ty["land_frac"] = 0.0
    ty["nonnepa"] = t == "Hydro relicense"
# gas: federal nexus is mostly Corps individual permits (28 of 33 points), each with a Corps EA [D]
TYPES["Gas"]["ea_share_nonEIS"] = min(1.0, _n["Gas"]["corps_individual_net"] / TYPES["Gas"]["nex"])
for _t, _g in (("Solar", "Renewable"), ("Onshore wind", "Renewable"), ("Offshore wind", "Renewable"), ("Geothermal", "Renewable"),
               ("Storage", "Renewable"), ("Transmission", "Transmission")):   # [D] energy-specific suit rates
    TYPES[_t]["lit_ea_data"] = BLM["lit_rate"][_g]["lit_ea"]; TYPES[_t]["lit_ce_data"] = BLM["lit_rate"][_g]["lit_ce"]
TYPES["Gas"]["ea_med"] = ENGINE["corps"]["standard_permit"]["median_months"] + 2   # [D] 5.7 mo notice->decision, +2 pre-notice [A]

# EIS litigation rates [D] Bennon & Wilson 2023 / RFF (solar ~2/3, wind .38, transmission .31, pipelines .50, geo 1/3)
LIT_EIS = {"Solar": .45, "Onshore wind": .40, "Offshore wind": .60, "Gas": .50, "Geothermal": .33, "Transmission": .31,
           "Hydro relicense": .20, "Storage": .20}   # offshore wind, hydro, storage [A]
for t in TYPES:
    TYPES[t]["lit_eis"] = LIT_EIS[t]

# ---- courts [D] nepa_case_targets.json (1,821 NEPA cases 2001-22) ---------------------------------------------
CHALLENGERS = ["National NGO", "Local group / residents", "Tribe", "State / local government", "Business"]
COURT_GROUP = {"Solar": "Renewable", "Onshore wind": "Renewable", "Offshore wind": "Renewable", "Geothermal": "Renewable",
               "Storage": "Renewable", "Gas": "Fossil infrastructure", "Transmission": "Transmission", "Hydro relicense": "Hydro"}
_g = CASES["by_group"]
CHALLENGER_MIX = {t: [_g[COURT_GROUP[t]]["lead_mix"][c] for c in CHALLENGERS] for t in TYPES}
for t, m in CHALLENGER_MIX.items():          # renormalise (unmapped lead types dropped)
    s = sum(m); CHALLENGER_MIX[t] = [x / s for x in m]
WIN = {t: _g[COURT_GROUP[t]]["challenger_win"] for t in TYPES}                    # P(challenger wins NEPA claim)
WIN_REL = [CASES["by_lead_challenger"][c]["win_rel"] for c in CHALLENGERS]
LATE_SHARE = [CASES["by_lead_challenger"][c]["share_filed_after_150_days"] for c in CHALLENGERS]
INJ = CASES["energy"]["injunction_share"]                  # 9.5% of energy cases
VAC = CASES["energy"]["vacatur_share_of_remands"]          # 69% of energy remands are with vacatur
LIT_MONTHS = ENGINE["cases"]["months_in_litigation"]["district_energy"]["median_months"]   # 12.8
TRUNC_LOSS = 1.6   # [A] relative odds that a truncated review loses in court (no data)

# ---- executive halts: P(halted | hostile turnover, permitted, not online) -------------------------------------
# yearly halt hazard on permitted projects not yet online with a federal nexus, while an administration hostile to
# the technology holds office [F/J: 2025-26 record over ~1.9 years, R1: offshore all ~10 permitted projects hit (13
# events); onshore wind 1 revocation of ~15-30; solar and storage 0 of 40+ (rule of three <= 0.04/yr)]. Gas: the old
# per-term 0.03 as a yearly hazard. Applied over the sitting administration (to Jan 2029) and each later hostile term.
HALT_YR = {"Offshore wind": 0.5, "Onshore wind": 0.03, "Solar": 0.005, "Storage": 0.0, "Transmission": 0.005,
           "Gas": 0.0076, "Geothermal": 0.0, "Hydro relicense": 0.0}
ADMIN_HOLD = {"Solar": 0.35, "Onshore wind": 0.7, "Offshore wind": 1.0, "Storage": 0.15}   # [J, R1]
TERM = 48
HALT = {"Offshore wind": .8,   # [D] 2025: stop-work orders on all five projects under construction
        "Solar": .05, "Onshore wind": .10, "Storage": .01, "Gas": .03, "Transmission": .03, "Geothermal": 0, "Hydro relicense": 0}  # [A]
RENEWABLE_SIDE = ("Solar", "Onshore wind", "Offshore wind", "Storage", "Transmission")

# ---- reporting ------------------------------------------------------------------------------------------------
GROUPS = {"Renewable (new)": ["Solar", "Onshore wind", "Offshore wind", "Geothermal"],
          "Renewable (retained hydro)": ["Hydro relicense"], "Fossil (gas)": ["Gas"], "Storage": ["Storage"]}
CF = {"Solar": .24, "Onshore wind": .34, "Offshore wind": .42, "Gas": .56, "Geothermal": .70,   # [D] EIA EPM 2023-24;
      "Hydro relicense": .36, "Storage": 0.0, "Transmission": 0.0}                              # offshore [A] NREL ATB
GEN = [t for t, v in TYPES.items() if v["ix"]]
POLITICS = {"random (default)": None, "always hostile to renewables": ["renew"] * 4, "always hostile to fossil": ["fossil"] * 4}
UTILITY_OWNED = {t: FED["types"][t]["utility_owned_share_MW"] for t in GEN}   # [D] EIA-860, new MW 2015-25

# ---- grid agents (Phase 2, baaja/grid.py): used only when p['grid'] == 'agents' -------------------------------
_K = _load("grid_targets.json")["kappa"]["by_region"]
# [D] MISO, SPP and PJM: the three cluster markets with many connected GW and a rise in cost between 2010-17 and 2018+
# requests. NYISO (-3.2, 2.8 GW connected) and the Southeast (-2.8) give a negative growth rate, and the West (21.9,
# 3.7 GW over a 183 GW fleet) an implausibly large one, so they are not used. The low end is 0 (no growth in cost with
# capacity signed), because three regions cannot pin the rate down. ERCOT is set to 0 in grid.py: it does not allocate
# network upgrades to generators (data/grid_targets.json, cost note).
_K3 = sorted(_K[r]["kappa"] for r in ("MISO", "SPP", "PJM"))
KAPPA = [0.0, _K3[1], _K3[2]]                                        # low, central (median of 3), high (PJM)

# (low, central, high, note). Current-law behaviour (vary in both runs of a pair) and bill design (BAAJA only).
GRID_LAW = {
    "entry_wait_elast": (0.0, 0.3, 1.0, "elasticity of new requests to the published wait for a study result"),
    "scarcity_beta":    (0.0, 1.0, 3.0, "developer value and entry rise by exp(beta x change in the region's projected "
                         "capacity shortfall as a share of peak demand, 4 years ahead)"),
    "kappa":            (round(KAPPA[0], 2), round(KAPPA[1], 2), round(KAPPA[2], 2),
                         "growth of network-upgrade cost with capacity signed, per share of the regional fleet [D: LBNL "
                         "cost data, 2018+ vs 2010-17 requests; central = median of MISO, SPP, PJM, high = PJM, low = 0; "
                         "not ERCOT]"),
    # re-study round [D: SPP DISIS results workbooks, 9 clusters 2016-23, postings 2020-26; data/spp_restudy.json]
    "restudy_rho":      (0.0, 0.1, 0.6, "re-study: cost change for remaining requests per unit withdrawn MW share above "
                         "SPP's median (0.45), on top of SPP's request-level changes [D: SPP, slope of cluster cost ratio "
                         "on withdrawn share through the origin, 0.11, s.e. about 0.8; zero not excluded]"),
    "restudy_scale":    (0.5, 1.0, 1.5, "re-study: scale on the request-level log change in upgrade cost, drawn from "
                         "SPP's changes from Phase 2 to the latest posting [D: data/spp_restudy.json, 325 requests; "
                         "median -0.17, 10th and 90th percentiles -2.85 and +0.51]"),
    "restudy_months":   (8, 17, 29, "months from the first complete study result to the agreement in cluster regions "
                         "under the current process [D: SPP, Phase 2 to the latest restudy posting, censored, median of "
                         "8 clusters 16.8, high 28.7 (SPP's active-queue file gives no agreement dates); low 8 = Order "
                         "No. 2023's pro forma 150-day cluster restudy plus 90-day facilities study]"),
    "q_min_law":        (0.10, 0.25, 0.40, "Order No. 2023 readiness deposits and withdrawal penalties: share of "
                         "would-be requests kept out (least likely to complete), FERC-jurisdictional providers, current "
                         "law [J on F, R4: exits before the first study PJM Cycle 1 ~12-22%, MISO DPP-2023 ~50%, SPP 2024 >30%, CAISO "
                         "C15 -53%, discounted for exits already counted as dated withdrawals]"),
    "screen_cpp_law":   (0.25, 0.30, 0.40, "SPP's Consolidated Planning Process (current law from 1 Mar 2026): share of "
                         "requests its non-refundable security and withdrawal forfeiture keep out, inclusive of q_min_law "
                         "[J; same design as Sec.2106(a)(3), so the same central as screen_2106, but a separate "
                         "current-law parameter so the bill's screen never reaches SPP]"),
    "tx_hosting_gw":    (0.5, 1.5, 3.0, "GW of interconnection room added by one transmission project"),
}
GRID_BILL = {
    "adopt_corr_2106":    (0.3, 0.7, 0.95, "Sec.2106(d): probability that one FERC strictness draw decides adoption in "
                           "every RTO at once (Order No. 2023 compliance outcomes were alike across RTOs) [D: all six first Order 2023 and Order 845 compliance orders were 'partially complies', p=0.031 under "
                           "independence; posterior median 0.70-0.79, 5th pct 0.20-0.35; research note interconnection, Dec 2026]; 0 = independent per RTO (previous specification)"),
    "sdp_gap_2106":       (3.0, 5.0, 8.0, "Sec.2106 single decision point: months from the first study result to "
                           "signing (s.228(a)(3)(C) total-cost step) [D: ERCOT median 4.2 after full study (n=95), ISO-NE ~5 from interim report, PJM TC1 3-5, MISO tariff 5.5-8.5, SPP CPP 2-6.5; was 4/6/8]"),
    "adopt_2106":         (0.0, 0.5, 1.0, "Sec.2106(d): probability that an RTO's process changes rather than being "
                           "found compliant, drawn per RTO [A; check: under Order No. 2023 FERC accepted each of the five "
                           "RTO filings only in part and required further filings, so outcomes were alike across "
                           "RTOs; independence per RTO understates that]"),
    "planned_share_2106": (0.25, 0.5, 0.9, "Sec.2106(a)(2): share of requests able to use a published location"),
    "screen_2106":        (0.25, 0.30, 0.50, "Sec.2106(a)(3): share of requests that non-refundable security and withdrawal "
                           "penalties keep out, inclusive of current law's q_min_law (increment 0 / 0.05 / 0.25) [R4], those least likely to complete within their technology and region [A; check: "
                           "LBNL 12-month withdrawal shares of 2015-19 requests in FERC RTOs run 0.14 (SPP) to 0.58 "
                           "(CAISO), median about 0.3; Johnston, Liu and Yang find deposits deter mainly such quick "
                           "leavers]"),
    "lag_2106":           (0.0, 0.5, 1.0, "Sec.2106(a)(3): months a developer holds its queue position after an "
                           "adverse study result, relative to current law, with a single decision point and withdrawal "
                           "penalties (0 = leaves at once)"),
    "fee_mult_2106":      (0.8, 1.0, 1.5, "Sec.2106(a)(2): fixed fee as a multiple of the region's expected (mean) "
                           "upgrade cost, zero-cost requests included; 1 = the fee recovers expected upgrade cost"),
    "g_2110":             (0.0, 0.0, 0.25, "Sec.2110: study throughput gain (rulemaking with no target)"),
    "hosting_2109":       (0.0, 0.1, 0.3, "Sec.2109: extra hosting room per transmission project (advanced "
                           "transmission technologies)"),
}
GRID_BASE = dict(grid="exogenous", grid_cal=None, region_by_year=False, entry_max=2.0, scarcity_ahead=48,
                 value_a=True,      # a share 1 - a of requests with a study result do not complete at any cost [D: LBNL
                                    # P(complete | cost) = a x P(value >= cost); ISO 0.77, non-ISO 0.49]
                 planned_tx=1.0,    # current-law regional transmission portfolios approved by 2025, as hosting room in
                                    # both runs [D: data/planned_tx.json]; 0 = left out (Sim 7 sensitivity)
                 # current-law entry screen (Order No. 2023 deposits and withdrawal penalties) is a GRID_LAW
                 # assumption, q_min_law
                 q_abs_2106=0.0,    # previous absolute Sec.2106 screen (min P(cost <= value) to enter): sensitivity only
                 planned_tx_scope="miso",   # approved transmission counted as hosting room: "miso" (LRTP, central) or
                                            # "all" (with SPP's 2025 ITP and PJM's 2025 RTEP; sensitivity)
                 screen_rank="completion",  # Sec.2106 screen ranks by chance of completing; "value" = value only
                 sdp_scope_2106="all",      # requests that skip the re-study round: "all" new requests in an adopting
                                            # RTO, or "planned" (published locations only), or "cpp" (SPP's model:
                                            # every new request pays a fixed per-MW network charge known before entry,
                                            # its own POI cost is known at the single decision, no re-study)
                 cpp_gen_share=1.0,         # "cpp" reading: fixed charge as a multiple of the region's median network
                                            # cost (times fee_mult_2106); 1 = SPP's GRID-C level (below)
                 cpp_fee_base="median",     # "median" network cost (central) or "mean" allocated network cost
                 cpp_law=("SPP",),          # regions whose current law is a consolidated planning process (SPP since
                                            # 1 Mar 2026, FERC ER26-414) [D]; () = the pre-2026 process (sensitivity)
                 cpp_law_gen_share=1.0,     # SPP current law: preliminary GRID-C (ERIS, mean of 5 subregions, $72/kW,
                                            # SPP ICS overview Nov 2026) over the model's median SPP network cost,
                                            # 0.824 x $87/kW = $72/kW: 1.00 [D]
                 cpp_law_2106="compliant",  # FERC finds a CPP region compliant under s.228(d): Sec.2106 changes nothing
                 sdp_cost_2106=False,       # True: the re-study cost change still applies under the single decision
                 sdp_sign_2106="first",     # single decision point: sign at the first result ("first") or at the
                                            # current-law agreement date, after the re-study ("agreement")
                 adopt_only=None,           # case studies: list of RTO names where the Sec.2106 design applies
                 restudy_extra=None,        # case studies: {region: months} added between the calibrated agreement
                                            # date and the agreement under the current process (longer re-study)
                 restudy_q=None,            # case studies: percentiles (0..100) of the re-study log cost change, in
                                            # place of SPP's (e.g. PJM TC1, data/pjm_tc1.json)
                 hazard_pause_ia=False,     # True: no background withdrawal between first result and agreement
                 **{k: v[1] for k, v in GRID_LAW.items()},
                 grid_2106=False, grid_2110=0.0, grid_2109=0.0,
                 **{k: v[1] for k, v in GRID_BILL.items() if k not in ("g_2110", "hosting_2109")})
GRID_LEVERS = dict(grid_2106=True, grid_2110=GRID_BILL["g_2110"][1], grid_2109=GRID_BILL["hosting_2109"][1])
LEVER_KEY = {"g_2110": "grid_2110", "hosting_2109": "grid_2109"}

# ---- scenarios -------------------------------------------------------------------------------------------------
BASE = dict(T=T, turnovers=TURNOVERS, n_scale=1.0, seed_queue=True, arrivals=None, start_year=2026,
            hazard=None, build=None, p_eis=None, nex_mult=1.0,
            ea_share_nonEIS=A["ea_share_nonEIS"], intake_pub=A["intake_pub"], intake_oth=A["intake_oth"],
            intake_pub_logsd=MLRSF["log_sd"],
            nonnepa_hydro=A["nonnepa_hydro"], esa_months=3.0, esa_share=0.25, regime="post-OBBBA",
            credit_value={t: v["value"][1] for t, v in CREDIT_LOSS.items()},   # used only in CREDIT_REGIMES
            intake_pub_2213=None, nonnepa_hydro_1202=None,    # BAAJA overrides (None = current-law value applies)
            comply_2213=A["comply_2213"],                     # only matters when intake_pub_2213 is set
            storage_2213=False,       # Sec.2213(d) "or store": standalone batteries arguably do not "use wind, solar,
                                      # or geothermal energy to store energy" [R3]; True = high case
            lit_ea=A["lit_ea"], lit_ce=A["lit_ce"], lit_data_mult=A["lit_data_mult"], p_kill_vac=A["p_kill_vac"], remand_months=A["remand_months"],
            delay_weight=A["delay_weight"], p_cont=A["p_cont"], gas_cap=A["gas_cap"], halt_len_build=A["halt_len_build"], halt_len_pre=A["halt_len_pre"],
            p_kill_build=A["p_kill_build"], p_kill_pre=A["p_kill_pre"], halt_mult_off=A["halt_mult_off"],
            halt_mult_other=A["halt_mult_other"],
            # current law: no BAAJA levers
            deadline_bind_law=A["deadline_bind_law"], deadline_slack_law=A["deadline_slack_law"],   # FRA 2023, current law
            deadline_bind=0.0, deadline_slack=A["deadline_slack"], clock_from_complete=False,       # Sec.1106 (BAAJA)
            intake_pub_eis=A["intake_pub_eis"], intake_agency_share=A["intake_agency_share"], gas_404=0.0,
            ce_shift=0.0, recond_ce=0.0, geo_ce=0.0, ce_cap=None, ce_cap_bind=None, fe_1105=0.0,
            court="current", late_adapt=A["late_adapt"], exhaust_injury=A["exhaust_injury"], suit_payoff=1.0,
            inj_nonNEPA=A["inj_nonNEPA"], lit_months=LIT_MONTHS, halt_mult=1.0, halt_mult_build=None,
            nepa_win_mult=A["nepa_win_mult"], nepa_suit_mult=A["nepa_suit_mult"],   # court baseline (Seven County)
            nepa_vac_mult=A["nepa_vac_mult"], nepa_inj_mult=A["nepa_inj_mult"],     # remedies (vacatur, injunction)
            vac_nonNEPA=A["vac_nonNEPA"], claim_nonNEPA=A["claim_nonNEPA"],          # remedies BAAJA leaves intact
            remand_months_baaja=A["remand_months_baaja"], inj_months_baaja=A["inj_months_baaja"],
            read_2213="eis", intake_2213_other=None,   # Sec.2213 reading: "eis" (the text, central) or "all" (high case)
            # current administration to Jan 2029 (forward runs): delays and halts on wind, solar and storage
            admin_until=26, admin_types=("Solar", "Onshore wind", "Offshore wind", "Storage"),
            admin_delay=A["admin_delay"], admin_hold_mult=A["admin_hold_mult"], admin_faa_delay=A["admin_faa_delay"],
            win_1402=0.0, lit_1402=A["lit_1402"], admin_1403=1.0,   # BAAJA levers (Sim 4); current law: no 1402 claims
            overdue_months=12.0, overdue=None,          # overdue: calibrated per technology
            ix_cut=0.0, ix_cut_rto=0.0, ix_rule_month=A["ix_rule_month"],   # all providers / RTO-ISO only
            ix_law_level=A["ix_law_level"],    # current-law study time from Nov 2026 by region (IX_LAW); None = 2015+
            harm_w={"CE": 0.0, "EA": 0.3, "EIS": 1.0}, harm_mw_transmission=300, **GRID_BASE)

# calibration targets come from 2000-25 data (LBNL cohorts, CEQ EISs, EIA additions): fit under that era's conditions,
# not the Dec 2026 current law (credits as before, no 2026-29 administration window, 2001-22 court rates, 2015+
# study times, no Order No. 2023 screen)
CAL_ERA = dict(regime="2021-25", admin_until=0, deadline_bind_law=0.0, ix_law_level=None, nepa_win_mult=1.0, nepa_vac_mult=1.0,
               nepa_inj_mult=1.0, nepa_suit_mult=1.0, q_min_law=0.0, gas_cap=None)
LEVERS = {   # BAAJA, central values, grouped by simulation
    "permitting": dict(deadline_bind=A["deadline_bind"], deadline_slack=A["deadline_slack"], clock_from_complete=True,
                       gas_404=A["gas_404"], ce_shift=A["ce_shift"], recond_ce=A["recond_ce"], geo_ce=A["geo_ce"],
                       intake_pub_2213=A["intake_pub_baaja"], nonnepa_hydro_1202=A["nonnepa_hydro_baaja"], esa_months=2.0, ce_cap=12),
    "litigation": dict(court="baaja", suit_payoff=A["suit_payoff"], lit_months=A["lit_months_baaja"]),
    "grid": dict(ix_cut=A["ix_2110"], ix_cut_rto=A["ix_2106"], **GRID_LEVERS),   # dials (exogenous) / structure (agents)
    "certainty": dict(halt_mult=A["halt_mult_1401"], halt_mult_build=A["halt_mult_1401_build"], win_1402=A["win_1402"], lit_1402=A["lit_1402"], admin_1403=A["admin_1403"]),
}
BAAJA = {k: v for d in LEVERS.values() for k, v in d.items()}
CAL_BASE = dict(BASE, **CAL_ERA)
