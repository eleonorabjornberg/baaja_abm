# Sec.2106 interconnection parameters: single-decision-point gap, adoption correlation, Order 2023 discipline, study speed, SPP West and large loads

Prepared 19 Dec 2026 for the BAAJA ABM (`/home/user/baaja_abm`, read-only; nothing in the repo was edited). This builds on `scratchpad/research/R4_interconnection.md` (same day) and does not repeat it. Tags: **[F]** fact from a primary document I read; **[F-2]** fact from trade press, a law-firm note or a search summary, not checked against the primary text; **[D]** my computation on primary data; **[J]** my judgment.

Downloads are in `scratchpad/research/dl_ix2106/` (FERC orders `ferc/`, ERCOT GIS `ercot/`, PJM Order 1920 slide `ferc_pages/`). Scripts are in `scratchpad/research/scripts_ix/` and were run with `python3 -I`. Access: ferc.gov **file** URLs download with curl, while ferc.gov HTML pages return 403. emp.lbl.gov still returns 403, and the raw LBNL workbook is not on disk (only the repo's extracts are).

What the model does with the two named parameters (`baaja/grid.py`):
- **`sdp_gap_2106`** (`grid.py:704`): an adopting RTO's single-decision-point request signs at `min(tres + sdp_gap_2106, tsig)`, where `tres` is the first study result and `tsig` is the current-law agreement time. A CPP region (SPP) signs at `tres`, a gap of 0.
- **`adopt_corr_2106`** (`grid.py:336-340`): with this probability, all RTOs share one uniform draw against `adopt_2106`. Otherwise each RTO draws its own.

---

## 1. `sdp_gap_2106`: months from the first (final) study result to an executed agreement

### 1a. Data in the repo
- **LBNL Queued Up** (`data/grid_targets.json` replay; workbook per `data/SOURCES.md`) has request, withdrawal and IA dates. It has **no study-result dates**, so it cannot measure this gap. **Missing.**
- **SPP DISIS** (`data/spp_restudy.json`) has posting dates for P1, P2 and the restudies, but **no GIA dates**. The repo's `restudy_months` (8/17/29) already uses this. It measures the current-law round, not a single-decision-point gap.
- **PJM TC1** (`data/pjm_tc1.json`) has Phase I to Final postings (16 May 2024 to 14 May 2026), but no agreement dates.

### 1b. Measured gaps (primary sources)

| Case | Design | "Result" point | Gap to executed agreement | Source |
|---|---|---|---|---|
| **ERCOT** (no restudy, connect-and-manage) | serial screening study + FIS; IA allowed before FIS approval | FIS approved | **70% of the 315 active large-gen projects with both dates signed the IA *before* FIS approval** (gap ≤ 0). For the 95 that signed after: median **4.2** months, IQR 1.7–7.2, p90 13.4 [D] | ERCOT GIS Report, Nov 2026, sheet "Project Details – Large Gen" (doclookupId 1305373207), https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=15933 ; script `scripts_ix/ercot_gap.py`. Active projects only, so survivor-biased |
| **ISO-NE TCS** (first Order 2023 cluster; no separate facilities study) | interim report → comments → final report → IA | interim report 7 Jun 2026 / final report 6 Aug 2026 | IAs tendered 21 Aug; 60-day negotiation to 20 Oct; deposits and execution 30 Oct – 4 Nov 2026. That is **~5.0 months** from the first result and **~3.0 months** from the final one [F] | ISO-NE TCS memo, 29 Jun 2026 (local `scratchpad/dl/isone_memo.txt`) |
| **PJM TC1** | Phase III SIS + facilities study → DP III → Final Agreement Negotiation (60 d) | Phase III results 18 Sep 2025 | 130 agreements issued Sep 2025. PJM's "Following Agreement" withdrawal window starts **21 Dec 2025**, i.e. ~**3.1 months** after Phase III. 76 executed + 7 filed unexecuted by Feb 2026, ~**4–5 months** [F] | PJM, *Transition Period Interconnection Studies Processing Time and Metrics*, posted 30 Jul 2026 (local `dl/pjmstats.txt`); Grid Strategies/Brattle, June 2026, p. 35 |
| **MISO DPP** (tariff schedule) | Phase III (60 d without NUFS, 150 d with) → GIA (~108 d) | Phase III SIS posting / Phase II results | **3.5 months** (GIA step only, from Phase III posting); **5.5–8.5 months** from Phase II results (Path 1 / Path 2) [F] | MISO DPP schedule PDF (metadata 1 Dec 2026), "GIP Timeline Reduction Overview", https://cdn.misoenergy.org/Definitive%20Planning%20Phase%20Schedule795470.pdf (local `dl4/miso/sched.txt`) |
| **MISO DPP-2023** (scheduled) | as above | Phase II completes 12 Mar 2027 | target GIA 22 Sep 2027 (Path 1): **6.3 months** [F-2 for the GIA date] | R4 §1 |
| **SPP CPP** (current law, one Decision Point) | 180-day ICS → DP (20 business days) → optional 30-day refresh → GIA. UPIL requests also get a facilities study: 60 d + 10 d review + 5 d | ICS results | PIL: ~1 + (0–1) + GIA negotiation (~2) ≈ **2–4 months**. UPIL: + ~2.5 months ≈ **4.5–6.5 months** [F for steps; J for negotiation length] | FERC, 194 FERC ¶ 61,192 (13 Mar 2026), ER26-414, pp. 50–53 (local `dl/order.txt`) |
| **Order 2023 pro forma, no restudy** | cluster study → IFS → LGIA tender → negotiation → execution | cluster study report | IFS ~90 d (±20%) + tender ≤30 d + ~60 d negotiation + ~15 business days ≈ **6–7 months** [J: IFS and tender lengths from the pro forma LGIP as I recall it, not re-read in the Order 2023 text; ISO-NE's compliant schedule of 15 d tender + 60 d negotiation matches] | pro forma LGIP §§ 8, 11 |
| **CAISO C15** (current law, with restudy) — contrast case | cluster study → restudy → IFS → GIA | first results Nov 2025 | restudy May 2026, IFS Jul–Oct 2026, GIAs 2027: **≥ 14 months**. This is current law, not a single decision point [F] | `dl/caiso_dd.txt`; CAISO C15 IFS notice |

### 1c. Proposal for `sdp_gap_2106`

| | Low | Central | High |
|---|---|---|---|
| Current repo | 4 | 6 | 8 |
| **Proposed [J on F/D]** | **3** | **5** | **8** |

- **Low 3:** the ERCOT after-FIS median (4.2) and the IQR's lower half; the ISO-NE and PJM gaps from the *final* result (3.0–3.1); SPP PIL (2–4).
- **Central 5:** gaps from a *first* result where nothing is restudied: ISO-NE 5.0, PJM 4–5 to execution, SPP UPIL 4.5–6.5, MISO Path 1 5.5.
- **High 8:** MISO Path 2 (8.5) and pro forma with a ±10% facilities study.
- The current central of 6 sits inside this range and differs by one month; the data lean slightly lower.
- **Caveat [J]:** in `grid.py`, `tres` is the *first* study result, so the gap must include any facilities study. That is why I take the central from first-result cases, not from final-result ones.

### 1d. What is missing
- No dataset links a study-result date to a GIA execution date for a cohort of FERC-RTO requests. LBNL has no study dates; SPP's workbook has no GIA dates; PJM publishes counts, not request-level dates.
- A clean measurement needs PJM's per-request agreement dates (PJM "cycle service request status" page; interactive only) or SPP's GIA list (OpsPortal; directory listings 403).
- No CPP agreement has been signed yet: SPP's slides show the first CPP GIAs around Dec 2027 [F-2].

---

## 2. `adopt_corr_2106`: is compliance behaviour common across RTOs (one FERC stance) or idiosyncratic?

### 2a. Order No. 2023 (issued 28 Jul 2023; 2023-A 21 Mar 2024; compliance due 16 May 2024; upheld by the D.C. Circuit 31 Jul 2026 [F-2, Harvard EELP tracker])

| RTO | Filed | First compliance order | Months filing → order | Outcome | Later rounds |
|---|---|---|---|---|---|
| ISO-NE (ER24-2009, ER24-2007) | 14 May 2024 | **4 Apr 2025** (intent-to-act notice 31 Mar 2025) | 10.7 | "partially complies"; accepted in part; further compliance in 60 days | not checked |
| NYISO (ER24-1915-000/-001) | 1 May 2024 (amended 8 May) | **17 Apr 2025**, 191 FERC ¶ 61,049 | 11.5 | partially complies; accepted in part; 60 days | 16 Oct 2025 (rehearing set aside in part; compliance); **6 May 2026**, 195 FERC ¶ 61,093: third filing *again* partial, 30 days |
| CAISO (ER24-2042) | 16 May 2024 | **15 May 2025** | 12.0 | partially complies; accepted in part; 60 days | supplement filed 3 Oct 2025 (ER24-2042-001); order not found |
| MISO (ER24-2046) | 16 May 2024 | **26 Jun 2025** | 13.3 | partially complies; accepted in part; 60 days (DPP kept as an independent entity variation) | not found |
| SPP (ER24-2026) | 16 May 2024 | **26 Jun 2025**, 191 FERC ¶ 61,230 | 13.3 | partially complies; accepted in part; 60 days | **22 Jan 2026**: second filing **fully complies**, accepted |
| PJM (ER24-2045) | 16 May 2024 (amended 29 Oct 2024) | **24 Jul 2025**, 192 FERC ¶ 61,077 | 14.3 | partially complies; FERC noted "conceptual proposals" without tariff text | **16 Apr 2026**, 195 FERC ¶ 61,031: second filing accepted in part, *rejected* in part, further filings; Sierra Club petition (D.C. Cir. 26-1066), in abeyance |

Sources [F]: the orders themselves, in `dl_ix2106/ferc/`:
- CAISO: https://www.caiso.com/documents/may-15-2025-order-accepting-caiso-tariff-amendment-in-compliance-with-order-2023-er24-2042.pdf
- ISO-NE: https://iso-ne.com/static-assets/documents/100022/er24-2007_and_er24-2009.pdf ; https://ferc.gov/sites/default/files/2025-03/20250331-3100_ER24-2009-000.pdf
- MISO: https://www.ferc.gov/sites/default/files/2025-06/ER24-2046-000.pdf
- NYISO: https://nyisoviewer.etariff.biz/ViewerDocLibrary/FercOrders/20250417-3083_ER24-1915-000_37059.htm ; …/20260506-3038_ER24-1915-004_38652.htm
- PJM: https://www.ferc.gov/sites/default/files/2025-07/E-2-ER24-2045-000.pdf ; https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/8693/20260416-er24-2045-004.pdf
- SPP: https://www.ferc.gov/sites/default/files/2025-06/E-2-ER24-2026-000.pdf ; https://www.ferc.gov/sites/default/files/2026-01/ER24-2026-001.pdf

**How much each RTO deviated.** I counted phrases in each first order's text (`scripts_ix/count.py`) [D]. Keyword counts are only a rough measure.

| First order | Words | "partially compl." | "does not comply" | "further compliance filing" | independent-entity-variation mentions | variation accepted / rejected (phrase matches) | accepted share |
|---|---|---|---|---|---|---|---|
| CAISO | 30.7k | 6 | 0 | 13 | 35 | 10 / 0 | 1.00 |
| ISO-NE | 49.9k | 13 | 9 | 13 | 69 | 17 / 2 | 0.89 |
| NYISO | 69.8k | 11 | 4 | 11 | 167 | 42 / 10 | 0.81 |
| MISO | 55.9k | 16 | 3 | 49 | 142 | 31 / 10 | 0.76 |
| PJM | 53.5k | 7 | 21 | 22 | 131 | 35 / 16 | 0.69 |
| SPP | 40.3k | 9 | 8 | 17 | 65 | 8 / 8 | 0.50 |

### 2b. Order No. 845 (issued Apr 2018; 845-A Feb 2019; RTO filings about May 2019)

| RTO | First compliance order | Outcome |
|---|---|---|
| PJM (ER19-1958) | 19 Dec 2019 | accepted in part, rejected in part; further compliance in 60 days [F-2; PJM-hosted order at pjm.com …/20191219-er19-1958-000.pdf] |
| MISO (ER19-1960) | 20 Dec 2019 | accepted; further compliance in 60 days; second order 18 Jun 2020 [F-2] |
| SPP (ER19-1954) | 23 Jan 2020 | partial; further changes; compliant 18 Jun 2020 [F-2] |
| CAISO, NYISO | about 20 Feb 2020 | "largely approved … none received perfect marks" (RTO Insider, 23 Feb 2020) [F-2] |
| ISO-NE (ER19-1951) | 19 Mar 2020 | partially complies; further compliance; the follow-up filing was itself rejected 19 May 2020 [F-2] |

All six first orders were partial, issued within 3 months of each other (Dec 2019 – Mar 2020). Sources: search results for the FERC PDFs (e.g. https://ferc.gov/sites/default/files/2020-06/20200319211232-ER19-1951-000.pdf) and https://www.rtoinsider.com/tag/ferc-order-845/page/2. I did not read these orders.

### 2c. Order No. 1920 (issued May 2024, effective 12 Aug 2024; original deadline 12 Jun 2025)

FERC **extended every region's deadline**, but by different amounts [F-2, FERC schedule page via search; F, ISO-NE slide for PJM, NYISO and ISO-NE dates, https://www.pjm.com/-/media/DotCom/committees-groups/stakeholder-meetings/ipsac/2025/20251205-ny-ne/item-05---order-1920-compliance-filing-dates.pdf]:

| Region | Regional filing | Interregional filing |
|---|---|---|
| CAISO | 12 Dec 2025 | 12 Feb 2026 |
| PJM | 12 Dec 2025 (filed, ER26-751) | 12 Dec 2026 → 12 Feb 2027 (with MISO/SERTP); 14 Jun 2027 (with NYISO, ISO-NE) |
| NYISO | 30 Apr 2026 | 14 Jun 2027 |
| MISO | 12 Jun 2026 (filed) | not found |
| SPP | 12 Jun 2026 (filed) | 12 Dec 2026 (possible move to Feb 2027) |
| ISO-NE | 14 Jun 2027 | 14 Jun 2027 |

- The regional deadlines are spread over **18 months**.
- I found **no FERC order yet on any Order 1920 compliance filing**.
- Appeals are pending [F-2].

### 2d. Large-load show-cause orders (18 Jun 2026)
- FERC issued **six identical-structure show-cause orders on the same day**, EL26-67 (PJM), -68 (SPP), -69 (NYISO), -70 (MISO), -71 (CAISO), -72 (ISO-NE). Each directed the RTO to show cause or propose tariff changes within 60 days, and to file an informational report within 30 days [F: ordering paragraphs, local `scratchpad/dl/EL26-67-000.txt`].
- Timing then diverged: PJM's case went into abeyance, with responses due 16 Nov 2026 (order EL26-67-001, 21 Sep 2026) [F-2].

### 2e. Reading the evidence

1. **The FERC stance at the first order is common.**
   - Across two interconnection compliance rules, **12 of 12** first orders had the same outcome: "partially complies; accept in part; further compliance in 60 days". None was found compliant as filed, and none was rejected outright.
   - Order dates cluster: 3.7 months apart for Order 2023 (10.7–14.3 months after filing) and about 3 months for Order 845.
   - The same commission, in the same few months, applied one template to every RTO.
2. **Substance and end-state are idiosyncratic.**
   - FERC accepted most proposed variations everywhere (phrase-match share 0.5–1.0, mean 0.78) while letting each RTO keep its core design: MISO's DPP, PJM's 3-phase cycle, CAISO's IPE intake scoring, NYISO's iterative final decision period.
   - After round 2, outcomes split. SPP was fully compliant (Jan 2026). PJM (Apr 2026) and NYISO (May 2026, third round) were still partial.
   - Deadlines under Order 1920 differ by RTO by up to 18 months.
3. **What s.228(d) asks maps onto point 1, with a twist.**
   - The model's adoption event is "the process changes rather than being found compliant". For Order 2023 that event was common: every RTO had to change something.
   - But (d) also lets FERC accept "comparable processes". Under Order 2023 that is what FERC did for each RTO's core design, through independent entity variations. If FERC is lenient, it is lenient for all; how much each design must change then depends on the RTO's gap to the rule. Today that gap is small for SPP (CPP) and large for PJM (3 decision points) [J].
4. **A formal check [D].**
   - Model: per-RTO adoption probability p, with probability c that one common draw decides all six. Data: all six first-order outcomes identical, in each of two rules.
   - With a uniform prior on c, the posterior is:

| p (adopt_2106) | rules counted | P(all 6 identical, if independent) | posterior median c | 5%–95% |
|---|---|---|---|---|
| 0.5 | 1 (O2023) | 0.031 | 0.70 | 0.20–0.97 |
| 0.5 | 2 (O2023 + O845) | 0.031 | 0.79 | 0.35–0.98 |
| 0.9 | 2 | 0.531 | 0.64 | 0.10–0.97 |

   - The divergent second-round and Order 1920 timing outcomes are evidence *against* c = 1.

### 2f. Proposal for `adopt_corr_2106` [J on D]

| | Low | Central | High |
|---|---|---|---|
| Current repo | 0.0 | 0.7 | 1.0 |
| **Proposed** | **0.3** | **0.7** | **0.95** |

- **Central 0.7:** the posterior median with p = 0.5 on Order 2023 alone, and about the two-rule median less a discount for divergent end-states.
- **Low 0.3:** about the two-rule 5th percentile. Zero (full independence) is rejected by the data: under independence, P = 0.001 for both rules.
- **High 0.95:** not 1, because second-round outcomes and deadline extensions differed.
- **Model note [J]:** the data say timing is less correlated than outcome. If the model ever draws rule timing per RTO (`ix_rule_month`), use a lower correlation there: Order 1920's spread of 0–18 months against Order 2023's 3.7.

---

## 3. Order 2023 discipline: withdrawal and deposit effects in the first post-Order 2023 clusters

| Cluster (first under the reformed rules) | Pre-study or pre-entry attrition | Attrition at results | Earlier comparison | Source |
|---|---|---|---|---|
| **PJM TC1** (PJM's ER22-2110 reform; 306 at Phase I, 62.6 GW) | 96 withdrew in the 6 months before Phase I | stage shares of those alive: PH1→PH2 **31.7%** (7.1 mo), PH2→PH3 **43.8%** (9.0 mo), PH3→Final **32.5%** (7.8 mo). 81 of 306 left (17.7 of 62.6 GW). Requests that left had higher $/kW at the prior posting (median $255 vs $139/kW at PH1). **7 withdrawals after agreement** (21 Dec 2025 – 30 Jun 2026) | PJM 2015–19 LBNL requests: 30% withdrawn ≤12 mo, 42% ≤24 mo [D] | `data/pjm_tc1.json` [D]; `dl/pjmstats.txt` [F] |
| **PJM TC2** | **1,835 withdrawals in the 6 months before Phase 1** (Jan–Jul 2025), against 450 entering Phase 1 | 450 → 270 at Phase 2 (−40%): 186 in 6 months after Phase 1 start, 26 after DP1 | — | `dl/pjmstats.txt` [F] |
| **PJM Cycle 1** (Apr 2026, 811 requests / 220 GW) | → ~715 accepted (−12%); 633 at Phase I (−22%) | none yet | — | R4 [F-2] |
| **MISO DPP-2023** | **~50%** withdrawn after screening, before Phase 1 (10% automatic penalty) | pending (Phase 2 ends 12 Mar 2027) | MISO 2015–19: 16% ≤12 mo, 42% ≤24 mo [D] | Grid Strategies/Brattle June 2026 p. 29 [F-2] |
| **MISO DPP-2025** | — | BESS −57% of 10 GW by Apr 2026, mostly at DP1 | — | Modo [F-2] |
| **SPP 2024 DISIS** (first under SPP's Order 2023 compliance) | **>30%** withdrawn before Phase 1; 260 projects / 66.5 GW at Phase 1 (13 Mar 2026), $30.2B upgrades, median $375/kW | DP outcome not found | SPP P1→P2 attrition by cluster: 1701 32%, 1702 13%, 1801 14%, 1802/1901 21%, 2001 10%, 2101 30%, **2201 53%, 2301 40%**; P1→latest: 44–64% pre-2022, **82% / 78%** for 2201 / 2301 [D] | https://newsletter.interconnection.fyi/p/spps-disis-2024-phase-1 [F-2]; `data/spp_restudy.json` [D] |
| **CAISO C15** | 541 → **255 resubmitted (−53%)** → 177 validated → **145 studied (68 GW)**; −73% by count overall | pending | CAISO 2015–19: **58%** ≤12 mo; 2020–21: 18% ≤12 mo, 46% ≤24 mo; **2023 cohort (C15): 1% ≤12 mo, 46% ≤24 mo** [D] | Grid Strategies p. 41 [F-2]; `grid_targets.json` [D] |
| **ISO-NE TCS** | — | most new projects withdrew after average NU cost of ~$178M per project | ISO-NE 2023 cohort 71% ≤24 mo vs 39% (2015–19) [D] | RTO Insider 22 Oct 2026 [F-2] |
| **NYISO C24** | no count found | — | NYISO 2023 cohort 18% ≤24 mo vs 44% (2015–19) [D] | missing |

Withdrawal shares by RTO and request cohort, from the repo's LBNL replay (`data/grid_targets.json`, `scripts_ix/wd.py`) [D]; each cell is ≤12 mo / ≤24 mo:

| RTO | 2015–19 | 2020–21 | 2022 | 2023 |
|---|---|---|---|---|
| CAISO | 0.58 / 0.60 | 0.18 / 0.46 | (n = 2) | 0.01 / 0.46 |
| ISO-NE | 0.28 / 0.39 | 0.18 / 0.27 | 0.27 / 0.40 | 0.26 / 0.71 |
| MISO | 0.16 / 0.42 | 0.20 / 0.30 | 0.13 / 0.14 | 0.06 / 0.15 (n = 33) |
| NYISO | 0.33 / 0.44 | 0.34 / 0.42 | 0.29 / 0.36 | 0.18 / 0.18 |
| PJM | 0.30 / 0.42 | 0.15 / 0.20 | 0.09 / 0.17 | 0.00 / 0.02 (queue closed) |
| SPP | 0.14 / 0.22 | 0.00 / 0.07 | 0.08 / 0.51 | **0.51 / 0.79** |
| ERCOT | 0.10 / 0.17 | 0.06 / 0.10 | 0.03 / 0.10 | 0.05 / 0.08 |

Reading [J]:
- **Exits moved earlier, before the first study, where deposits come due:** PJM TC2's 1,835, MISO's ~50%, CAISO's −53%, SPP's >30%. Attrition at results is about as high as before (PJM TC1 32–44% per stage; SPP 2201/2301 40–53% P1→P2, up from 10–32%), because it responds to revealed cost (Johnston, Liu & Yang 2025).
- **Post-agreement exits are low:** PJM 7 of 130 over ~6 months.
- **No post-Order 2023 cohort has reached COD**, so the effect on completion is unmeasured.
- The repo's `q_min_law` (0.10, 0.25, 0.40) remains consistent with these figures. The *new* information is the stage profile.

### Sketch: modelling Order 2023 discipline in the agents (item 3; not yet modelled)
Changes would go in `grid.py` (not made; repo read-only). Per RTO, they apply to requests with `t0 ≥ o2023_month[r]`: PJM Cycle 1 Apr 2026; MISO DPP-2023 Oct 2023; CAISO C15 Apr 2023 (resubmission Oct 2024); SPP DISIS 2024 (then CPP Mar 2026); NYISO C24 Aug 2024; ISO-NE TCS 2025.

1. **Entry screen:** keep `q_min_law`, which drops requests least likely to complete. It is calibrated to the pre-study exits above (PJM Cycle 1 0.12–0.22, MISO 0.5, CAISO 0.53, SPP > 0.3).
2. **Forfeiture at each decision point:** a request at result k stays iff `value − cost_k > −F_k`. F_k is the deposit lost on exit:
   - MISO: M2 $4k/MW × {10, 35, 75, 100%}
   - PJM: readiness deposits per DP
   - SPP: FS1 = max($8k/MW, 20% GRID-C)
   - CAISO/NYISO/ISO-NE: Order 2023 pro forma, about 2×–3× the study deposit plus $/MW
   
   Because forfeiture *raises* holds, check that a forfeiture large relative to value does not cut stage attrition below PJM TC1's observed 32–44%. If it does, F is too high or the screen too weak.
3. **Calibration targets** for the post-reform stage profile:
   - PJM TC1 stage shares 0.32 / 0.44 / 0.33
   - SPP 2201/2301 P1→P2 0.53 / 0.40
   - PJM post-agreement withdrawal ≈ 7/130 per 6 months, about 0.11 a year
4. **Current-law hold:** set a `lag_law` < 1 for post-reform requests (R4 suggested 0.5–0.7 for MISO after ER26-3813), so Sec.2106's `lag_2106` acts on the residual only.
5. **Check:** the forward 2023–26 cohorts' 24-month withdrawal shares should land near the table above (SPP 0.79, ISO-NE 0.71, CAISO 0.46). Their pre-entry exits never appear in LBNL, so compare like with like.

---

## 4. Sec.2106 effect on study speed: evidence from single-decision-point-like regimes

| Regime | Measure | Value | Source |
|---|---|---|---|
| ERCOT (single serial process, no restudy) | screening start (or FIS request) → IA signed, by IA year | 2020 **22.1**, 2021 18.2, 2022 21.5, 2023 21.8, 2024 21.6, 2025 **23.0**, 2026 23.2 months (n 18–222 per year) [D]; LBNL 2015–19 request→IA 23.0 | ERCOT GIS Nov 2026; `scripts_ix/ercot_fis.py`; `data/interconnection_benchmark.json` |
| ERCOT | FIS request → FIS approval, by approval year | 2024 18.5, 2025 27.1, 2026 31.0 months (median; rising with volume; most IAs are already signed by approval) [D] | same |
| SPP DISIS (two phases + restudies; pre-CPP) | P1 → P2 posting months | 5.7, 6.3, 8.0, 10.2, 11.0, 13.3, 16.1, 16.8 for clusters 1701→2301. Correlation with cluster size 0.75, with cluster year 0.99 [D] | `data/spp_restudy.json` |
| SPP CPP (one DP) | on paper | 180-day ICS + 20 BD DP ≈ 7 months to the decision; first window closes ~Jan 2027; first GIAs ~Dec 2027 [F-2] | ER26-414 order; R4 |
| PJM cycles (3 DPs) | actual SIS durations | TC1 120/183/152 d against tariff 120/180/180; TC2 117/185 d [F] | `dl/pjmstats.txt` |
| ISO-NE TCS | study to interim report | ~8 months against a 360-day target [F] | `dl/isone_memo.txt` |
| NYISO C24 | Phase 1 | ~15 months against a ~190-day plan [F] | R4 |
| CAISO C15 | start → first results | 1 Jun – Nov 2025, about 5 months on schedule, after an ~18-month pause for reforms [F] | `dl/caiso_dd.txt` |

Reading [J]:
- Study durations track **volume and calendar** (SPP r = 0.99 with year; ERCOT FIS times rising with 2024–26 volume), not the number of decision points.
- ERCOT's request→IA time is flat at 21–23 months through a large volume rise, because IA signing does not wait for FIS approval. That is a structural difference s.228 does not mandate.
- No regime with a single decision point has a measured before/after change in study time. SPP's CPP will give the first observation in about 2027–28.
- This supports the user's **central 0** for a direct speed effect, with the remaining room in `ix_2106` (0 / 0 / 0.25). The speed gain from a single decision point already enters the model through `sdp_gap_2106`, which replaces the restudy round. Adding a separate study-speed cut would double count [J].

---

## 5. SPP RTO West and FERC large-load actions

### 5a. SPP RTO West
- **[F-2]** RTO operations went live **1 Apr 2026**, the first RTO spanning the Eastern and Western Interconnections. It is led by nine load-serving utilities, including Tri-State, Basin Electric and WAPA (UGP-West, CRSP, Rocky Mountain), adding AZ, CO, MT, NE, NM, UT and WY to give a 17-state footprint.
- **Size [F-2, FERC's SPP market page via search]:** more than **5,000 MW of peak demand** and **more than 7,000 MW of generating capacity**; it nearly doubles SPP's area. The East and West are linked by three DC ties totalling **510 MW**.
- **Context [F-2]:** SPP peak was ~56 GW in 2024; SPP forecasts 97 GW by 2035, and a later deck shows 75 GW now and 110 GW in 10 years with large loads.
- Sources:
  - https://prpa.org/news-releases/spp-and-member-utilities-successfully-complete-historic-western-expansion/
  - https://www.oati.com/insights/spp-western-expansion/
  - https://www.yesenergy.com/blog/spps-rto-expansion-is-now-live
  - https://ferc.gov/industries-data/electric/electric-power-markets/spp (403 to me; figures via search)
- **Missing:** member-level MW, and whether western interconnection requests enter the same CPP cluster. I found no CPP queue split by interconnection.

### 5b. FERC large-load actions, 2025–26
- **RM26-4:** DOE's §403 proposal led to an ANOPR (late 2025).
  - FERC chose **show-cause orders, not a rule**: six orders of 18 Jun 2026, EL26-67 to -72 [F].
  - Each asks the RTO to justify its tariff or propose changes within 60 days (90-day abeyance option), and to file an informational report on generation adequacy within 30 days [F/F-2].
  - Proposed large-load definition: >50 MW, >69 kV [F-2].
  - PJM is in abeyance, with responses due 16 Nov 2026 [F-2].
  - No final rule or merits order found.
- **PJM co-location:**
  - **18 Dec 2025** order, 193 FERC ¶ 61,217 (EL25-49): PJM's tariff found unjust and unreasonable; directs new transmission services for co-located load, provisional interconnection, and service below nameplate.
  - **16 Apr 2026** (ER26-1088): compliance accepted in part.
  - **18 Jun 2026** (EL25-49-002): rehearing order, 195 FERC ¶ 61,209 [F-2/F citations in EL26-67].
- **Generator-side fast lanes serving loads:**
  - PJM EIT: accepted 9 Jun 2026, ~10 a year, ≥250 MW.
  - SPP HILL/HILLGA: generation limited to serving a HILL, within two substations, 194 FERC ¶ 61,031; and CHILLS, 195 FERC ¶ 61,196.
  - MISO ERAS: 68-project cap; 58 projects / ~29 GW studied; ~70% gas.
  - [F, EL26-67 text; R4]
- **Sizing the effect on generator queues:**
  - **Measured [F-2]:** the requested mix shifted to gas: PJM Cycle 1 48% gas, MISO DPP-2026 51% gas, LBNL 2025 active gas 253 GW (+86%), SPP DISIS 2024 gas 17.7 of 66.5 GW. Fast lanes are capped and gas-heavy (ERAS ~29 GW total).
  - **Missing:** an estimate of how many generator requests the large-load orders add or displace. The show-cause orders have no merits outcome yet, and no RTO has published a generator-queue count tied to large-load service.

### Sketch: modelling SPP West and large loads (item 5; not yet modelled)
1. **SPP West:** from Apr 2026, move about 5 GW of peak load and about 7 GW of fleet out of the model's "West" region into "SPP". Requests at western SPP sites then follow SPP current law (the CPP, so `cpp_law_2106 = "compliant"` and no Sec.2106 change). Adjust SPP's `scarcity_beta` input (the projected shortfall share) for the larger peak. The 510 MW DC ties limit East–West sharing; treat the two as separate adequacy zones with a 0.5 GW transfer. Data needed: the West members' queue requests (not found).
2. **Large loads (exogenous demand):** they already enter through `adequacy_2026.json` load forecasts and `scarcity_beta`. Add a **fast-lane queue**:
   - **Capacity:** per RTO, a capped annual throughput (PJM EIT ~10 requests/yr to Dec 2027; MISO ERAS 68 projects to intake ~Aug 2027; SPP HILLGA uncapped but site-limited).
   - **Timing:** a ~10–12 month request→IA time.
   - **Eligibility:** a technology mix of 70% gas.
   - **Interaction:** lane requests are removed from the cluster, which lowers cluster volume and so `kappa`-driven costs.
   - **Policy switch:** a lever `ll_order` ∈ {none, conditional service}. Under "conditional", generators serving a large load get interim service with a shorter study (a multiplier of about 0.5 on IX for that lane [J; no data]), with probability `p_ll` = 0.5 [A] that FERC orders it by 2028.
   - **Calibration:** match the lane's share of 2025–26 agreements (MISO ERAS ~18 GW signed by Sep 2026 [F-2]).

---

## Parameter summary

| Parameter | Repo now | Proposed low / central / high | Basis |
|---|---|---|---|
| `sdp_gap_2106` | 4 / 6 / 8 | **3 / 5 / 8** | ERCOT 4.2 median (after-FIS cases); ISO-NE 5.0 (first result), 3.0 (final); PJM TC1 3–5; MISO 3.5–8.5; SPP CPP 2–6.5 |
| `adopt_corr_2106` | 0 / 0.7 / 1 | **0.3 / 0.7 / 0.95** | 12/12 identical first-order outcomes (O2023, O845); posterior median 0.70–0.79; divergent second rounds and O1920 timing |
| Sec.2106 study-speed cut (`ix_2106`) | 0 / 0 / 0.25 | keep 0 / 0 / 0.25 | no measured speed effect of single-decision designs; durations track volume |
| `q_min_law` | 0.10 / 0.25 / 0.40 | keep | pre-study exits 0.12–0.53 |
| New (sketch): post-reform stage attrition target | — | PJM 0.32 / 0.44 / 0.33; SPP P1→P2 0.40–0.53; post-IA 0.11/yr | §3 |
| New (sketch): SPP West | — | +5 GW peak, +7 GW fleet into SPP from Apr 2026 | §5a [F-2] |

## Data still missing
- Request-level study-result → GIA dates in any FERC RTO.
- MISO, CAISO and ISO-NE second Order 2023 compliance orders.
- Order 845 orders not read (search summaries only).
- No FERC orders yet on Order 1920 compliance.
- SPP 2024 DISIS DP1 withdrawals; NYISO C24 withdrawal counts.
- SPP West member MW and western queue.
- Large-load show-cause responses and outcomes.
- Raw LBNL workbook not on disk (emp.lbl.gov 403).
