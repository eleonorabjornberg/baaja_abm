# Where the Sec.2106 gain comes from (grid agents)

Mean [5th, 95th percentile] across 100 paired runs; every case is paired with current law under the same seeds, political draws and assumption changes. New capacity excludes relicensed hydro. GW online by Nov 2041.

## A. Sec.2106 by component

The single decision point removes the current-law re-study round (the cost of those who stay moves with the withdrawn share above SPP's, restudy_rho, and by a request-level change drawn from SPP's, scaled by restudy_scale, and the agreement comes restudy_months later). Published locations add a share of requests at sites the provider has studied, at a fixed fee. The entry screen keeps out the requests least likely to complete.

| case (every RTO adopts unless p=0.5) | BAAJA minus current law, new GW | of which Sec.2106 | RTO regions, GW |
|---|---|---|---|
| without Sec.2106 | +3.8 [+2.5, +5.3] |  | +2.7 [+1.5, +4.0] |
| single decision point only | -22.4 [-26.7, -18.3] | -26.2 | -23.5 [-27.9, -19.8] |
| + published locations (no screen) | -20.3 [-24.5, -16.2] | -24.1 | -21.4 [-25.5, -17.2] |
| + relative screen (central) | -21.1 [-25.7, -16.1] | -24.9 | -22.2 [-27.3, -17.0] |
| + absolute screen instead | -39.4 [-44.5, -33.8] | -43.3 | -40.6 [-45.7, -35.1] |
| relative screen, no published locations | -23.2 [-28.3, -18.8] | -27.0 | -24.4 [-29.7, -19.8] |
| p=0.5: no screen | -6.8 [-23.5, +5.1] | -10.7 | -8.0 [-24.6, +3.4] |
| p=0.5: relative screen (central) | -7.3 [-23.6, +5.1] | -11.1 | -8.5 [-24.5, +3.4] |
| p=0.5: absolute screen | -16.0 [-43.0, +5.1] | -19.9 | -17.2 [-43.9, +3.4] |
| Titles I-II only (no Sec.2106, no Sec.2109) | +1.3 [+0.5, +2.2] | -2.5 | +0.7 [+0.0, +1.5] |
| p=0.5 without Sec.2109 | -9.9 [-25.9, +1.9] | -13.7 | -10.5 [-26.5, +1.2] |

## B. The current-law re-study round

Both current law and the bill change. With no re-study round under current law, Sec.2106's single decision point has nothing to remove.

| current-law re-study round or hazard (law and bill) | current law new GW | without Sec.2106 | single decision point only | every RTO, full Sec.2106 | p=0.5, full Sec.2106 |
|---|---|---|---|---|---|
| central (rho 0.1, SPP cost changes at scale 1, 17 months) | 909 | +3.8 | -22.4 | -21.1 | -7.3 |
| no request-level cost change (scale 0) | 826 | +3.7 | +8.1 | +9.4 | +6.3 |
| costs unchanged by re-study | 829 | +3.8 | +7.1 | +8.3 | +5.9 |
| months=8 (Order No. 2023 pro forma) | 909 | +3.8 | -24.0 | -22.5 | -8.0 |
| no re-study round | 828 | +3.8 | +3.8 | +5.4 | +4.6 |
| no background withdrawal during the round | 940 | +4.2 | -35.1 | -33.8 | -12.9 |
| MISO later hazard = PJM's | 921 | +4.0 | -23.6 | -22.8 | -8.1 |

## G. Readings of Sec.2106

Paired with the central current law. 'Only published locations skip the round' reads the single decision point as limited to requests at studied sites, where 'any limitations from contingencies' can be known in advance; 're-study cost change kept' keeps current law's cost changes but takes the decision at the first result; 'screen ranked by value' ranks requests for the entry screen by private value alone, not by the chance of completing. 'SPP-style' reads Sec.2106 on SPP's consolidated planning process (FERC ER26-414): every new request in an adopting RTO pays a fixed per-MW charge for network upgrades, known before it enters (the region's median network cost, which in SPP equals its preliminary GRID-C rate of $72/kW; or the mean allocated cost, a sensitivity), plus its own point-of-interconnection cost, known at the single decision; nothing is re-studied.

| reading of Sec.2106 (every RTO adopts unless p=0.5) | BAAJA minus current law, new GW | RTO regions, GW |
|---|---|---|
| + relative screen (central) | -21.1 [-25.7, -16.1] | -22.2 [-27.3, -17.0] |
| only published locations skip the round | +4.1 [+1.6, +6.7] | +3.0 [+0.4, +5.7] |
| re-study cost change kept | +9.5 [+6.5, +12.9] | +8.4 [+5.0, +11.8] |
| re-study cost known, sign at current-law date | +5.7 [+3.2, +9.0] | +4.6 [+1.9, +7.4] |
| SPP-style: fixed network charge for every request | -47.7 [-53.1, -41.7] | -48.9 [-54.7, -42.8] |
| SPP-style, charge at the mean allocated cost | -74.7 [-81.4, -67.8] | -75.8 [-82.8, -69.0] |
| SPP-style, no screen | -47.5 [-52.8, -41.5] | -48.7 [-54.3, -42.6] |
| screen ranked by value | -58.4 [-64.2, -53.2] | -34.5 [-39.5, -29.4] |
| p=0.5: relative screen (central) | -7.3 [-23.6, +5.1] | -8.5 [-24.5, +3.4] |
| p=0.5: only published locations skip the round | +3.9 [+1.7, +6.3] | +2.7 [+0.5, +4.9] |
| p=0.5: re-study cost change kept | +6.4 [+2.8, +11.7] | +5.2 [+1.8, +10.5] |
| p=0.5: re-study cost known, sign at current-law date | +4.6 [+2.6, +7.6] | +3.5 [+1.5, +6.5] |
| p=0.5: SPP-style: fixed network charge for every request | -19.8 [-51.6, +5.1] | -21.0 [-52.9, +3.4] |
| p=0.5: SPP-style, charge at the mean allocated cost | -35.5 [-78.5, -1.4] | -36.6 [-79.5, -2.9] |
| p=0.5: screen ranked by value | -46.4 [-62.5, -33.4] | -22.5 [-37.0, -11.0] |

## S. SPP's current law

Central: SPP's current law is its consolidated planning process from 1 Mar 2026, which FERC finds compliant (s.228(d)), so Sec.2106 changes SPP only through Secs. 2109-2110. Below, SPP keeps its pre-2026 re-study round under current law instead, as in the model before this change.

| reading (every RTO adopts) | SPP pre-2026 law: new GW | of which SPP | SPP CPP law (central): new GW | of which SPP |
|---|---|---|---|---|
| + relative screen (central) | -26.3 [-31.4, -21.0] | -5.0 | -21.1 | +0.2 |
| SPP-style: fixed network charge for every request | -59.7 [-66.4, -52.8] | -11.8 | -47.7 | +0.2 |
| only published locations skip the round | +2.2 [-0.4, +5.5] | -1.7 | +4.1 | +0.2 |
| re-study cost change kept | +12.0 [+8.6, +15.5] | +2.7 | +9.5 | +0.2 |

## By region: the entry screen

| region (every RTO adopts) | no screen | relative screen | screen effect | absolute screen | throughput / arrivals | zero-cost share | cost spread (sigma) |
|---|---|---|---|---|---|---|---|
| CAISO | -1.8 | -1.9 | -0.1 | -3.7 | 1.85 | 0.080 | 1.35 |
| ISO-NE | -2.2 | -2.3 | -0.1 | -3.4 | 0.68 | 0.011 | 1.39 |
| MISO | -8.7 | -8.0 | +0.7 | -9.3 | 0.59 | 0.025 | 1.21 |
| NYISO | -3.3 | -3.4 | -0.1 | -5.3 | 0.56 | 0.031 | 1.04 |
| PJM | -5.6 | -6.8 | -1.2 | -19.2 | 0.97 | 0.137 | 1.50 |
| SPP | +0.2 | +0.2 | +0.0 | +0.2 | 0.77 | 0.041 | 1.11 |

## C. PJM and MISO counterfactuals

| counterfactual (every RTO adopts) | PJM, full Sec.2106 | PJM, no screen | MISO, full Sec.2106 | MISO, no screen |
|---|---|---|---|---|
| as calibrated | -6.8 | -5.6 | -8.0 | -8.7 |
| PJM zero-cost share = MISO's | -7.6 | -7.2 | -8.0 | -8.7 |
| PJM cost spread = MISO's | -6.9 | -5.7 | -8.0 | -8.7 |
| MISO throughput = PJM's | -6.8 | -5.6 | -10.3 | -8.9 |

| post-rule requests that sign (every RTO adopts, mean per run) | with zero upgrade cost |
|---|---|
| PJM, Gas | 11 of 53 |
| MISO, Gas | 5 of 257 |
| PJM, Onshore wind | 3 of 6 |
| MISO, Onshore wind | 5 of 33 |
| PJM, Solar | 117 of 164 |
| MISO, Solar | 23 of 126 |
| PJM, Storage | 95 of 97 |
| MISO, Storage | 23 of 25 |

## E. More or sooner

Capacity from new requests in RTO regions. 'Ever complete' counts requests that reach operation after Nov 2041 too; the difference is capacity the bill brings forward rather than adds.

| case | new RTO requests online by Nov 2041, GW | that ever complete, GW | sooner, not more | requests made in the rule's first six years: online by Nov 2041 | that ever complete |
|---|---|---|---|---|---|
| without Sec.2106 | +2.3 | +4.0 | -1.7 | +1.6 | +1.6 |
| + published locations (no screen) | -21.8 | -39.1 | +17.3 | -21.1 | -21.9 |
| + relative screen (central) | -22.6 | -41.5 | +18.9 | -22.3 | -23.1 |
| p=0.5: relative screen (central) | -8.8 | -16.6 | +7.7 | -9.1 | -9.5 |

