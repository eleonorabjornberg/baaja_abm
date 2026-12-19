# Deadline compliance (FRA 2023 and Sec.1106) and FAA/DoD clearance for onshore wind

Research note, 19 Dec 2026. The repo was not edited. Downloaded data is in
`/tmp/claude-0/-home-user/00dd3974-5845-56d0-a07d-49d6a490e0dd/scratchpad/research/dl_deadlines_faa/`, and the scripts are in
`/tmp/claude-0/-home-user/00dd3974-5845-56d0-a07d-49d6a490e0dd/scratchpad/research/scripts/`.

## Summary of proposed values

| parameter | now (low/central/high) | proposed | basis |
|---|---|---|---|
| `deadline_bind_law` | 0.00 / 0.10 / 0.25 | **0.00 / 0.05 / 0.30** | Measured. EISs past 24 months are not ended faster than before the FRA (7/30 end by month 32, against 26-34% before). The high end allows for the all-EIS shift in P(<=32 mo). |
| `deadline_bind` (Sec.1106) | 0.20 / 0.40 / 0.70 | **0.10 / 0.30 / 0.55** | Judgment. No data measures this directly. The decomposition below uses FRA petition use, FAST-41 and Signal Peak. |
| `admin_faa_delay` | 2 / 6 / 12 | **1 / 3 / 6** months | Measured from FAA OE/AAA wind-turbine cases 2019-26 (throughput deficit and cohort survival), plus the DoD freeze dates in the D. Or. opinion. |

---

## Task 1: deadline compliance

### Data used

1. **EPA EIS database (e-NEPA).** I scraped every EIS filed with a Federal Register date from 1 Jan 2023 to 19 Dec 2026: 768 records, 753 with an NOI date. Each record's detail page gives "Issuance of Notice of Intent to Prepare an EIS". The search is at https://cdxapps.epa.gov/cdx-enepa-II/public/action/eis/search, and the detail pages are at `.../eis/details?eisId=N`. Files: `dl_deadlines_faa/enepa/enepa_eis_2023_2026.csv`, `finals_analyzed.csv`, `draft_to_final.csv`.
   - Check: e-NEPA finals in 2024 give 41% at or under 24 months. That matches CEQ's 2024 figure exactly ("approximately 41 percent").
2. **CEQ EIS Timeline Data 2010-2024** (the repo's source): https://nepa.gov/sites/default/files/documents/CEQ_EIS_Timeline_Data_2024_1_13_2025.xlsx. It ends at FEIS dates in Dec 2024, so it holds no post-FRA EIS that could have passed the 2-year mark. The repo's `ceq_electricity_eis.csv` has the same limit. I used it only as the pre-FRA baseline.
3. **CEQ Reports to Congress on missed deadlines (NEPA s.107(h)):**
   - 2025 report (17 Jun 2025): https://nepa.gov/sites/default/files/documents/NEPAMissedDeadlinesTransmittaltoCongress.pdf, with Appendix A at https://nepa.gov/sites/default/files/documents/AttachmentACompiledDataMissedDeadlines.pdf
   - 2026 report (2 Dec 2026): https://nepa.gov/reports-publications/2026-report-congress-missed-deadlines, with the letter, App. A and App. B PDFs linked there.
4. **Permitting Council quarterly performance reports** FY24Q4-FY26Q2 and the FY2024 and FY2025 Annual Reports (permitting.gov URLs in the table below).
5. **Signal Peak Energy v. Haaland**, No. 1:24-cv-00366 (D.D.C.), order of 21 Aug 2024 (https://earthjustice.org/wp-content/uploads/2024/08/2024-08-21-doc.-44-order-on-motions-granting-motion-to-dismiss.pdf). Also CRS R48717 (Sept 2025) and OSMRE's Bull Mountains FEIS/ROD notice (90 FR, 9 Jun 2025: https://www.govinfo.gov/content/pkg/FR-2025-06-09/html/2025-10413.htm).
6. **Statute:** 42 USC 4336a(g) (https://www.law.cornell.edu/uscode/text/42/4336a).
   - (g)(2): the agency may extend "in consultation with the applicant".
   - (g)(3)(B): the court "shall set a schedule and deadline ... as soon as practicable, which shall not exceed 90 days ... unless the court determines a longer time period is necessary".
   - So current law already has a sponsor petition and a court order. Sec.1106 adds the sponsor-consent requirement and mandatory injunctive relief.

### (a) Share of EISs finished within 2 years, since June 2023

The clock is measured from the NOI. The statute runs it from the *sooner* of the NOI, the EIS determination or right-of-way completeness, so these figures **overstate** compliance for federal-land projects.

**Finals by year of FEIS publication (e-NEPA, finals with an NOI date, adoptions included):**

| FEIS year | n | median months NOI→FEIS | share ≤24 mo | energy n | energy median | energy ≤24 mo |
|---|---|---|---|---|---|---|
| 2023 | 90 | 32.3 | 0.32 | 28 | 26.1 | 0.46 |
| 2024 | 135 | 27.4 | 0.41 | 27 | 28.6 | 0.33 |
| 2025 | 88 | 23.9 | 0.52 | 29 | 18.4 | 0.69 |
| 2026 (to 19 Dec) | 108 | 27.6 | 0.41 | 30 | 20.1 | 0.53 |

"Energy" is a keyword and agency classifier: solar, wind, transmission, nuclear, hydro, LNG, pipelines, and the agencies BOEM, FERC, NRC, WAPA and BPA. Energy finals in 2025-26 are mostly NRC license renewals and FERC LNG/hydro, which are fast. The slow ones are BLM solar and transmission and TVA projects.

**Post-FRA NOI cohort, followed through Dec 2026.** Unit: EISs whose draft was filed in 2023-26. Each draft was matched to its final (same lead agency, NOI within 400 days, title Jaccard ≥0.34). Pending EISs stay in the denominator.

| cohort | n | final by now | ≤24 mo | ≤30 mo | ≤36 mo | no final yet |
|---|---|---|---|---|---|---|
| NOI 3 Jun 2023 - 30 Jun 2024, all | 97 | 73 | 58% | 68% | 71% | 24 |
| same, energy | 22 | 17 | 64% | 68% | 73% | 5 |
| NOI 3 Jun 2023 - 19 Dec 2024, all | 117 | 88 | 59% | 69% | 72% | 29 |
| same, energy | 30 | 25 | 70% | 77% | 80% | 5 |
| Pre-FRA baseline: CEQ, NOI 2015-19 (completed EISs only) | 375 | 375 | 37% | n/a | n/a | n/a |
| same, energy | 73 | 73 | 48% | n/a | n/a | n/a |

Selection caveat: the cohort requires a draft. A Federal Register API title search finds about 120 EIS NOIs from Jun 2023 to Dec 2024, against 117 in the cohort. The bias toward fast reviews is therefore probably modest, but it cannot be signed off. The CEQ baseline is biased the other way: it holds completed EISs only.

**EAs.** No government-wide denominator exists, so the share of EAs finished within 1 year cannot be computed.
- Agencies self-reported 153 missed EAs (3 Jun 2023 - 3 Jun 2025) and 164 (4 Jun 2025 - 3 Jun 2026). The Corps Regulatory program accounts for 85 and 102 of these.
- Energy-relevant missed EAs in 2026:
  - BLM Dodge Flat Solar II and Socorro Solar, both "Administrative Review"; Socorro is now estimated for "Spring 2027".
  - BOEM California Offshore Wind and Beacon Wind.
  - Reclamation, APS Queue 317 interconnection for the Painted Desert Power Project: deadline 21 Dec 2026, estimate "mid-September 2029".
- BLM ePlanning energy EAs have medians of 4-6 months (repo `blm_eplanning_targets.json`), so the 1-year EA clock rarely binds for energy.

### (b) What happens past the deadline: cut, or just missed?

**1. Agencies extend; they do not cut.**
- The CEQ reports list only **2 EISs (2023-25) and 4 EISs (2025-26)** as missed.
- e-NEPA shows **87 finals published past the deadline** since 3 Jun 2023. The deadline here is NOI+2 years, or 3 Jun 2025 for EISs begun before the FRA, following CEQ's April 2025 guidance. About 29 more post-FRA-NOI EISs are past 24 months with no final.
- Agencies treat a (g)(2) extension as compliance. Only reviews past an *extended* deadline get reported. The CEQ letter says agencies "need not provide a report ... if they had no missed deadlines".
- The four EISs reported missed in 2026 were all left running:
  - Ranegras Plains Energy Center (BLM): "Administrative Review", estimated Aug 2027.
  - Beacon Wind (BOEM): estimated June 2029.
  - Lake Powell/Mead post-2026 operations (Reclamation): July 2026.
  - Nellis AFB master plan: Dec 2025.

**2. Test: is an EIS that has passed 24 months ended faster than before?**

| | over 24 mo | of which final by 32 mo (deadline + 8-mo `deadline_slack_law`) |
|---|---|---|
| post-FRA, NOI 3 Jun 2023 - 19 Apr 2024 (all aged ≥32 mo) | 30 | **7 (23%; Wilson 95% CI ≈ 12-41%)** |
| same, energy | 8 | 2 |
| pre-FRA CEQ, NOI 2015-19 (completed only, biased up) | 237 | 66 (28%) |
| pre-FRA CEQ, NOI 2017-19 | 96 | 33 (34%) |
| pre-FRA CEQ, NOI 2012-15 | 308 | 80 (26%) |

There is no sign that over-deadline EISs are cut to deadline plus slack. The excess over baseline is about -0.05, with the upper end of the CI near +0.13.

**3. Bunching before the deadline is real for all EISs, but not for energy.**
- Among EISs taking more than 18 months, observed within 42 months:
  - 18-24 months: 51% post-FRA (n=51) against 33% for the CEQ 2015-19 cohort.
  - 24-30 months: unchanged (29% against 30%).
- Implied model bind at the 32-month cap: (P_post(≤32) − P_pre(≤32)) / P_pre(>32).
  - All EISs: (0.70 − 0.54) / 0.46 = **0.34 ± 0.23**.
  - Energy: (0.65 − 0.70) / 0.30 = **−0.17 ± 0.75** (n=17).
- The all-EIS shift happens before 24 months, which the model's truncation does not represent. It is also confounded by 2025 changes: DOI emergency NEPA arrangements, agency page and time limits, and *Seven County*.

**4. Court enforcement under 107(g)(3).**
- I found one petition in 3.5 years: **Signal Peak Energy v. Haaland** (D.D.C., filed Feb 2024; deadline 2 Dec 2024).
  - The court held the claim "prudentially unripe" because the deadline had not passed and the agency could still extend (order, 21 Aug 2024).
  - OSMRE then issued a combined FEIS/ROD on 9 Jun 2025, about 6 months past the deadline. It used Interior's emergency alternative arrangements, not a court order. The case was dismissed by minute order on 3 Jul 2025 (CRS R48717, p.7).
  - The agency's own schedule had projected May 2026.
- I found no petitions by wind, solar or storage sponsors, though I did not run a PACER search. Against roughly 116 or more over-deadline EISs and 317 reported missed EAs, that is a **petition rate of about 1%**.

### (c) Analogs with enforcement routes

**FAST-41 (Permitting Council oversight, public timetables, dispute elevation, no court order).** Quarterly reports:

| quarter | milestones scheduled | completed | extended/moved past quarter | missed without update | notes |
|---|---|---|---|---|---|
| FY24Q4 | 31 | 23 (20 on time, 3 late) | 8 (2 nonconforming) | n/a | |
| FY25Q1 | 18 | 16 | 2 | 0 | |
| FY25Q2 | 39 | 25 | 9 | 3 | 5 cancelled |
| FY25Q3 | 34 | 7 | 23 | 3 | 4 paused; **5 of 5** requests for >30-day final-date extensions granted; 102 milestone modifications |
| FY25Q4 | 44 | 27 | 12 | 2 | 3 paused/cancelled; 6 extension requests |
| FY26Q1 | 47 | 24 | 13 | 6 | 4 inapplicable/paused |
| FY26Q2 | 41 | 31 | 10 | 4 nonconforming | 3 extension requests, "all granted" |
| **total** | **254** | **153 (60%)** | **77 (30%)** | **~18** | |

Sources (permitting.gov):
- https://permitting.gov/sites/default/files/2025-01/Permitting-Council_FY24Q4-Quarterly-Performance-Report_Signed_508.pdf
- https://permitting.gov/sites/default/files/2025-03/Permitting-Council_FY25Q1-Quarterly-Performance-Report.pdf
- https://www.permitting.gov/sites/default/files/2025-05/Permitting-Council_FY25Q2-Quarterly-Performance-Report.pdf
- https://www.permitting.gov/sites/default/files/2025-09/Permitting-Council_FY25Q3-Performance-Report.pdf
- https://www.permitting.gov/sites/default/files/2025-12/Permitting-Council_FY25Q4-Quarterly-Performance-Report.pdf
- https://www.permitting.gov/sites/default/files/2026-03/Permitting-Council_FY26Q1-Quarterly-Performance-Report_508.pdf
- https://www.permitting.gov/sites/default/files/2026-06/Permitting-Council_FY26Q2-Quarterly-Performance-Report.pdf

The FY2024 Annual Report (https://www.permitting.gov/sites/default/files/2025-04/PC_Annual-Report-to-Congress_FY2024_final.pdf) gives the average FAST-41 EIS at **2.8 years NOI→ROD**, against 3.6 years government-wide.

What this shows: about 60% of *current-schedule* milestones are met in-quarter, but schedules are re-set freely. Oversight did not deliver 2-year EISs.

**Natural Gas Act s.19(d)(2), the failure-to-act suit in the D.C. Circuit.**
- *Dominion Transmission v. Summers*, 723 F.3d 238 (D.C. Cir. 2013): Maryland's failure to act on an air permit was held "inconsistent with federal law" and remanded for prompt action.
- I did not compile a full count of 19(d)(2) failure-to-act suits. The ones I know of are few in two decades. **Gap:** no systematic count, and no "schedule met after order" rate, was found.

**Signal Peak**, above, is the only direct FRA case. The schedule was ultimately met about 6 months late, through policy rather than the court.

### Proposed values and computation

**`deadline_bind_law`: 0.00 / 0.05 / 0.30**
- Central 0.05. Conditional on passing 24 months, post-FRA EISs end by month 32 at 23% against a 26-34% pre-FRA baseline. The point estimate of the cut share is ≤0, and the CI upper end is about 0.13. The energy-only shift in P(≤32) is also ≤0. Agencies report almost no misses because extensions are unilateral in practice, and there is one sponsor petition in 3.5 years.
- Low 0.
- High 0.30, near the all-EIS P(≤32) shift (0.34 ± 0.23). This covers the possibility that the post-FRA speed-up, which happens mostly before 24 months, is partly a deadline effect.

**`deadline_bind`: 0.10 / 0.30 / 0.55.** This is judgment: no data measures Sec.1106.
- Decomposition: bind = P(sponsor refuses consent or petitions | over deadline) × P(agency finishes within the 4-month slack | pressed) + current-law share.
- First factor. Under the FRA it is about 0.01 (1 petition in ~116 or more over-deadline EISs). Sec.1106 makes consent the default veto, so refusing an extension no longer needs a lawsuit. I take it as 0.3-0.6 for energy sponsors (judgment).
- Second factor. Under the FRA's 90-day court order it was not tested in court: Signal Peak finished +6 months, through policy. FAST-41 shows about 60% of milestones met when there is oversight. I take it as 0.5-0.8.
- Product: 0.15-0.48, central about 0.3.
- The "statutory obligations" exception and a hostile administration ("Administrative Review" entries now estimated for 2027-29) argue against going higher.
- Data could narrow this only after the first 1106 petitions, and Sec.1402/1106 claims cannot be filed before Sep 2027.

---

## Task 2: FAA/DoD clearance for onshore wind (`admin_faa_delay`)

### Data

FAA OE/AAA public archives of off-airport (Part 77) cases for the two wind-turbine regions, WTE and WTW, ASN years 2019-2026.
- Endpoint: `https://oeaaa.faa.gov/oeaaa/oe3a-external-api/downloadArchives.do?fname=Part77{WTE|WTW}{YYYY}List.gzip`. It is a plain CSV, listed by `/oeaaa/oe3a/external/portal-api/getReportYearsPerRegion.do`.
- Downloaded 19 Dec 2026. Rows are single turbines (ASNs), structure type WINDMILL; MET towers and cranes are excluded. The archive holds determined and pending cases, not terminated ones.
- Files: `dl_deadlines_faa/faa/faa_oe_wind_turbines_2019_2026.csv` (93,553 turbine cases with received date ≥2019, all statuses), `faa_wind_survival_by_half.csv`, `faa_wind_queue_monthly.csv`, `faa_wind_km_by_quarter.csv`.
- **Pending now (Studying / Evaluating / Pending / Reevaluating / Public Comment): 41,795 turbine cases.**
  - By filing year: 3,566 (2023), 10,373 (2024), 11,343 (2025), 16,356 (2026).
  - Region: 28,395 WTW, 13,400 WTE. State: Texas 14,390.
  - Median age 15.8 months; 60% are older than 12 months.
  - About 72 sponsors. A rough project-key heuristic gives about 1,500 projects. Many ASNs are alternative layouts, so the pending count overstates real projects.

### Time to determination by filing cohort

Kaplan-Meier: pending cases are censored at 19 Dec 2026, and S(t) is the share not yet determined at t months.

| filing half | n | S(6 mo) | S(12 mo) | S(24 mo) | mean months to det. within 12 mo (RMST12) |
|---|---|---|---|---|---|
| 2019H1-2021H2 (range) | 1,145-3,441 | 0.20-0.48 | 0.01-0.22 | 0.00-0.09 | 4.1-6.8 |
| 2022H1 | 2,354 | 0.73 | 0.56 | 0.20 | 8.9 |
| 2022H2 | 3,485 | 0.54 | 0.34 | 0.05 | 7.4 |
| 2023H1 | 4,213 | 0.68 | 0.51 | 0.41 | 8.9 |
| 2023H2 | 6,468 | 0.82 | 0.74 | 0.56 | 10.0 |
| 2024H1 | 4,985 | 0.76 | 0.66 | 0.61 | 9.7 |
| 2024H2 | 11,384 | 0.81 | 0.77 | 0.66 | 10.3 |
| 2025H1 | 7,845 | 0.80 | 0.68 | 0.60 | 10.0 |
| 2025H2 | 11,230 | 0.68 | 0.58 | n/a | 9.0 |
| 2026H1 | 8,766 | 0.82 | n/a | n/a | n/a |

Median months to determination by filing quarter:
- 3-5 months (2019-21).
- 7-14 months (2022).
- 26-37 months (2023Q2-Q4).
- Not reached (2024Q1 onward).

The big slowdown starts in **2022-23**, under the previous administration, as filings surged from about 1,500 to about 6,000 a quarter. 2025-26 cohorts are **no slower** at 6 or 12 months than 2023H2-2024H2 cohorts.

### Throughput (determinations issued per month, turbine cases)

| period | determinations/mo | filings/mo | event |
|---|---|---|---|
| 2024 | 615 | 1,364 | |
| Feb-Aug 2025 | 244 | 1,340 | DoD stops countersigning mitigation agreements from Aug 2025 |
| Sep-Nov 2025 | 645 | 1,854 | |
| Dec 2025-May 2026 | 1,313 | 1,524 | catch-up |
| Jun-Oct 2026 | 214 (Aug 2026: **0**) | 1,709 | DoD May 7 2026 memo freezes Clearinghouse review |
| Nov-Dec 2026 | 811 (Nov 1,406) | 1,197 | after the stay (6 Aug 2026); Q4 determinations have median age 23.7 months, i.e. old cases clearing |

Freeze facts are from *Renewable Northwest v. Hegseth*, D. Or. 3:26-cv-01092, Opinion & Order of 6 Aug 2026 (https://earthjustice.org/wp-content/uploads/2026/08/renewable-nw.-v.-hegseth.pdf):
- DoD stopped countersigning agreements in Aug 2025, stopped issuing draft agreements in Dec 2025, and cancelled MRT negotiations in Apr 2026.
- The May 7 2026 memo halted review; the court stayed it nationwide.
- Before the freeze, notice of presumed risk took 2-3 months, and mitigation took 9-14 months more. DoD gave a 2012-25 average of 491 days.
- News reports in Nov 2026 say DoD told the court it lacks staff to clear about 400 projects. I have not read the status report itself, so this rests on secondary reporting.

### Added months, measured

1. **Cohort comparison** (2025H1-2026H1 against 2023H2-2024H2, at the same horizon): S(6) 0.68-0.82 against 0.76-0.82, and S(12) 0.58-0.68 against 0.66-0.77. **Added: about 0 months**, and if anything slightly faster.
2. **Queue displacement** (cumulative throughput deficit against the 2024 rate of 615/mo, divided by 615):
   - Rises to **4.2 months** by Aug-Oct 2025.
   - Falls to about −2.7 in May 2026 after the catch-up.
   - Back near 0 (−0.3) at Dec 2026.
   - Mean over Feb 2025-Dec 2026: **+1.1 months**.
   - Total throughput Feb 2025-Dec 2026 averaged 624/mo, the same as 2024.
   - Against the Dec 2025-May 2026 run rate, the 2026 freeze alone deferred about 5,400 determinations, roughly **4.2 months** of output.
3. **DoD-mitigation projects only** (a subset; the share is not identifiable in OE data):
   - Projects awaiting countersignature waited about **12 months** extra (Aug 2025 - Aug 2026).
   - Preliminary-review projects waited about **3 months** (May 7 - Aug 6 2026).
   - Post-stay staffing limits make a further backlog likely.

**Proposed `admin_faa_delay`: 1 / 3 / 6 months**, for all onshore wind projects starting Nov 2026 - Jan 2029.
- Central 3: the measured all-case displacement (+1 mean, +4 peak), plus a DoD-subset term. About a quarter of projects need mitigation (about 400 Clearinghouse projects against roughly 1,500 pending OE project keys; very rough) and lose about 3-12 months, which adds about +1 to +3 months on average.
- Low 1: the stay holds, as in Nov 2026 output.
- High 6: another freeze of 5-7 months, like Feb-Aug 2025 or Jun-Oct 2026, within the window.
- The old central of 9, and the current 6, are not supported as an *average over all projects*. They fit only the DoD-mitigation subset.

**Flag, outside this parameter.** FAA wind determination times for 2023-26 filings have medians over 24 months, and that predates this administration. If the model's baseline has no FAA step, current-law onshore wind timing is understated. That is a separate question from `admin_faa_delay`.

### Gaps and caveats

- No EA denominator, so I could not compute EA compliance rates. The post-FRA EIS cohorts are small (energy n=17-30).
- e-NEPA NOI dates are agency-entered; a few draft and final pairs differ by days or weeks, so matching is fuzzy. Adoptions were excluded from the cohorts.
- I found no complete PACER count of 107(g)(3) petitions or of NGA 19(d)(2) failure-to-act cases.
- The OE archive is turbine-level. Terminated cases are not included, and pending cases include speculative layouts. December 2026 is partial (19 days). OE data cannot separate DoD-objection cases from the rest.
