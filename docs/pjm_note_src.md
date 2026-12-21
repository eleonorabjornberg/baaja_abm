# What should a developer know before the decision binds? A PJM case for Sec.2106

*Note for discussion, December 2026. Numbers are generated from `results/pjm_case.json` and
`data/pjm_tc1.json` by `baaja/brief_numbers.py`; the full brief is `docs/brief.md`.*

## The question

BAAJA (H.R. 2347) passed the House on 1 December 2026 in the Senate's text and was signed into law on 3 December. Its Sec.2106
requires each RTO's interconnection process to have "(A) a single
decision point; (B) meaningful and nonrefundable financial security; and (C) withdrawal penalties after the
determination of total costs of interconnection and any limitations from contingencies are provided to the customer
that are sufficient to deter speculative projects" (new FPA s.228(a)(3)). The statute does not say which cost estimate the decision follows; FERC's rule, due 18 months after enactment, will. I ask what cost and grid
information a developer should have before its decision binds, and when its financial commitment should begin, and I
test the answer on PJM's first transition cycle.

## What PJM's postings show

PJM posted cost estimates for the same Transition Cycle 1 requests four times between May 2024 and May 2026. I follow
the {{tc1:cohort/n ; .0f}} requests in the Phase I posting ({{tc1:cohort/mw ; gw.1f}} GW). A request missing from a
later posting has left; it stays in the denominator and its later costs are recorded as missing.

![PJM TC1: cost estimates by posting and where the capacity left](../figures/pjm_tc1.png)

{{tc1:stages/0/mw_left ; gw.1f}} GW left after Phase I, {{tc1:stages/1/mw_left ; gw.1f}} GW after Phase II and
{{tc1:stages/2/mw_left ; gw.1f}} GW after Phase III. The cycle took {{tc1:restudy/months_first_to_final ; .0f}}
months to get from the first estimate to the final retool, and about a quarter of the capacity was still there at the
end. At each step the requests that left had higher estimates than those that stayed (at Phase I, a median
${{tc1:stages/0/usd_kw_at_from_median_left ; .0f}}/kW against ${{tc1:stages/0/usd_kw_at_from_median_stayed ; .0f}}/kW).
The requests that reached the final retool saw their estimates fall (median log change
{{tc1:restudy/stayed/median ; .2f}}); wind project AE1-114 went from $63.5 million to $17.4 million. The requests that
left after a later posting had seen theirs rise ({{tc1:restudy/left_after_a_later_posting/median ; +.2f}}). Measured
only on survivors, as my SPP data were, the re-study looks like a cost saving; with the leavers included, the median
request's estimate rose ({{tc1:restudy/pooled/median ; +.2f}}).

## The designs, one choice at a time

I apply Sec.2106 to PJM alone in my agent-based model of the queue, with no entry screen, and compare each design with
PJM's current process under the same random draws. Under the current process the first result comes
{{pjm:_meta/restudy_months_pjm ; .0f}} months before the agreement, TC1's span. Cost revisions come either from SPP's
survivors (the model's central case) or from PJM's pooled requests. Requests made in PJM in the rule's first six
years, GW of nameplate capacity:

| design | months, first result to agreement | GW signing | GW leaving at first result | GW leaving at the agreement stage | PJM GW online 2041 vs today, PJM revisions | same, SPP revisions |
|---|---|---|---|---|---|---|
| current process | {{pjm:PJM TC1 revisions|current process/total/months_result_to_agreement ; .0f}} | {{pjm:PJM TC1 revisions|current process/total/signed ; .1f}} | {{pjm:PJM TC1 revisions|current process/total/left_first ; .1f}} | {{pjm:PJM TC1 revisions|current process/total/left_agreement ; .1f}} | {{pjm:PJM TC1 revisions|current process/pjm_online/mean ; .1f}} (level) | {{pjm:SPP revisions (model central)|current process/pjm_online/mean ; .1f}} (level) |
| binding at the first estimate, sign at once | {{pjm:PJM TC1 revisions|binding at first estimate, sign at first result/total/months_result_to_agreement ; .0f}} | {{pjm:PJM TC1 revisions|binding at first estimate, sign at first result/total/signed ; .1f}} | {{pjm:PJM TC1 revisions|binding at first estimate, sign at first result/total/left_first ; .1f}} | {{pjm:PJM TC1 revisions|binding at first estimate, sign at first result/total/left_agreement ; .1f}} | {{pjm:PJM TC1 revisions|binding at first estimate, sign at first result/diff_pjm_online/mean ; +.1f}} | {{pjm:SPP revisions (model central)|binding at first estimate, sign at first result/diff_pjm_online/mean ; +.1f}} |
| binding at the first estimate, sign at today's date | {{pjm:PJM TC1 revisions|binding at first estimate, sign at current-law date/total/months_result_to_agreement ; .0f}} | {{pjm:PJM TC1 revisions|binding at first estimate, sign at current-law date/total/signed ; .1f}} | {{pjm:PJM TC1 revisions|binding at first estimate, sign at current-law date/total/left_first ; .1f}} | {{pjm:PJM TC1 revisions|binding at first estimate, sign at current-law date/total/left_agreement ; .1f}} | {{pjm:PJM TC1 revisions|binding at first estimate, sign at current-law date/diff_pjm_online/mean ; +.1f}} | {{pjm:SPP revisions (model central)|binding at first estimate, sign at current-law date/diff_pjm_online/mean ; +.1f}} |
| binding after the revised cost, sign at once | {{pjm:PJM TC1 revisions|binding after revised cost, sign at first result/total/months_result_to_agreement ; .0f}} | {{pjm:PJM TC1 revisions|binding after revised cost, sign at first result/total/signed ; .1f}} | {{pjm:PJM TC1 revisions|binding after revised cost, sign at first result/total/left_first ; .1f}} | {{pjm:PJM TC1 revisions|binding after revised cost, sign at first result/total/left_agreement ; .1f}} | {{pjm:PJM TC1 revisions|binding after revised cost, sign at first result/diff_pjm_online/mean ; +.1f}} | {{pjm:SPP revisions (model central)|binding after revised cost, sign at first result/diff_pjm_online/mean ; +.1f}} |
| binding after the revised cost, sign at today's date | {{pjm:PJM TC1 revisions|binding after revised cost, sign at current-law date/total/months_result_to_agreement ; .0f}} | {{pjm:PJM TC1 revisions|binding after revised cost, sign at current-law date/total/signed ; .1f}} | {{pjm:PJM TC1 revisions|binding after revised cost, sign at current-law date/total/left_first ; .1f}} | {{pjm:PJM TC1 revisions|binding after revised cost, sign at current-law date/total/left_agreement ; .1f}} | {{pjm:PJM TC1 revisions|binding after revised cost, sign at current-law date/diff_pjm_online/mean ; +.1f}} | {{pjm:SPP revisions (model central)|binding after revised cost, sign at current-law date/diff_pjm_online/mean ; +.1f}} |

Every column but the last uses PJM's revisions; the SPP-revision figures are in `results/pjm_case.md`. Signing at once
means the agreement comes at the first result; today's date means it comes when it would under the current process.

Three results stand out. First, the signing date does most of the work: every design that signs at once adds capacity, and with the
agreement at today's date binding at the first estimate loses capacity on both sets of revisions. Second, which cost the decision follows matters less on PJM's revisions than on
SPP's: binding after the revised cost, signing at once, adds
{{pjm:PJM TC1 revisions|binding after revised cost, sign at first result/diff_pjm_online/mean - pjm:PJM TC1 revisions|binding at first estimate, sign at first result/diff_pjm_online/mean ; .1f}} GW more than binding at the first estimate on
PJM's revisions and {{pjm:SPP revisions (model central)|binding after revised cost, sign at first result/diff_pjm_online/mean - pjm:SPP revisions (model central)|binding at first estimate, sign at first result/diff_pjm_online/mean ; .1f}} GW more on SPP's, because on SPP's
survivor revisions the first estimate pushes out
{{pjm:SPP revisions (model central)|binding at first estimate, sign at first result/total/left_first - pjm:SPP revisions (model central)|current process/total/left_first ; .1f}} GW of requests the re-study would have kept, against
{{pjm:PJM TC1 revisions|binding at first estimate, sign at first result/total/left_first - pjm:PJM TC1 revisions|current process/total/left_first ; .1f}} GW on PJM's. Third, solar carries most of the effect. It is
{{pjm:PJM TC1 revisions|current process/by_type/Solar/left_first ; .0f}} of the {{pjm:PJM TC1 revisions|current process/total/left_first ; .0f}} GW that leave at the first result today, and binding at the first estimate,
signing at once, changes the solar that signs by
{{pjm:PJM TC1 revisions|binding at first estimate, sign at first result/by_type/Solar/signed - pjm:PJM TC1 revisions|current process/by_type/Solar/signed ; +.1f}} GW on PJM's revisions and
{{pjm:SPP revisions (model central)|binding at first estimate, sign at first result/by_type/Solar/signed - pjm:SPP revisions (model central)|current process/by_type/Solar/signed ; +.1f}} GW on SPP's; storage changes by
{{pjm:PJM TC1 revisions|binding at first estimate, sign at first result/by_type/Storage/signed - pjm:PJM TC1 revisions|current process/by_type/Storage/signed ; +.1f}} and
{{pjm:SPP revisions (model central)|binding at first estimate, sign at first result/by_type/Storage/signed - pjm:SPP revisions (model central)|current process/by_type/Storage/signed ; +.1f}} GW, and gas and wind by {{pjm:PJM TC1 revisions|binding at first estimate, sign at first result/by_type/Gas/signed - pjm:PJM TC1 revisions|current process/by_type/Gas/signed ; .1f}} GW or less. Even where fewer requests
sign, PJM can gain capacity by 2041, because those that sign do so two years sooner.

The threshold is the wait between first result and agreement under today's process. Binding at the first estimate
and signing at once saves that wait and loses the requests the re-study would have kept. I vary the wait in both
arms of the comparison: on SPP's revisions the time saved outweighs the requests lost once the wait exceeds about
{{pjm:_meta/break_even/SPP revisions (model central) ; .0f}} months, and on PJM's revisions once it exceeds about
{{pjm:_meta/break_even/PJM TC1 revisions ; .0f}} months (at the {{pjm:_meta/sweep_gap/PJM TC1 revisions/0 ; .0f}} months of the calibrated model the design changes PJM's capacity by
{{pjm:sweep X=0 PJM TC1 revisions|binding at first estimate, sign at first result/diff_pjm_online/mean ; +.1f}} GW). TC1's {{pjm:_meta/restudy_months_pjm ; .0f}} months are above both, so for PJM a rule that binds at the first
estimate gains capacity under either set of revisions, provided the agreement comes with the decision.

## When should financial commitments kick in?

The statute already orders the steps: withdrawal penalties come "after the determination of total costs of
interconnection and any limitations from contingencies are provided to the customer". I read the model as saying
three things about when the financial commitment should start.

1. Tie the agreement to the decision. A binding decision that leaves the agreement where it is today gives up the time
   saving and keeps the loss, so the gain from Sec.2106 depends on the agreement, and the commitment that comes with it,
   following the decision closely.
2. Let the commitment start once the developer has the cost it decides on, including the contingencies the statute
   names. Where re-studies mostly lower costs, as SPP's survivors suggest, a penalty that bites on the first estimate
   pushes out requests that would have stayed; on PJM's pooled data the capacity that costs is about half as large.
3. The faster today's process, the less a first-estimate decision point is worth. In the PJM experiment, on SPP's
   revisions, it costs capacity if the wait from first result to agreement is under about
   {{pjm:_meta/break_even/SPP revisions (model central) ; .0f}} months; I would expect the same in an RTO with a fast process unless its re-studies mostly raise costs.

What I cannot settle with these data is which revisions are right. SPP's are measured on survivors and lean toward
falls; PJM's pooled changes include requests that left, but come from one transition cycle of a process PJM
designed before Order No. 2023. The model also leaves out cost-sharing or caps on revisions after the
decision, which would change what a first estimate is worth to a developer.

## The ask

Do you know of an RTO cluster studied under an Order No. 2023 compliance process that has posted request-level cost
estimates at more than one stage, with withdrawal dates, or of anyone who has assembled such a panel? One such cohort
would tell me whether PJM's pooled revisions or SPP's survivor revisions are closer to what a developer faces at a
Sec.2106 decision point, and the threshold depends on that.
