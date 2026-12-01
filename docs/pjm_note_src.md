# What should a developer know before the decision binds? A PJM case for Sec.2106

*Note for discussion, December 2026. Numbers are generated from `results/pjm_case.json` and
`data/pjm_tc1.json` by `baaja/brief_numbers.py`; the full brief is `docs/brief.md`.*

## The question

Sec.2106 of the Senate-passed BAAJA (H.R. 2347) requires each RTO's interconnection process to have "(A) a single
decision point; (B) meaningful and nonrefundable financial security; and (C) withdrawal penalties after the
determination of total costs of interconnection and any limitations from contingencies are provided to the customer
that are sufficient to deter speculative projects" (new FPA s.228(a)(3)). The statute does not say which cost estimate the decision follows. I ask what cost and grid
information a developer should have before its decision binds, and when its financial commitment should begin, and I
test the answer on PJM's first transition cycle.

## What PJM's postings show

PJM posted cost estimates for the same Transition Cycle 1 requests four times between May 2024 and May 2026. I follow
the {{tc1:cohort/n ; .0f}} requests in the Phase I posting ({{tc1:cohort/mw ; gw.1f}} GW). A request missing from a
later posting has left; it stays in the denominator and its later costs are recorded as missing.

![PJM TC1: cost estimates by posting and where the capacity left](../figures/pjm_tc1.png)

{{tc1:stages/0/mw_left ; gw.1f}} GW left after Phase I, {{tc1:stages/1/mw_left ; gw.1f}} GW after Phase II and
{{tc1:stages/2/mw_left ; gw.1f}} GW after Phase III, so the cycle took {{tc1:restudy/months_first_to_final ; .0f}}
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

DESIGN_TABLE

TECH_TEXT

BREAK_EVEN_TEXT

## When should financial commitments kick in?

IMPLICATIONS

## The ask

ASK
