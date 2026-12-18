# Where the Sec.2106 gain comes from (grid agents)

Mean [5th, 95th percentile] across 100 paired runs; every case is paired with current law under the same seeds, political draws and assumption changes. New capacity excludes relicensed hydro. GW online by Nov 2041.

## A. Sec.2106 by component

The single decision point removes the current-law re-study round (the cost of those who stay moves with the withdrawn share above SPP's, restudy_rho, and by a request-level change drawn from SPP's, scaled by restudy_scale, and the agreement comes restudy_months later). Published locations add a share of requests at sites the provider has studied, at a fixed fee. The entry screen keeps out the requests least likely to complete.

| case (every RTO adopts unless p=0.5) | BAAJA minus current law, new GW | of which Sec.2106 | RTO regions, GW |
|---|---|---|---|
| without Sec.2106 | +6.9 [+5.0, +9.1] |  | +4.4 [+2.7, +6.6] |
| single decision point only | -21.4 [-27.6, -14.8] | -28.3 | -24.0 [-29.8, -17.1] |
| + published locations (no screen) | -19.6 [-25.7, -12.8] | -26.5 | -22.1 [-28.1, -15.7] |
| + relative screen (central) | -17.9 [-24.2, -10.4] | -24.8 | -20.5 [-26.3, -13.2] |
| + absolute screen instead | -66.8 [-74.0, -57.7] | -73.7 | -69.4 [-76.8, -60.6] |
| relative screen, no published locations | -19.9 [-26.2, -12.5] | -26.8 | -22.5 [-28.6, -15.0] |
| p=0.5: no screen | -7.4 [-17.6, +3.3] | -14.3 | -10.0 [-20.7, +0.4] |
| p=0.5: relative screen (central) | -7.0 [-18.6, +4.2] | -13.9 | -9.6 [-20.9, +2.2] |
| p=0.5: absolute screen | -33.5 [-62.7, -1.1] | -40.5 | -36.1 [-65.0, -4.7] |
| Titles I-II only (no Sec.2106, no Sec.2109) | +4.0 [+2.3, +5.9] | -2.9 | +2.0 [+0.7, +3.8] |
| p=0.5 without Sec.2109 | -10.2 [-21.3, +1.2] | -17.1 | -12.2 [-23.5, -0.7] |

## B. The current-law re-study round

Both current law and the bill change. With no re-study round under current law, Sec.2106's single decision point has nothing to remove.

| current-law re-study round or hazard (law and bill) | current law new GW | without Sec.2106 | single decision point only | every RTO, full Sec.2106 | p=0.5, full Sec.2106 |
|---|---|---|---|---|---|
| central (rho 0.1, SPP cost changes at scale 1, 17 months) | 983 | +6.9 | -21.4 | -17.9 | -7.0 |
| no request-level cost change (scale 0) | 871 | +6.1 | +29.5 | +33.8 | +20.1 |
| costs unchanged by re-study | 876 | +6.3 | +27.7 | +31.9 | +19.1 |
| months=8 (Order No. 2023 pro forma) | 985 | +7.0 | -25.2 | -20.9 | -8.6 |
| no re-study round | 876 | +6.3 | +6.3 | +13.8 | +9.7 |
| no background withdrawal during the round | 1019 | +7.4 | -36.4 | -33.0 | -14.6 |
| MISO later hazard = PJM's | 998 | +7.1 | -31.4 | -23.8 | -9.8 |

## G. Readings of Sec.2106

Paired with the central current law. 'Only published locations skip the round' reads the single decision point as limited to requests at studied sites, where 'any limitations from contingencies' can be known in advance; 're-study cost change kept' keeps current law's cost changes but takes the decision at the first result; 'screen ranked by value' ranks requests for the entry screen by private value alone, not by the chance of completing.

| reading of Sec.2106 (every RTO adopts unless p=0.5) | BAAJA minus current law, new GW | RTO regions, GW |
|---|---|---|
| + relative screen (central) | -17.9 [-24.2, -10.4] | -20.5 [-26.3, -13.2] |
| only published locations skip the round | +13.3 [+9.6, +18.3] | +10.7 [+7.0, +15.5] |
| re-study cost change kept | +44.0 [+38.4, +50.9] | +41.4 [+36.5, +47.7] |
| re-study cost known, sign at current-law date | +19.9 [+15.8, +24.1] | +17.4 [+13.6, +21.3] |
| screen ranked by value | -28.0 [-34.5, -20.3] | -30.5 [-37.2, -23.3] |
| p=0.5: relative screen (central) | -7.0 [-18.6, +4.2] | -9.6 [-20.9, +2.2] |
| p=0.5: only published locations skip the round | +9.6 [-1.0, +21.0] | +7.0 [-3.2, +18.1] |
| p=0.5: re-study cost change kept | +25.8 [+8.5, +43.8] | +23.2 [+6.4, +41.0] |
| p=0.5: re-study cost known, sign at current-law date | +13.2 [+4.2, +22.7] | +10.6 [+1.8, +20.2] |
| p=0.5: screen ranked by value | -12.5 [-26.1, +3.2] | -15.1 [-28.8, +0.8] |

## By region: the entry screen

| region (every RTO adopts) | no screen | relative screen | screen effect | absolute screen | throughput / arrivals | zero-cost share | cost spread (sigma) |
|---|---|---|---|---|---|---|---|
| CAISO | -1.9 | -2.2 | -0.3 | -4.9 | 1.85 | 0.080 | 1.35 |
| ISO-NE | -2.4 | -2.5 | -0.1 | -4.5 | 0.68 | 0.011 | 1.39 |
| MISO | -3.4 | +2.1 | +5.5 | -8.4 | 0.59 | 0.025 | 1.21 |
| NYISO | -3.8 | -4.1 | -0.3 | -7.5 | 0.56 | 0.031 | 1.04 |
| PJM | -6.1 | -8.9 | -2.8 | -32.4 | 0.97 | 0.137 | 1.50 |
| SPP | -4.6 | -4.9 | -0.3 | -11.7 | 0.77 | 0.041 | 1.11 |

## C. PJM and MISO counterfactuals

| counterfactual (every RTO adopts) | PJM, full Sec.2106 | PJM, no screen | MISO, full Sec.2106 | MISO, no screen |
|---|---|---|---|---|
| as calibrated | -8.9 | -6.1 | +2.1 | -3.4 |
| PJM zero-cost share = MISO's | -11.4 | -10.7 | +2.1 | -3.4 |
| PJM cost spread = MISO's | -9.2 | -6.4 | +2.1 | -3.4 |
| MISO throughput = PJM's | -8.9 | -6.1 | -10.6 | -9.4 |

| post-rule requests that sign (every RTO adopts, mean per run) | with zero upgrade cost |
|---|---|
| PJM, Gas | 5 of 26 |
| MISO, Gas | 3 of 146 |
| PJM, Offshore wind | 3 of 3 |
| PJM, Onshore wind | 5 of 17 |
| MISO, Onshore wind | 10 of 130 |
| PJM, Solar | 227 of 322 |
| MISO, Solar | 50 of 247 |
| PJM, Storage | 140 of 143 |
| MISO, Storage | 36 of 40 |

## E. More or sooner

Capacity from new requests in RTO regions. 'Ever complete' counts requests that reach operation after Nov 2041 too; the difference is capacity the bill brings forward rather than adds.

| case | new RTO requests online by Nov 2041, GW | that ever complete, GW | sooner, not more | requests made in the rule's first six years: online by Nov 2041 | that ever complete |
|---|---|---|---|---|---|
| without Sec.2106 | +4.3 | +7.2 | -2.9 | +2.9 | +2.8 |
| + published locations (no screen) | -22.2 | -54.2 | +32.0 | -29.8 | -30.7 |
| + relative screen (central) | -20.5 | -53.7 | +33.2 | -29.5 | -30.4 |
| p=0.5: relative screen (central) | -9.7 | -26.3 | +16.7 | -14.7 | -15.3 |

