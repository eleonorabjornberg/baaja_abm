# Simulation 3: grid access

All data-based BAAJA provisions are on in every row; only the Sec.2106 study-time cut varies. Sec.2106 (FPA s.228) applies to Transmission Organizations (RTO/ISO markets) only. SPP is excluded: its Consolidated Planning Process (FERC ER26-414, approved 13 Mar 2026) already has the single decision point, fixed subregional per-MW fees, non-refundable security and withdrawal penalties s.228 describes, and s.228(d) lets FERC find an existing process compliant. The cut therefore applies to projects in CAISO, ISO-NE, MISO, NYISO and PJM; ERCOT (outside FERC's jurisdiction for these rules), SPP, the Southeast and the non-ISO West are unaffected. Sec.2110 applies to all public-utility transmission providers and sets no target (central 0%, range 0-10%). The cut is measured against current law, which already includes Order No. 2023 compliance (PJM's cycle process, MISO's one-restudy rule ER26-3813, CAISO's zonal intake): central request-to-agreement times of about 28 months for requests from 2027, against 23 in ERCOT. For Sec.2106 the evidence gives a bracket, not a point: no measured shortening from past queue reforms (floor 0%), and ERCOT's pace as a ceiling, a 18% cut at central current-law times (0% to 42% across the current-law range). The previous version of this model used 42%, which compared ERCOT with 2015-19 CAISO/MISO requests rather than with current law. Reaching ERCOT's pace fully would also need energy-only interconnection, which the bill does not mandate. The last row (45%) is full adoption of SPP's CPP design (about 14 months on paper); no CPP agreement has yet been signed, so it is a sensitivity, not a ceiling. The cut applies to study months after the rules take effect (central month 40, early 2030).

## GW gained vs current law by interconnection cut

| study-time cut | total GW | renewable GW | gas GW | storage GW | renewable share pts |
|---|---|---|---|---|---|
| 0% | +7.0 [+5.2, +8.8] | +2.5 [+1.4, +3.8] | +3.5 [+2.2, +5.1] | +0.3 [+0.1, +0.6] | -0.05 |
| 5% | +16.8 [+14.0, +19.5] | +6.7 [+5.1, +8.8] | +6.4 [+4.7, +8.7] | +3.0 [+2.1, +4.0] | -0.05 |
| 10% | +27.4 [+24.0, +31.0] | +11.3 [+9.4, +13.3] | +9.4 [+6.9, +12.2] | +5.9 [+4.7, +7.3] | -0.02 |
| 18% (ERCOT pace) | +46.7 [+42.4, +51.8] | +19.8 [+17.0, +22.7] | +14.8 [+11.5, +18.4] | +11.4 [+9.8, +13.5] | +0.03 |
| 25% | +66.7 [+62.0, +72.1] | +28.7 [+25.8, +31.8] | +19.7 [+16.4, +23.3] | +17.6 [+15.2, +20.0] | +0.13 |
| 45% (CPP template) | +144.1 [+139.3, +151.0] | +63.2 [+59.5, +67.9] | +35.4 [+31.1, +40.6] | +44.7 [+41.7, +48.3] | +0.66 |

## Same comparison if the 2021-25 request mix and tax credits had continued (regime "2021-25")

| scenario | renewable GW | gas GW | storage GW | renewable share of new TWh |
|---|---|---|---|---|
| Current law | 744 [730, 762] | 208 [196, 219] | 278 [268, 286] | 63.6% |
| BAAJA, 0% cut | +4.8 [+2.7, +7.4] | +1.7 [+0.9, +2.9] | +0.4 [+0.1, +0.8] | +0.00 pts |
| BAAJA, 10% cut | +24.9 [+21.5, +28.4] | +4.6 [+3.1, +6.2] | +7.9 [+6.2, +9.8] | +0.30 pts |

## Same comparison if wind and solar credits were restored for requests from Feb 2029 (regime "post-OBBBA, restored 2029"; no such bill has passed)

| scenario | renewable GW | gas GW | storage GW | renewable share of new TWh |
|---|---|---|---|---|
| Current law | 661 [643, 678] | 365 [351, 377] | 227 [219, 235] | 46.7% |
| BAAJA, 0% cut | +3.8 [+2.2, +5.5] | +3.5 [+2.2, +5.1] | +0.3 [+0.0, +0.7] | -0.04 pts |

## Timing of the rules (10% cut)

| rules affect studies from | renewable GW | gas GW |
|---|---|---|
| month 30 | +12.3 [+10.0, +14.6] | +9.9 [+7.8, +13.1] |
| month 54 | +10.1 [+8.1, +12.0] | +8.7 [+6.7, +11.6] |

## Median months from request to signed agreement by request year (regions with reliable agreement dates)

| region | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
|---|---|---|---|---|---|---|---|---|---|---|
| CAISO | 37 | 51 | 42 | 65 | 63 | 44 | 43 | 35 | 44 | 50 |
| ERCOT | 55 | 54 | 31 | 29 | 25 | 20 | 23 | 20 | 21 | 24 |
| MISO | 19 | 22 | 20 | 37 | 28 | 33 | 43 | 45 | 51 | 48 |

## Why grid access dominates: current-law median months from request to operation (LBNL-calibrated)

| technology | months |
|---|---|
| Solar | 61 |
| Onshore wind | 50 |
| Offshore wind | 52 |
| Gas | 38 |
| Storage | 41 |
| Geothermal | 55 |
