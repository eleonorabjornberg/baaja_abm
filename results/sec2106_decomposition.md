# Where the Sec.2106 gain comes from (grid agents)

Mean [5th, 95th percentile] across 100 paired runs; every case is paired with current law under the same seeds, political draws and assumption changes. New capacity excludes relicensed hydro. GW online by Nov 2041.

## A. Sec.2106 by component

The single decision point removes the current-law re-study round (the cost of those who stay moves with the withdrawn share above SPP's, restudy_rho, and by a request-level change drawn from SPP's, scaled by restudy_scale, and the agreement comes restudy_months later). Published locations add a share of requests at sites the provider has studied, at a fixed fee. The entry screen keeps out the requests least likely to complete.

| case (every RTO adopts unless p=0.5) | BAAJA minus current law, new GW | of which Sec.2106 | RTO regions, GW |
|---|---|---|---|
| without Sec.2106 | +3.4 [+2.1, +4.7] |  | +2.4 [+1.2, +3.8] |
| single decision point only | -20.9 [-24.9, -16.7] | -24.3 | -21.9 [-25.5, -17.7] |
| + published locations (no screen) | -18.7 [-22.8, -14.4] | -22.1 | -19.7 [-24.0, -15.5] |
| + relative screen (central) | -19.4 [-24.5, -14.5] | -22.9 | -20.5 [-25.1, -15.7] |
| + absolute screen instead | -36.7 [-42.7, -31.1] | -40.1 | -37.7 [-43.4, -32.0] |
| relative screen, no published locations | -21.7 [-26.1, -16.7] | -25.1 | -22.7 [-27.0, -17.6] |
| p=0.5: no screen | -6.6 [-21.0, +4.3] | -10.0 | -7.6 [-22.3, +3.2] |
| p=0.5: relative screen (central) | -7.0 [-22.5, +4.3] | -10.5 | -8.0 [-23.2, +3.2] |
| p=0.5: absolute screen | -15.1 [-41.0, +4.3] | -18.5 | -16.1 [-41.8, +3.2] |
| Titles I-II only (no Sec.2106, no Sec.2109) | +1.0 [+0.3, +2.2] | -2.4 | +0.5 [+0.0, +1.6] |
| p=0.5 without Sec.2109 | -9.4 [-24.3, +1.6] | -12.8 | -9.9 [-24.7, +0.9] |

## B. The current-law re-study round

Both current law and the bill change. With no re-study round under current law, Sec.2106's single decision point has nothing to remove.

| current-law re-study round or hazard (law and bill) | current law new GW | without Sec.2106 | single decision point only | every RTO, full Sec.2106 | p=0.5, full Sec.2106 |
|---|---|---|---|---|---|
| central (rho 0.1, SPP cost changes at scale 1, 17 months) | 900 | +3.4 | -20.9 | -19.4 | -7.0 |
| no request-level cost change (scale 0) | 819 | +3.4 | +8.7 | +10.2 | +6.4 |
| costs unchanged by re-study | 822 | +3.4 | +7.8 | +9.3 | +6.0 |
| months=8 (Order No. 2023 pro forma) | 900 | +3.4 | -22.3 | -20.7 | -7.6 |
| no re-study round | 821 | +3.4 | +3.4 | +5.3 | +4.2 |
| no background withdrawal during the round | 929 | +3.8 | -33.2 | -31.7 | -12.2 |
| MISO later hazard = PJM's | 911 | +3.4 | -23.1 | -21.9 | -8.2 |

## G. Readings of Sec.2106

Paired with the central current law. 'Only published locations skip the round' reads the single decision point as limited to requests at studied sites, where 'any limitations from contingencies' can be known in advance; 're-study cost change kept' keeps current law's cost changes but takes the decision at the first result; 'screen ranked by value' ranks requests for the entry screen by private value alone, not by the chance of completing. 'SPP-style' reads Sec.2106 on SPP's consolidated planning process (FERC ER26-414): every new request in an adopting RTO pays a fixed per-MW charge for network upgrades, known before it enters (the region's median network cost, which in SPP equals its preliminary GRID-C rate of $72/kW; or the mean allocated cost, a sensitivity), plus its own point-of-interconnection cost, known at the single decision; nothing is re-studied.

| reading of Sec.2106 (every RTO adopts unless p=0.5) | BAAJA minus current law, new GW | RTO regions, GW |
|---|---|---|
| + relative screen (central) | -19.4 [-24.5, -14.5] | -20.5 [-25.1, -15.7] |
| only published locations skip the round | +4.0 [+0.9, +6.8] | +3.0 [+0.2, +5.8] |
| re-study cost change kept | +10.3 [+6.8, +14.0] | +9.3 [+5.9, +12.8] |
| re-study cost known, sign at current-law date | +5.2 [+2.5, +7.7] | +4.2 [+1.3, +6.7] |
| SPP-style: fixed network charge for every request | -45.2 [-51.6, -38.7] | -46.2 [-52.8, -39.3] |
| SPP-style, charge at the mean allocated cost | -71.9 [-78.7, -65.1] | -72.9 [-79.5, -66.2] |
| SPP-style, no screen | -45.0 [-51.6, -38.6] | -46.0 [-52.8, -39.3] |
| screen ranked by value | -56.8 [-63.4, -50.4] | -32.8 [-37.9, -27.9] |
| p=0.5: relative screen (central) | -7.0 [-22.5, +4.3] | -8.0 [-23.2, +3.2] |
| p=0.5: only published locations skip the round | +3.5 [+0.9, +6.1] | +2.5 [+0.1, +4.6] |
| p=0.5: re-study cost change kept | +6.3 [+2.2, +12.0] | +5.3 [+1.6, +10.8] |
| p=0.5: re-study cost known, sign at current-law date | +4.1 [+1.8, +7.2] | +3.1 [+1.0, +6.2] |
| p=0.5: SPP-style: fixed network charge for every request | -19.2 [-50.5, +4.3] | -20.2 [-51.9, +3.2] |
| p=0.5: SPP-style, charge at the mean allocated cost | -34.4 [-76.8, -1.5] | -35.5 [-78.0, -2.7] |
| p=0.5: screen ranked by value | -45.8 [-62.3, -33.6] | -21.9 [-35.6, -11.2] |

## S. SPP's current law

Central: SPP's current law is its consolidated planning process from 1 Mar 2026, which FERC finds compliant (s.228(d)), so Sec.2106 changes SPP only through Secs. 2109-2110. Below, SPP keeps its pre-2026 re-study round under current law instead, as in the model before this change.

| reading (every RTO adopts) | SPP pre-2026 law: new GW | of which SPP | SPP CPP law (central): new GW | of which SPP |
|---|---|---|---|---|
| + relative screen (central) | -24.6 [-29.3, -19.8] | -5.0 | -19.4 | +0.2 |
| SPP-style: fixed network charge for every request | -57.1 [-64.6, -49.3] | -11.7 | -45.2 | +0.2 |
| only published locations skip the round | +2.3 [-0.4, +6.1] | -1.5 | +4.0 | +0.2 |
| re-study cost change kept | +12.8 [+9.0, +16.6] | +2.7 | +10.3 | +0.2 |

## By region: the entry screen

| region (every RTO adopts) | no screen | relative screen | screen effect | absolute screen | throughput / arrivals | zero-cost share | cost spread (sigma) |
|---|---|---|---|---|---|---|---|
| CAISO | -1.7 | -1.8 | -0.1 | -3.5 | 1.85 | 0.080 | 1.35 |
| ISO-NE | -2.1 | -2.2 | -0.1 | -3.3 | 0.68 | 0.011 | 1.39 |
| MISO | -7.4 | -6.8 | +0.7 | -7.5 | 0.59 | 0.025 | 1.21 |
| NYISO | -3.4 | -3.5 | -0.1 | -5.3 | 0.56 | 0.031 | 1.04 |
| PJM | -5.3 | -6.4 | -1.1 | -18.3 | 0.97 | 0.137 | 1.50 |
| SPP | +0.2 | +0.2 | +0.0 | +0.2 | 0.77 | 0.041 | 1.11 |

## C. PJM and MISO counterfactuals

| counterfactual (every RTO adopts) | PJM, full Sec.2106 | PJM, no screen | MISO, full Sec.2106 | MISO, no screen |
|---|---|---|---|---|
| as calibrated | -6.4 | -5.3 | -6.8 | -7.4 |
| PJM zero-cost share = MISO's | -7.2 | -6.8 | -6.8 | -7.4 |
| PJM cost spread = MISO's | -6.4 | -5.3 | -6.8 | -7.4 |
| MISO throughput = PJM's | -6.4 | -5.3 | -9.1 | -7.7 |

| post-rule requests that sign (every RTO adopts, mean per run) | with zero upgrade cost |
|---|---|
| PJM, Gas | 11 of 54 |
| MISO, Gas | 5 of 262 |
| PJM, Onshore wind | 3 of 6 |
| MISO, Onshore wind | 5 of 32 |
| PJM, Solar | 107 of 152 |
| MISO, Solar | 21 of 118 |
| PJM, Storage | 96 of 98 |
| MISO, Storage | 24 of 26 |

## E. More or sooner

Capacity from new requests in RTO regions. 'Ever complete' counts requests that reach operation after Nov 2041 too; the difference is capacity the bill brings forward rather than adds.

| case | new RTO requests online by Nov 2041, GW | that ever complete, GW | sooner, not more | requests made in the rule's first six years: online by Nov 2041 | that ever complete |
|---|---|---|---|---|---|
| without Sec.2106 | +2.2 | +4.0 | -1.8 | +1.5 | +1.5 |
| + published locations (no screen) | -20.0 | -36.3 | +16.3 | -19.6 | -20.3 |
| + relative screen (central) | -20.7 | -38.6 | +17.9 | -20.9 | -21.7 |
| p=0.5: relative screen (central) | -8.3 | -15.4 | +7.1 | -8.7 | -9.1 |

