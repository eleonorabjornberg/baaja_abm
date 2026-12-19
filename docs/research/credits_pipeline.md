# Tax credits and the observed pipeline after OBBBA: checks on the model's current law (19 Dec 2026)

This note adds to `R5_taxcredits.md` in the same folder, which set the model's `post-OBBBA` regime. It does not repeat R5's forecast and queue tables (R5 §2–§3). It adds four things:

- the EIA-860M pipeline;
- the model's year-by-year build compared with what has been observed and planned;
- a run that measures the 4-year continuity rule inside the model;
- the offshore-wind lease buyouts.

**Tags:**
- [D]: data I computed from a primary file.
- [F]: a primary or first-hand source.
- [F-2]: a secondary report.
- [J]: my judgment.

The repo was not edited. Downloads are in `research/dl_credits/` and scripts in `research/scripts/` (`e860.py`, `cmp.py`, `op_total.py`, `deadline_probe.py`, `annual_adds.py`). The two model probes import the repo read-only, with `PYTHONDONTWRITEBYTECODE=1`.

Model time: month 0 = Dec 2026. This follows `model.py:341`, where end-2027 is month 13. On that basis, end-2028 = month 25, end-2029 = month 37 and end-2030 = month 49. R5 used Nov 2026 for month 0. The one-month difference does not matter here.

---

## 1. Observed pipeline after OBBBA, and the model's request mix

### 1.1 EIA-860M: the planned pipeline across vintages [D]

Sources:
- EIA-860M monthly generator inventory files: https://www.eia.gov/electricity/data/eia860m/xls/october_generator2026.xlsx, plus the archive files `https://www.eia.gov/electricity/data/eia860m/archive/xls/{december_generator2020..2025, june_generator2025}.xlsx`.
- October 2026 is the latest file. `november_generator2026.xlsx` redirects, so it is not yet out.
- sha256 of the October file: `18b37ac0…a2c`.
- Script: `scripts/cmp.py`. It uses the repo's technology map: Batteries, Solar PV, onshore and offshore wind, and gas CC/CT/ICE.

Nameplate GW on the "Planned" sheet:

| | Dec 2020 | Dec 2021 | Dec 2022 | Dec 2023 | Dec 2024 | Jun 2025 | Dec 2025 | **Oct 2026** |
|---|---|---|---|---|---|---|---|---|
| Gas | 38.4 | 29.4 | 22.1 | 16.5 | 26.1 | 38.8 | 44.8 | **69.8** |
| Solar | 40.2 | 51.1 | 73.8 | 85.3 | 111.6 | 120.3 | 120.0 | **122.2** |
| Storage | 10.9 | 13.1 | 22.3 | 30.6 | 61.0 | 65.1 | 65.9 | **64.7** |
| Onshore wind | 28.9 | 21.5 | 19.6 | 20.7 | 25.5 | 24.0 | 21.7 | **18.1** |
| Offshore wind | 2.1 | 4.7 | 7.5 | 7.6 | 6.9 | 5.9 | 5.9 | **4.4** |
| *of which under construction (U/V/TS): solar* | 15.4 | 18.1 | 26.6 | 32.8 | 26.5 | 33.5 | 37.2 | **47.6** |
| *storage* | 2.9 | 5.0 | 6.3 | 9.8 | 14.8 | 19.4 | 19.5 | **25.3** |
| *onshore wind* | 16.5 | 13.0 | 10.7 | 8.6 | 8.8 | 12.7 | 12.1 | **9.0** |
| *gas* | 9.8 | 13.1 | 9.1 | 5.5 | 5.8 | 9.3 | 7.9 | **11.8** |

New generators entering the Planned sheet during each period, in GW. These are units not on the previous file's Planned or Operating sheet. 860M covers near-term projects, so these are late-stage entries, not queue requests.

| | 2021 | 2022 | 2023 | 2024 | 2025 | Jan–Oct 2026 | **2026 annualized** | 2021-24 mean | **2026 ÷ 2021-24** |
|---|---|---|---|---|---|---|---|---|---|
| Gas | 1.9 | 1.4 | 7.3 | 12.7 | 26.1 | 31.3 | **37.6** | 5.8 | **6.5** |
| Solar | 23.3 | 32.8 | 30.0 | 58.5 | 34.3 | 30.3 | **36.4** | 36.1 | **1.0** |
| Storage | 5.3 | 12.9 | 13.8 | 40.0 | 22.4 | 20.2 | **24.2** | 18.0 | **1.35** |
| Onshore wind | 5.1 | 5.5 | 7.2 | 8.4 | 3.5 | 3.3 | **4.0** | 6.5 | **0.6** |

The October 2026 file's Planned sheet by planned operating year, in GW [D]:

| | 2026 (Nov–Dec) | 2027 | 2028 | 2029 | 2030 | 2031 | 2032-34 |
|---|---|---|---|---|---|---|---|
| Solar | 20.4 | 45.3 | 34.1 | 16.5 | 4.6 | 1.4 | 0 |
| Storage | 7.9 | 27.4 | 16.4 | 9.4 | 2.4 | 1.2 | 0 |
| Onshore wind | 2.1 | 5.5 | 3.7 | 2.2 | 0.2 | 2.5 | 1.9 |
| Offshore wind | 0 | 4.4 | 0 | 0 | 0 | 0 | 0 |
| Gas | 1.4 | 10.7 | 19.7 | 15.7 | 18.1 | 2.3 | 1.8 |

Solar and storage planned after 2030 is almost nil: 1.4 and 1.2 GW. That fits developers scheduling to the end-2030 continuity date (§2). It is also partly 860M's usual short horizon for solar.

Operating additions in 2026, January to October, from the October file, against EIA's February 2026 plan for 2026 [D, F]:

| | Jan–Oct 2026 actual | EIA planned for 2026 (Today in Energy, 20 Feb 2026, https://www.eia.gov/todayinenergy/detail.php?id=67205) | 2025 actual (860M Oct 2026) |
|---|---|---|---|
| Solar | 20.5 | 43.4 | 29.7 |
| Storage | 13.1 | 24 | 16.4 |
| Onshore wind | 6.8 | 11.8 (all wind) | 6.3 |
| Offshore wind | 1.5 (Apr 0.80, Oct 0.72) | – | 0 |
| Gas | 5.0 | 6.3 | 5.3 |

December is usually the largest month. [J] Full-year 2026 is likely about 30–34 GW solar, 17–20 GW storage, 9–11 GW wind and about 6 GW gas.
- BNEF (Climate Week note, 18 Sep 2026, `dl_credits/bnef_climate_week_2026.pdf`, https://assets.bbhub.io/professional/sites/44/Transition-Amid-System-Wide-Growth-A-BNEF-Briefing-Note-for-Climate-Week-2026.pdf) expects 89 GW of renewables plus storage in 2026, a record, including more than 30 GW of storage [F].
- BNEF's cumulative renewable build through 2035 is now 9% below its pre-OBBBA outlook and 26% above its July 2025 post-OBBBA outlook [F].
- WoodMac/ACP expect about 11 GW of wind in 2026 and about 39 GW of new onshore builds through 2030 [F-2] (https://www.saurenergy.com/solar-energy-news/us-wind-pipeline-tops-53-gw-through-2030-despite-offshore-market-turbulence-12189712).

### 1.2 Queue requests in 2025-26 against the model's multipliers

R5 §3 has the details and URLs: LBNL 2025 counts, ERCOT 60-day windows, PJM Cycle 1, MISO DPP-2026, CAISO C16 and national active-capacity trackers. New items checked this session:
- PJM press releases of 29 Apr and 3 Aug 2026, now downloaded.
- The ERCOT 30 Nov 2026 deck.
- interconnection.fyi's H1 2026 review (https://newsletter.interconnection.fyi/p/queues-are-healing-whats-happened, 14 Jul 2026) [F-2]:
  - H1 2026 new requests were **224 GW**. Annualized, that is about 450 GW, against about 600 GW of new requests in 2025 (LBNL, via search summary). So total intake is down about 25%.
  - Active gas grew from 247 to 305 GW (+23% in six months). Solar fell 4.7% to 682 GW, and offshore wind fell 58% to 6.9 GW.

| Technology | LBNL 2025 ÷ 2021-25 (counts) [D: repo] | 2026 evidence [F/F-2] | 860M new entries 2026 ÷ 2021-24 [D] | **Model central 2027-28 / 2029+** | Verdict [J] |
|---|---|---|---|---|---|
| Solar | 0.65 (0.60 vs 2021-24) | PJM C1: 142 solar + 45 hybrid of 811 projects; 23.7 of 220 GW. MISO DPP-26: 6.7 GW (77 GW in DPP-22). ERCOT about 1.0×. | 1.0 | 0.55 / 0.55 | **Plausible; data lean lower.** R5's weighted estimate is 0.45-0.60. The 860M flow is flat because safe-harbored projects are being converted, not because new demand is coming in. |
| Storage (incl. hybrids) | 0.69 | PJM C1: 349 projects, 66.5 GW. MISO DPP-26 BESS 20 GW (+95% vs DPP-25). ERCOT about 1.0×. | 1.35 | 0.80 / 0.75 | Consistent (0.7-1.0). |
| Onshore wind | 0.95 | PJM C1: 65 projects, 4.7 GW. ERCOT 7 per 60 days (about 1.3×). National active capacity −13% to −22%. | 0.6 | 0.75 / 0.60 | Consistent. |
| Offshore wind | 0.10 | 2 requests in 2025. 12 leases bought out (§4). Active capacity −58% to −63%. | – | 0.05 / 0.10 | **Lower central 2027-28 to 0** (§4). |
| Gas | 2.13 (2.96 vs 2021-24) | PJM C1: 157 projects, 105.8 GW (48%). MISO DPP-26: 51%. ERCOT active gas 48 → 95 GW in 12 months; 22 applications per 60 days (about 5-7×). | 6.5 (GW) | 2.5 / 2.0 | **At or below the data** for 2027-28. Keep it: turbine supply and speculative entry lower completion, not requests. |

### 1.3 The model's year-by-year build against observed and planned builds

This is the model at current law: the `post-OBBBA` central regime, exogenous grid, 6 seeds, calibration from `results/calibration.json` (`scripts/annual_adds.py`, output in `model_annual_adds.txt`). Model year 2027 covers Dec 2026–Nov 2027, and so on. GW reaching operation [D, model]:

| Model year | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | Total to Nov 2041 |
|---|---|---|---|---|---|---|---|---|---|
| Solar | 31.4 | 46.9 | 38.6 | **62.4** | **51.0** | 22.1 | 16.8 | 14.8 | 381 |
| Onshore wind | 4.4 | 6.1 | 4.9 | **18.0** | **14.6** | 13.0 | 10.8 | 9.0 | 113 |
| Offshore wind | 0 | 0 | 6.8 | 0.1 | 0.3 | 0 | 0 | 0 | 7 |
| Storage | 13.4 | 22.4 | **41.2** | 19.9 | 14.5 | 12.6 | 12.0 | 12.1 | 229 |
| Gas | **3.7** | **3.9** | 31.5 | 34.2 | 36.9 | 30.6 | 27.5 | 25.5 | 364 |

These match the headline totals: renewables 504 GW (381 + 113 + 7 + 3 geothermal) against 503, gas 364 against 366, storage 229 against 228.

How this compares with observed and planned builds [J]:

- **Solar 2027-29 fits.** 2027 at 31 GW is about 70% of 860M's planned 45 GW, near the late-stage completion rate (`eia860m_targets.json`: solar 63% by count, 60% by MW). It also sits near the 2026 pace.
- **Solar and wind after 2030 are too high.** The model builds 51 GW of solar and 14.6 GW of wind in Dec 2030–Nov 2031, and about 13 GW/yr of wind through 2032. That is above wind's 2021-25 average with credits (8.2 GW/yr, from 860M operating years: 13.8, 9.5, 6.6, 5.0, 6.3).
  - Most of this comes from seeded, safe-harbored projects whose COD falls **after** the continuity deadline (§2.3), and the model still credits them.
  - The 2030 wind spike (18 GW) is larger than any year since 2020-21.
  - WoodMac's onshore outlook is about 39 GW for 2026-30 (about 28 GW for 2027-30). The model has 33 GW for Dec 2026–Nov 2030, weighted to 2030.
- **Gas is late and then steep.**
  - 2027-28 at about 3.8 GW/yr is well below 860M's planned 10.7 GW (2027) and 19.7 GW (2028). Historical late-stage gas completion is 61% by count and 50% by MW, so expect about 6-7 and 10-12 GW.
  - 2029-31 at 31-37 GW/yr is about twice 860M's planned 16-18 GW/yr. BNEF puts data-centre-driven gas at 160 GW of incremental capacity by 2040, "over 70% of all such marginal additions" [F]. That implies about 220 GW of gas added by 2040, against the model's 366 GW by 2041.
  - This is outside the tax-credit scope, but it is the biggest mismatch I found against observed and planned builds. A turbine-delivery cap or a gas build-time check against 860M is worth doing.
- **Storage is low in 2027 and spikes in 2029.** 2027 at 13.4 GW is below 2026's actual pace (13.1 GW in ten months, so about 18 GW for the year) and below 860M's 27.4 GW planned for 2027. Then 41 GW arrives in 2029.

---

## 2. The continuity (4-year) rule after the vacatur and Notice 2026-15

### 2.1 Where the law stands [F]

- **Statute (OBBBA §§70512-70513).** Wind and solar keep 45Y/48E if construction began by 4 Jul 2026 (the statute says "within 12 months of enactment"), or if placed in service by 31 Dec 2027. No placed-in-service date is written for projects that began construction in time. Continuity comes from IRS guidance.
- **Notice 2025-42 (15 Aug 2025)** removed the 5% safe harbor for wind and for solar above 1.5 MWac, for projects not begun by 2 Sep 2025. It **kept** the four-year Continuity Safe Harbor. If a project misses it, the facts-and-circumstances "continuous program of construction" test applies (McGuireWoods, https://www.mcguirewoods.com/client-resources/alerts/2026/6/federal-court-vacates-irs-notice-2025-42-restores-5-safe-harbor-for-wind-and-solar-projects/; BDO; DLA Piper).
- **Vacatur.** *Oregon Environmental Council v. IRS*, No. 1:25-cv-04400 (CKK), D.D.C., 6 Jun 2026 (opinion: https://media.api.sf.gov/documents/2026-6-6_OEC_v._IRS_Opinion.pdf; ECF 50 as cited in SOURCES.md). The court vacated the Notice in full, universally, and remanded it.
  - With the Notice gone, the pre-Notice framework governs: Notice 2013-29 and its successors, through Notice 2022-61 (Gibson Dunn, https://www.gibsondunn.com/federal-court-vacates-irs-guidance-limiting-grandfathering-safe-harbor-for-wind-and-solar-tax-credits/).
  - Under it, a project begins construction by the Physical Work Test or the 5% Safe Harbor, "and then plac[es] the facility in service by the end of the fourth calendar year after the calendar year in which construction began."
  - McGuireWoods notes that Congress cross-referenced Notices 2013-29 and 2018-59 for FEOC beginning-of-construction purposes.
- **Appeal.** None was filed. The 60-day window closed on 5 Aug 2026. As of 4 Sep 2026, the last day to move for an FRAP 4(a)(5) extension, "the government has not filed a notice of appeal" (Clifford Chance, `dl_credits/cliffordchance_notice2025-42_appeal_2026-09.pdf`, https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2026/09/IRS%20Notice%202025-42%20Appeal%20Deadline%20Nears.pdf).
  - I found no later filing, and no reissued beginning-of-construction guidance, as of 19 Dec 2026. The Journal of Accountancy (1 Dec 2026) reports none either.
  - Treasury can still issue new guidance on remand. Holland & Knight flags that the IRS can sometimes act retroactively. [J] That is a low-probability risk for projects that relied on the 5% test in June 2026.
- **Notice 2026-15 (12 Feb 2026)** is FEOC/MACR guidance and does not change continuity (https://www.irs.gov/pub/irs-drop/n-26-15.pdf).
  - It applies to 45Y/48E facilities and storage that **begin construction after 31 Dec 2025**, and to 45X components.
  - Its interim safe harbors (identification, cost-percentage from the domestic-content tables, supplier certification) can be relied on until 60 days after the new safe-harbor tables are published (for 45X: until publication). The tables are due by 31 Dec 2026, and none were found published.
  - Consequence: safe-harbored wind and solar that began construction in **2026** must also pass MACR. Projects begun in 2025 or earlier are exempt.

**Deadlines that follow** [F/J]:

| Construction began | Continuity Safe Harbor: placed in service by | Model month (0 = Dec 2026) |
|---|---|---|
| 2024 (early safe-harboring; WoodMac counts from mid-2024) | 31 Dec 2028 | 25 |
| 2025 | 31 Dec 2029 | 37 |
| 1 Jan–4 Jul 2026 | 31 Dec 2030 | 49 |
| after 4 Jul 2026 | 31 Dec 2027 (statute) | 13 |

Missing the safe-harbor date does **not** end the credit automatically. The project can still show a continuous program of construction. The pre-2025 notices list "excusable disruptions" for that test, including permitting delays, interconnection-related delays, weather, supply shortages and litigation.
- [J] Most of the model's delays are of that kind: federal holds, halts and grid studies.
- Tax equity and credit insurers do discount the facts-and-circumstances route. Crux reports that a growing share of tax-credit insurance policies price PFE risk at 5% or more (https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers).

### 2.2 How much was safe-harbored by 4 Jul 2026

| Source | Estimate | Notes |
|---|---|---|
| Wood Mackenzie, 1 Apr 2026 (https://www.woodmac.com/news/opinion/the-state-of-safe-harbouring-a-strategic-outlook-for-us-utility-scale-solar-development/) [F] | Utility solar **216-240 GWdc**, safe-harbored mid-2024 to 4 Jul 2026 | "May be slightly lower" after financing, equipment and interconnection attrition. About 166-185 GWac at DC/AC 1.3 [J]. |
| SEIA/WoodMac SMI Q4 2026, 8 Dec 2026 (https://seia.org/research-resources/solar-market-insight-report-q4-2026/; page 403, via search summary) [F-2] | Safe-harbored pipeline **about 250 GWdc**; 2026-31 outlook +5.4% | About 190 GWac [J]. Q3 2026 installs 10.4 GWdc (8.7 utility). |
| BNEF Climate Week note, 18 Sep 2026 [F] | Utility solar **110-156 GWac** "safe-harbored and almost certain to reach completion by 2030". Optimistic case: more than 250 GW of credit-eligible solar plus wind | Based on financing announcements, permits and filings. |
| Crux mid-year 2026 [F-2] | **More than 170 GW** wind plus solar | Annual additions are put at more than 110 GW in 2027, falling to 98 GW in 2030. |
| WoodMac, via crossgov.com [F-2] (R5) | Onshore wind **about 16 GW**, plus 7 GW in advanced development | Single secondary source. |
| Developer disclosure: NextEra Q3 2026 10-Q (https://www.sec.gov/Archives/edgar/data/0000753308/000075330826000081/nee-20260930.htm) [F] | Backlog about 35 GW (Q2 2026), no safe-harbor GW disclosed | Not usable as a GW count. |

**Model check** [D, model; `scripts/deadline_probe.py`, 6 seeds, output in `probe_exogenous.txt`]. Seeded projects that keep the credit (`credit_value` = 1) and reach operation:
- Solar: **about 110 GW** per run (1,043 projects × 106 MW).
- Onshore wind: **about 18 GW** (86 × 208 MW).
- Offshore wind: about 0.9 projects.

The solar figure is at BNEF's low end and about 60% of WoodMac's AC-equivalent. The `safe = 0.70` share is consistent with WoodMac's numbers (R5). But the safe-harbored seeded projects then face the full withdrawal hazard, and only about 100 GW is online by end-2030. Wind at 18 GW matches the 16 GW estimate.

### 2.3 How the model handles the deadline now, and what it misses

Code:
- `credit_value` (`model.py:31`) gives a seeded project with a signed IA value 1 with probability `safe`.
- The completion draw (`model.py:338-341`) only applies to `cvm < 1`.
- Projects with `cvm < 1` keep the credit if `tCOD < 14` (OBBBA's end-2027 route).

**No placed-in-service deadline applies to safe-harbored projects.** The probe measured how many of them reach COD after each date [D, model]:

| | Safe-harbored, online | COD after end-2029 (month ≥ 37) | COD after end-2030 (month ≥ 49) | COD month percentiles 10/25/50/75/90 |
|---|---|---|---|---|
| Solar | 110 GW/run | **23%** (about 26 GW) | **9%** (about 10 GW) | 7 / 15 / 24 / 36 / 48 |
| Onshore wind | 18 GW/run | **74%** (about 13 GW) | **52%** (about 9 GW) | 17 / 36 / 52 / 74 / 88 |
| Offshore wind | <1 project | 0 | 0 | 24-26 |

So half of the model's safe-harbored onshore wind is built after end-2030, the latest possible safe-harbor date, and is still credited. That explains the 2030-34 wind bulge in §1.3. Wind takes long in the model because of the administration holds (`ADMIN_HOLD` 0.7), FAA/DoD clearance and halts.

**Proposal (model change):**
1. Draw a construction-start vintage for each seeded project that keeps the credit [J, with no primary data on vintage]:
   - 2024: 0.10, so deadline month 25.
   - 2025: 0.50, month 37. Most 5%-test equipment buys came before 2 Sep 2025.
   - 2026: 0.40, month 49. This is physical work plus the June 2026 5% window.
   - Bounds: all-2026 is the upper bound on the deadline and gives the losses in the last column above. All-2025 is the lower bound.
2. In `_post`, for credited seeded solar and wind with `tCOD >= deadline`, the credit is lost with probability `p_fc_loss`. Central 0.5, range 0.25-1.0 [J], because the facts-and-circumstances test is open and most of the model's delays are excusable disruptions. A lost credit applies the same completion draw as `cvm = v` (`CREDIT_COMPL`), with the `u_credc` draw already there.
3. In grid-agent mode, apply the same rule by setting the request's value to `v` from the month the deadline passes.
4. Rough first-order effect [J]:
   - Wind: about 9 GW × 0.5 × (1 − 0.69) ≈ 1.5 GW, with an all-2026 vintage. About 2 GW with the central vintage mix (half the projects due by month 37).
   - Solar: about 13 GW × 0.5 × (1 − 0.93) ≈ 0.5 GW.
   - This is small because `CREDIT_COMPL` is weak: value 0.35 still gives 69% completion at ISO. Most of the real effect would come from developers' timing, which the model does not represent. Note it as an understatement.
5. Re-target safe-harbored completion so that about 110-156 GWac of seeded solar is online by end-2030 (BNEF), against about 100 GW now.
   - Lower the background withdrawal hazard for credited seeded projects, which have sunk at least 5% of capex or begun physical work. The scale factor is to be fitted.
   - This gives the data a role: the fit target is BNEF/WoodMac capacity by 2030, not a free parameter.
6. FEOC on the 2026 vintage: credited seeded solar and wind with vintage 2026 carry `feoc = 0.97` [J], the same mechanism as storage's 0.95. They must pass MACR (solar and wind threshold 40% for 2026 starts).

---

## 3. 2026 legislation and rulings on 45Y/48E/45X/FEOC after the model's sources

| Item | Date | Status | Model effect |
|---|---|---|---|
| *OEC v. IRS* vacatur of Notice 2025-42 | 6 Jun 2026 | Final. No appeal (window closed 5 Aug; 4(a)(5) deadline 4 Sep) [F: Clifford Chance] | Already in (`safe_noia`). |
| Notice 2026-15 (FEOC/MACR interim safe harbors) | 12 Feb 2026 | In force. Proposed regulations and **new safe-harbor tables are due by 31 Dec 2026; none found by 19 Dec** [F: IRS; searches of irs.gov and federalregister.gov] | Already in for storage. Add the 2026-vintage wind and solar (§2.3). Strict tables would point to the storage low case. |
| PFE "effective control" and ownership rules | Pending | Only preliminary treatment in Notice 2026-15. Year-end guidance expected [F-2] | None yet. |
| H.R. 7977, Energy Bills Relief Act (Casten), would repeal OBBBA's credit terminations and the FEOC rules for 45Y/48E/45X/45U | Introduced 18 Mar 2026 | Not enacted. Expected to be reintroduced in the 120th Congress [F-2] (https://renewablecreditmanagement.com/blog/client-alert-wind-solar-tax-credits-2026-midterms) | None. |
| American Energy Dominance Act (Fitzpatrick, Miller, Carey, Lawler), would remove OBBBA's accelerated 45Y/48E deadlines | Introduced about 23 Apr 2026 | Not enacted [F] (https://www.utilitydive.com/news/republican-introduce-bill-renewable-tax-credits/818536/) | None. |
| Midterms, 3 Nov 2026 | – | Democrats won both chambers, effective 3 Jan 2027 [F-2] (OPB/NPR, https://www.opb.org/article/2026/11/04/2026-midterms-democrats-win-the-senate/). Seat counts differ between early reports. The President is reported as opposed to wind [F-2] | Restoration needs a signature, so before Jan 2029 it remains a low-probability high case. |
| FY27 funding bill (11 Dec 2026) and the permitting bill (Senate cloture 65-31, 18 Nov 2026) | – | No energy tax-credit provisions found [F-2] | None. |
| 45X | – | No 2026 statutory change found. MACR applies under Notice 2026-15 | None. |

**Proposals:**
- (a) Keep central current law as it is.
- (b) Add a named sensitivity, "credit restoration from Feb 2029": requests from month 26 get `credit_value` 1 for wind and solar, and the `2021-25` request rates. It brackets the post-midterm legislative risk more transparently than the `-high` regime's 2029+ multipliers.
- (c) When the PFE safe-harbor tables appear (due 31 Dec 2026), re-set storage `feoc` (0.95). Use 0.90 if they are strict on cells and modules from Chinese suppliers.

---

## 4. "Judgment Fund lease buybacks": offshore wind lease terminations, 2026

**What happened** [F]. This section draws on Taxpayers for Common Sense, Sep 2026 (`dl_credits/tcs_offshore_wind_lease_buyouts_2026-09.pdf`, https://www.taxpayer.net/wp-content/uploads/2026/09/092926-Offshore-Wind-Lease-Buyouts-Report.pdf), with Utility Dive and Marine Log for dates.
- From March 2026, Interior agreed with lessees to terminate offshore wind leases in exchange for refunding their lease payments.
- Each deal is structured as a "settlement", so the refund is paid from Treasury's **Judgment Fund**. The fund is a permanent appropriation for judgments and compromise settlements of actual or imminent litigation.
- Each refund is conditional on the company investing an equal amount in "conventional energy": oil and gas, LNG, gas-fired power, nuclear, geothermal or grid. Some deals let investments already made count.
- As of Sept 2026: **12 leases, 19.2 GW nameplate, up to $3.9 billion.**
- I found no new deals in Oct-Dec 2026.

| Date | Company | Lease(s) | GW | Refund |
|---|---|---|---|---|
| 23 Mar 2026 | TotalEnergies (Attentive Energy) | OCS-A 0538 NY Bight; OCS-A 0545 Carolina Long Bay | 1.5 + >1 | $795M + $133M (total $928M) |
| 27 Apr 2026 | Bluepoint Wind | OCS-A 0537 NY Bight | >1 | $765M |
| 27 Apr 2026 | Golden State Wind | OCS-P 0564 Morro Bay | 1.3 | $120M |
| 12/17 Jun 2026 | Invenergy | OCS-A 0542 NY Bight (Leading Light, 2.4 GW); OCS-P 0565 CA; OCS-A 0562, 0567 Gulf of Maine | 2.4 + 1.3 + 4.0 | $645M + $112M + $8M (total $765M) |
| 26 Jun 2026 | Duke Energy | OCS-A 0546 Carolina Long Bay | 1.6 | $129M |
| 4/6 Aug 2026 (NY lease cancelled 3 Sep) | RWE | OCS-A 0539 NY Bight (Community Offshore Wind, 2-2.8 GW); OCS-P 0561 Humboldt (Canopy); OCS-G 37334 Gulf | 2.0-2.8 + 1.6 + 1.24 | $1.1B + $121M + $4M (total $1.22B) |
| **Total** | | **12 leases** | **about 19.2** | **about $3.9B** |

Other figures:
- Treasury Judgment Fund data show $3.04B paid on these deals by 30 Sep 2026, about 46% of the fund's FY2026 payments [F-2] (https://settlementinsight.com/research/judgment-fund-offshore-wind-buyouts-share).
- BOEM had 40 active leases left as of Sept 2026 [F, TCS].

**Litigation** (no ruling on the Judgment Fund question yet):
- New York and six or seven other states sued over the TotalEnergies deal.
- On 14 Dec 2026, eight states (NY, NJ, CT, DE, ME, MA, RI, VT) sued over the RWE/Community Offshore Wind settlement. They allege violations of the APA, OCSLA, NEPA and the Judgment Fund statute, and say no actual or imminent litigation existed.
- California and the CEC sued over the Humboldt/Canopy lease, also on 14 Dec 2026, in Oakland.
- Sources [F/F-2]: https://ag.ny.gov/sites/default/files/court-filings/new-york-et-al-v-u.s-department-of-the-interior-complaint-2026.pdf; https://mgrid.org/2026/12/19/eight-states-sue-over-the-1-1-billion-payment-that-ended-rwes-2-8-gw-wind-lease-off-new-york/; https://mlq.ai/news/california-sues-to-undo-121-million-rwe-buyout-of-its-humboldt-wind-lease/.

**Relevance to the model** [J]:
- None of the 12 leases had an approved COP or construction. None is in 860M's planned list, whose 4.4 GW of offshore wind in 2027 is all under construction.
- So the buyouts do not change near-term builds. They remove the **future** offshore pipeline: about 19 GW, roughly the whole NY Bight round except the leases that remain, plus the Gulf of Maine, California and Carolina Long Bay.
- RWE said there is "no path forward to permit these projects in the U.S. for the foreseeable future" [F-2].

**Proposals:**
1. Set the central offshore-wind request multiplier for 2027-28 to 0. Currently it is 0.05.
2. Drop from the seeded queue (LBNL end-2025 active, n = 27) any offshore requests whose project sits on a terminated lease: match LBNL project names (Attentive, Bluepoint, Leading Light, Community Offshore Wind, Canopy, Golden State, Duke, TotalEnergies Carolina) to their queue IDs. Mark them withdrawn at month 0, as data, not a parameter.
3. Keep the 2029+ multiplier (0.10, high 0.50). The remaining 40 leases and state procurement carry it, and a court could undo the terminations, in which case the leases revert.
4. Expected change: under 1 GW by 2041. The model already completes almost no new offshore wind.

---

## 5. Summary of proposed changes

| # | Change | Evidence | Size |
|---|---|---|---|
| 1 | Keep the request multipliers. Optionally lower central solar for 2027-28 from 0.55 to 0.45-0.50, and set offshore wind for 2027-28 to 0 | §1.2, R5 §3 | Small |
| 2 | **Continuity deadline** for safe-harbored seeded wind and solar (vintage → months 25/37/49; credit lost with probability 0.5 after the deadline) | Pre-2025 notices restored by the vacatur; probe shows 52% of credited wind and 9% of credited solar online after end-2030 | Wind −1.5 to −2 GW at the dial's sensitivity; larger with a stronger value response |
| 3 | Calibrate safe-harbored seeded solar completion to BNEF/WoodMac (110-156 GWac, up to about 185, online by 2030) | §2.2 | +10 to +50 GW solar by 2030 |
| 4 | FEOC (0.97) on credited 2026-vintage wind and solar | Notice 2026-15 | Small |
| 5 | Named sensitivity: credit restoration from Feb 2029 | Midterms; H.R. 7977; AEDA | Scenario |
| 6 | Remove seeded offshore requests on bought-out leases | §4 | Under 1 GW |
| 7 | (Outside the credit scope) Check gas timing: 2027-28 too low against 860M (3.8 vs about 7-12 GW/yr expected), 2029-31 too high (31-37 vs 16-18 planned) | §1.3 | Large for adequacy results |

## 6. Caveats

- LBNL's Queued Up 2026 PDF could not be downloaded (403/429). The 2021-25 request counts used are the repo's own LBNL extract.
- MISO DPP-2026 (Modo), Crux, SEIA Q4 and the midterm counts come from secondary summaries.
- Safe-harbor vintage shares have no public data. They are my judgment and are bounded in the tables.
- The model probes were 6-seed runs in exogenous grid mode. Grid-agent mode was not probed.
- Composio was not used for web data; the built-in web search and fetch were.
