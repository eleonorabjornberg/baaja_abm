# Sec.1401 and the 2025-26 federal halts of permitted energy projects

Prepared 19 Dec 2026 for calibrating `halt_mult_1401_build` (central 0.15) and `halt_mult_1401` (central 0.6) in `baaja/params.py`. The repo was not edited. The calculation script is `/tmp/claude-0/-home-user/00dd3974-5845-56d0-a07d-49d6a490e0dd/scratchpad/research/halts_calc.py`.

## 1. Sec.1401: the enacted text that matters (v62.txt, p.169-181)

**Coverage, (a)(1).** A "covered project or action" is one "with a non-Federal project sponsor that has secured all necessary Federal authorizations or permits for construction or operation." A project that is still missing any federal permit gets no protection from 1401 at all.

**The bar, (b)(1).** For covered projects, an agency "shall not take any new action that would revoke, rescind, withdraw, terminate, suspend, vacate, remand, reopen, materially amend, or materially alter a Federal authorization or permit in effect on or after November 6, 2026, or take any other action to interfere with or prevent the construction or operation at normal capacity of a project that has secured all necessary Federal authorizations and permits, unless—"

The exceptions, verbatim:
- (A) the Federal department or agency takes such action in response to an order by a court of competent jurisdiction;
- (B) the holder of the Federal authorization or permit has materially breached the terms of the Federal authorization or permit or otherwise materially violated applicable law;
- (C) the Federal authorization or permit was obtained through fraud, intentional concealment, or material misrepresentation;
- (D) such action is necessary to prevent immediate, specific, urgent, substantial, and proximate harm or damage to life, property, human health, the environment, national security, or defense that is based on new information that was not considered in the underlying environmental review process or final agency action for the Federal authorization or permit;
- (E) the Federal department or agency has received a request from the holder of the Federal authorization or permit for the covered project or action to take such action; or
- (F) such action is taken pursuant to any applicable law or regulation.

**Other provisions that bear on the halt rate:**
- (b)(2): an action under (D) must be narrowly tailored.
- (b)(3): before acting, the agency must give the holder written notice with a detailed explanation, the statutory authority and the evidence.
- (b)(4)(B): the burden of proof is on the agency to show that one of (A)-(F) applies, notwithstanding the APA.
- (b)(4)(D): if the agency fails, the holder gets reinstatement, an injunction against new actions without a court order, fees, delay costs, and, for bad faith, 25-50% of all development and construction costs, paid from the Judgment Fund.
- (b)(4)(E): if a stop-work order issued in the 2 years before enactment was enjoined or stayed, any new action against that project "shall have no force or effect" until the agency first obtains a court order from the same judge. This covers the five Dec 2025 projects and Revolution Wind's Aug 2025 order. It does not void the 2025 orders themselves, so the param note on `halt_mult_1401_build` ("voids the 2025 orders") overstates it.
- (c) savings clause: "Nothing in this section limits or modifies any authority under any applicable law, compact, or treaty." Together with (F), this is the main textual support for reading the exceptions as swallowing the rule.

## 2. Every federal halt of an issued energy approval, Jan 2025 - Dec 2026

Stage is "build" for projects under construction or operating, and "pre" for projects not yet under construction.

"Covered?" asks whether the project held all its federal permits at the time of the action. Projects that did not are outside 1401 entirely.

The last three columns are my reading of whether 1401 would still allow the action: 1 = allowed, 0 = barred, 0.5 = genuinely contestable. The three readings are defined below the table.

| # | Date | Project (GW) | Stage | Action | Authority cited | Outcome under current law | Covered? | Narrow | Central | Broad |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Motion 28 Feb 2025; granted 14 Mar 2025 | Atlantic Shores South (2.8) | pre | EPA asked its Environmental Appeals Board (EAB) to remand the OCS Clean Air Act permit | EPA's inherent reconsideration authority, citing the 20 Jan 2025 wind memo; EAB procedure under 40 CFR 124 | Remanded over the developer's objection; reconsideration denied 15 Apr 2025. Project stalled, COP later remanded (#14) | No: the air permit was still under appeal, so not final | 1 | 1 | 1 |
| 2 | 16 Apr 2025 | Empire Wind 1 (0.81) | build | BOEM Director's Order halting all OCS work | Undisclosed "serious issues" with the approval and an unreleased NOAA report. The order text was not retrieved; it likely follows the same Part 585 template as #5 | Lifted by amended order 19 May 2025 (33 days) | Yes | 0 | 0 | 1 |
| 3 | 7 Jul 2025 | US Wind / Maryland (≈2.0) | pre | EPA said the OCS air permit must be reissued because of a defect in the appeal notice; EAB remand | 40 CFR 124 / 40 CFR 55 procedural correction | Reissue pending (not confirmed) | Yes (probably) | 0 | 1 | 1 |
| 4 | 6 Aug 2025 | Lava Ridge, ID (≈1.0) | pre | Interior rescinded BLM's Dec 2024 ROD and right-of-way | Review under the Jan 2025 memo; "crucial legal deficiencies" (unspecified); inherent and FLPMA authority | Cancelled; no lawsuit found | Yes (probably) | 0 | 0 | 1 |
| 5 | 22 Aug 2025 | Revolution Wind (0.704, 80% built) | build | BOEM Director's Order halting all OCS work | 43 USC 1337(p)(4); 30 CFR 585.102(a) and 585.106(a); "national security interests" (order text read) | Preliminary injunction (D.D.C., Lamberth) 22 Sep 2025 (31 days) | Yes | 0 | 0 | 1 |
| 6 | Mid-Sep 2025 | US Wind / Maryland (≈2.0) | pre | DOI motion to remand and vacate the COP (D. Md.) | Inherent reconsideration; "identified an error" | Remand denied without prejudice 4 Dec 2025. The developer's own preliminary injunction was also denied for lack of final agency action, so the approval was left in limbo | Yes (probably) | 0 | 0.5 | 1 |
| 7 | 18 Sep 2025 | SouthCoast Wind (≈2.4) | pre | BOEM motion for voluntary remand of the Jan 2025 COP (D.D.C.) | Inherent reconsideration; Jan 2025 memo | Granted 4 Nov 2025, without vacatur. Still under BOEM review in Sep 2026 (13+ months) | No: NMFS take authorization and EPA NPDES permit still pending | 1 | 1 | 1 |
| 8 | 2 Dec 2025 (signalled Sep 2025); renewed 20 Oct 2026 | New England Wind 1 & 2 (≈1.9) | pre | Motion for voluntary remand of the COP (D.D.C., ACK for Whales) | Inherent reconsideration; OCSLA compliance | Held in abeyance Apr 2026; renewed motion pending | Yes ("fully permitted federally") | 0 | 0.5 | 1 |
| 9 | 22 Dec 2025 | Revolution Wind (0.704, 87% built) | build | 90-day lease suspension | 30 CFR 585.417(b), national security, based on a Nov 2025 classified Department of War assessment | Preliminary injunction 12 Jan 2026 (21 days) | Yes | 0 | 0.5 | 1 |
| 10 | 22 Dec 2025 | Empire Wind 1 (0.81, 60% built) | build | Same | Same | Preliminary injunction 15 Jan 2026 (24 days). Summary judgment for BOEM 30 Sep 2026: moot because the order "expired by its terms" | Yes | 0 | 0.5 | 1 |
| 11 | 22 Dec 2025 | Vineyard Wind 1 (0.8, 95% built) | build | Same | Same | Preliminary injunction (D. Mass.) 27 Jan 2026 (36 days). Fully operating 29 Oct 2026 | Yes | 0 | 0.5 | 1 |
| 12 | 22 Dec 2025 | CVOW-C (2.6, ≈70% built) | build | Same | Same | Preliminary injunction (E.D. Va.) 16 Jan 2026 (25 days) | Yes | 0 | 0.5 | 1 |
| 13 | 22 Dec 2025 | Sunrise Wind (0.924, ≈45% built) | build | Same | Same | Preliminary injunction (D.D.C.) 2 Feb 2026 (42 days). 38 of 84 turbines installed Dec 2026; first power | Yes | 0 | 0.5 | 1 |
| 14 | Motion 2025-26; granted 10 Aug 2026 | Atlantic Shores South COP (2.8) | pre | BOEM motion for voluntary remand of the COP (D.D.C., Save LBI v. Commerce) | Inherent reconsideration. The court rejected the argument that BOEM lacks reconsideration authority because OCSLA's suspension and cancellation provisions do not limit COP reconsideration | Granted; case stayed | No (air permit remanded, #1) | 1 | 1 | 1 |
| 15 | 9 Oct 2026 | Revolution Wind COP (0.704; operating since 5 Nov 2026) | build/operating | DOI motion for voluntary remand of the 2023 COP (D.R.I./D.D.C.) | OCSLA reassessment; no new facts cited | Pending | Yes | 0 | 0.5 | 1 |
| 16 | 13 Oct 2026 | Maryland Offshore Wind COP (≈2.0) | pre | DOI renewed motion for remand | OCSLA: fisheries, research, visual impacts, right whale | Pending | Yes (probably) | 0 | 0.5 | 1 |

**Not counted, with reasons:**
- **20 Jan 2025 presidential wind memo.** It froze new approvals and ordered a review of existing leases but did not itself act on an issued permit. It was vacated by the D. Mass. court on 8 Dec 2025.
- **DoD wind-clearance freeze from Aug 2025.** This held up pending reviews, not issued approvals, so it belongs to 1402. It was enjoined nationwide on 6 Aug 2026 in Renewable Northwest v. Hegseth.
- **Esmeralda 7 solar.** It was never approved.
- **Grain Belt Express loan guarantee, cancelled Jul 2025.** It is financing, not "necessary" for construction under (a)(2).
- **Boulder City BLM solar right-of-way switched to a data center.** It is not an energy halt.
- **Lease buybacks (TotalEnergies, Bluepoint/Golden State, Invenergy, Duke, RWE; Mar-Aug 2026; about $3.9bn).** These were relinquishments the holders requested, so they fall under exception (E), and the leases were not fully permitted projects.
- **Court-ordered vacaturs (Rio Grande LNG, Commonwealth LNG state permit).** These were not agency actions, and (A) would cover them.
- **Gas and pipeline projects.** I found no agency-initiated halts of issued approvals in 2025-26.
- **Onshore solar, storage and transmission.** No revocation of an issued federal approval was found.
- **Pending private petitions to rescind the Vineyard Wind 1 COP and the Sunrise NPDES permit.** No agency action was taken.

**Watch item, post-enactment and unconfirmed: DoD asked the FAA to invalidate DNHs.** Plaintiffs in Renewable Northwest allege that around 8 Dec 2026, days after the Pentagon cleared 77 onshore wind projects and moved 33 more to the FAA, it asked the FAA to invalidate the Determinations of No Hazard (DNHs) already issued for these projects (The Hill / Yahoo, 18 Dec 2026). No FAA action is confirmed and no GW figure is available. If the FAA acts, this is the first live 1401 test. It would be pre-construction onshore wind, and for projects on private land the DNH may be the only federal permit, so they would be covered. The FAA could invoke (F) through its 14 CFR 77 procedures or (D) for national security, but the information is not new. Under the central reading this event would score 0.5.

## 3. How the readings are scored

**Narrow (purposive).** Courts avoid reading (F) and (c) so that they swallow (b)(1) (the surplusage canon). (F) then requires a law that specifically mandates or authorizes this action in these circumstances, with its conditions met under the agency's burden. Inherent reconsideration authority and generic "compliance" provisions do not qualify. A voluntary remand is not "in response to" a court order when the agency itself asks for it. (D) fails for every event: judges found no specific or explained harm, and nothing was "immediate."

**Central.**
- An express regulation authorizing that type of action can satisfy (F). Examples are 585.417(b) suspensions and EPA's Part 124 remands. But the agency must still carry the burden that the regulation's own trigger ("necessary for reasons of national security") is met. The Jan-Feb 2026 judges found it was not, which is why the Dec 2025 suspensions score 0.5 rather than 1.
- A court-granted remand of a covered project could fall under (A), or could be the barred "new action that would ... remand". I score these 0.5.
- Inherent-authority revocations and halts scored 0. These are Lava Ridge and the Empire/Revolution orders citing only 585.102 and 585.106.

**Broad (literal).** "Any applicable law or regulation", plus the (c) savings clause, covers every action that has any legal hook. All 16 events are allowed.

Uncovered projects (#1, #7, #14) are outside 1401, so they score 1 under every reading.

## 4. Data-based residual: share of halts 1401 would still allow

| Stage | Base | Narrow (count / GW) | Central (count / GW) | Broad |
|---|---|---|---|---|
| Construction or operating | 8 events, 8.1 GW | 0.00 / 0.00 | 0.38 / 0.41 | 1.00 |
| Pre-construction, all events | 8 events, 16.9 GW | 0.38 / 0.47 | 0.69 / 0.77 | 1.00 |
| Pre-construction, covered projects only | 5 events, 8.9 GW | 0.00 / 0.00 | 0.50 / 0.56 | 1.00 |

**Which base to use.** `HALT_YR` was fitted on the 2025-26 record including the uncovered projects, so the "all events" row is the consistent base for the multiplier. Count weighting fits a per-project hazard better than GW weighting.

**What drives the construction central value.** Five of the eight construction events are the Dec 2025 suspensions under the express suspension regulation 585.417(b). If courts hold the agency to that regulation's "necessary" trigger under the 1401 burden shift, and score these 0, the central value falls to 0.06. If courts score them 0.25, it is 0.22. This single judgment drives the parameter.

**Facts from the record that the model uses elsewhere:**
- Construction halts under current law lasted 21-42 days (median about 31). All were lifted or enjoined, and none was cancelled.
- Pre-construction actions led to one cancellation (Lava Ridge, plus Atlantic Shores effectively). Two remands are open after 9-13 months, one was denied, and two motions are pending.
- These are consistent with the existing `halt_len_build`, `halt_len_pre`, `p_kill_build` and `p_kill_pre`.

## 5. Proposed values

| Parameter | Low | Central | High | Basis |
|---|---|---|---|---|
| `halt_mult_1401_build` (now 0.05 / 0.15 / 0.5) | 0.05 | **0.38** | 1.0 | Narrow = 0; the 0.05 floor is kept for genuine (B)/(D) cases. Central = central-reading count share (GW share 0.41). High = literal (F) plus (c). |
| `halt_mult_1401` (now 0.3 / 0.6 / 1.0) | 0.38 | **0.69** | 1.0 | All-events count shares under the three readings (GW shares 0.47 / 0.77 / 1.0). |

**How these differ from the current values.**
- **Construction central.** The data put it well above 0.15. The current 0.15 assumes 1401 bars most stop-work orders. But the dominant 2025 instrument, the 585.417(b) suspension, is exactly an action "taken pursuant to [an] applicable ... regulation".
- **Deterrence.** The figures above score legal permissibility only. They do not count the deterrence from (b)(3) notice, the burden shift, and bad-faith damages of 25-50% of project cost. If you want to apply a deterrence factor, it is judgment, not data, and should be labelled [J]. For example, ×0.5 would bring the construction central back to about 0.19.
- **Pre-construction.** The data support a modest rise from 0.6 to about 0.7. Several pre-construction halts hit projects not yet fully permitted, which 1401 does not cover at all.
- **Construction high.** The current 0.5 is below what the literal reading implies (1.0).

## Sources
- Enacted text: `/tmp/claude-0/-home-user/00dd3974-5845-56d0-a07d-49d6a490e0dd/scratchpad/bill/v62.txt`, Sec.1401 (lines 5863-6262).
- Revolution Wind Director's Order, 22 Aug 2025 (text read): https://www.boem.gov/renewable-energy/directorsorder-20250822pdf
- Empire Wind Dec 2025 suspension letter (cites 585.417(b)): https://www.boem.gov/renewable-energy/state-activities/boem-empire-wind-suspension-letter
- Empire Wind May 2025 amendment lifting the halt: https://www.boem.gov/sites/default/files/documents/renewable-energy/state-activities/BOEM%20Directors%20Order%20Empire%20Wind%20Amendment.pdf
- 30 CFR 585.417: https://www.law.cornell.edu/cfr/text/30/585.417
- Harvard EELP offshore wind tracker (dates, remands, buybacks): https://eelp.law.harvard.edu/tracker/federal-offshore-wind-deployment
- Troutman, "Five for Five" (capacities, completion, APA grounds): https://www.troutman.com/insights/five-for-five-how-the-apa-protected-offshore-wind-for-now/
- Jones Day, Mar 2026: https://www.jonesday.com/en/insights/2026/03/offshore-wind-projects-find-success-in-us-courts
- Save LBI v. Commerce, D.D.C. 25-cv-2211, 10 Aug 2026 (Atlantic Shores remand): https://storage.courtlistener.com/pdf/2026/08/10/save_long_beach_island_inc._v._u.s._department_of_commerce.pdf
- SouthCoast remand order, 4 Nov 2025: https://media.wbur.org/wp/2025/11/110425-SouthCoast-Remand-Decision.pdf
- SouthCoast remand motion, Sep 2025: https://media.wbur.org/wp/2025/09/091825-SouthCoastWind-Remand.pdf
- EPA EAB Atlantic Shores docket, OCS 24-01: https://yosemite.epa.gov/OA/EAB_WEB_Docket.nsf/DocketsByAppeal/OCS+24-01
- US Wind / Ocean City, D. Md. opinion: https://www.courtlistener.com/opinion/10758755/mayor-and-city-council-of-ocean-city-maryland-et-al-v-united-states/
- US Wind Oct 2026 remand motion: https://www.offshorewind.biz/2026/10/21/us-govt-seeks-new-review-of-us-winds-maryland-project
- US Wind Sep 2025 vacatur motion: https://www.offshorewind.biz/2025/09/15/trump-administration-moves-to-vacate-federal-approval-for-maryland-offshore-wind-project
- New England Wind remand, Dec 2025: https://offshorewind.biz/2025/12/03/trump-administration-requests-remand-of-federal-approval-for-another-offshore-wind-farm
- New Bedford Light tracker, 11 Dec 2026 (project status): https://newbedfordlight.org/offshore-wind-tracker-whats-happening-to-massachusetts-projects/
- Revolution Wind remand, Oct 2026: https://maritime-executive.com/article/trump-administration-asks-court-to-let-it-re-evaluate-revolution-wind-s-cop
- Revolution Wind, Brown Daily Herald: https://www.browndailyherald.com/article/us-department-of-the-interior-attempts-to-rescind-approval-for-revolution-wind-20261030
- Lava Ridge, DOI release 6 Aug 2025: https://www.doi.gov/pressreleases/interior-department-moves-cancel-reckless-biden-era-approval-lava-ridge-wind-project
- Renewable Northwest v. Hegseth (D. Or.): https://law.justia.com/cases/federal/district-courts/oregon/ordce/3:2026cv01092/194424/125/
- DoD request to the FAA to invalidate DNHs, Dec 2026: https://www.yahoo.com/news/politics/articles/dod-walks-back-advancement-wind-223639509.html
- Empire Wind lift, May 2025: https://www.axios.com/2025/05/19/major-ny-offshore-wind-project-can-resume-trump-officials-say

## Open gaps
- The April 2025 Empire order's cited authority (text not retrieved).
- The exact filing date of the Atlantic Shores COP remand motion.
- Whether the US Wind air permit was reissued.
- Rulings on the Oct 2026 Revolution, Maryland and New England Wind motions.
- Whether the FAA acted on DoD's DNH request.
- GW figures for US Wind (1.1-2.2 GW range in its COP) and New England Wind (791 MW + about 1,080 MW) are approximate.
