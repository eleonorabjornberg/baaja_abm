# Simulation 3: grid access

All data-based BAAJA provisions are on in every row; only the Sec.2106 study-time cut varies. Sec.2106 (FPA s.228) applies to Transmission Organizations (RTO/ISO markets) only. SPP is excluded: its Consolidated Planning Process (FERC ER26-414, approved 13 Mar 2026) already has the single decision point, fixed subregional per-MW fees, non-refundable security and withdrawal penalties s.228 describes, and s.228(d) lets FERC find an existing process compliant. The cut therefore applies to projects in CAISO, ISO-NE, MISO, NYISO and PJM; ERCOT (outside FERC's jurisdiction for these rules), SPP, the Southeast and the non-ISO West are unaffected. Sec.2110 applies to all public-utility transmission providers and sets no target (central 0%, range 0-10%). The cut is measured against current law, which already includes Order No. 2023 compliance (PJM's cycle process, MISO's one-restudy rule ER26-3813, CAISO's zonal intake): central request-to-agreement times of about 28 months for requests from 2027, against 23 in ERCOT. For Sec.2106 the evidence gives a bracket, not a point: no measured shortening from past queue reforms (floor 0%), and ERCOT's pace as a ceiling, a 18% cut at central current-law times (0% to 42% across the current-law range). The previous version of this model used 42%, which compared ERCOT with 2015-19 CAISO/MISO requests rather than with current law. Reaching ERCOT's pace fully would also need energy-only interconnection, which the bill does not mandate. The last row (45%) is full adoption of SPP's CPP design (about 14 months on paper); no CPP agreement has yet been signed, so it is a sensitivity, not a ceiling. The cut applies to study months after the rules take effect (central month 40, early 2030).

## GW gained vs current law by interconnection cut

| study-time cut | total GW | renewable GW | gas GW | storage GW | renewable share pts |
|---|---|---|---|---|---|
| 0% | +8.0 [+6.1, +9.8] | +3.2 [+2.0, +4.8] | +3.8 [+2.4, +5.6] | +0.3 [+0.0, +0.6] | -0.03 |
| 5% | +17.9 [+14.8, +20.5] | +7.7 [+5.9, +9.2] | +6.7 [+5.1, +9.1] | +2.8 [+1.9, +4.0] | -0.01 |
| 10% | +28.8 [+25.6, +32.6] | +12.7 [+10.5, +15.0] | +9.7 [+7.3, +12.9] | +5.7 [+4.5, +7.1] | +0.02 |
| 18% (ERCOT pace) | +48.8 [+44.2, +53.2] | +21.8 [+19.0, +24.6] | +15.1 [+12.0, +18.9] | +11.3 [+9.5, +13.0] | +0.09 |
| 25% | +69.5 [+64.6, +74.3] | +31.3 [+28.4, +34.8] | +20.0 [+17.1, +23.5] | +17.4 [+15.3, +19.6] | +0.20 |
| 45% (CPP template) | +149.7 [+142.1, +156.6] | +68.4 [+63.3, +73.2] | +35.8 [+31.7, +41.1] | +44.9 [+41.9, +48.5] | +0.81 |

## Same comparison if the 2021-25 request mix and tax credits had continued (regime "2021-25")

| scenario | renewable GW | gas GW | storage GW | renewable share of new TWh |
|---|---|---|---|---|
| Current law | 738 [723, 754] | 208 [196, 219] | 278 [268, 286] | 63.4% |
| BAAJA, 0% cut | +6.0 [+4.0, +8.5] | +1.9 [+0.9, +2.9] | +0.4 [+0.1, +0.8] | +0.04 pts |
| BAAJA, 10% cut | +26.2 [+22.6, +30.4] | +4.8 [+3.1, +6.2] | +7.9 [+6.3, +9.7] | +0.35 pts |

## Timing of the rules (10% cut)

| rules affect studies from | renewable GW | gas GW |
|---|---|---|
| month 30 | +13.7 [+11.4, +16.3] | +10.2 [+8.2, +13.3] |
| month 54 | +11.4 [+9.4, +13.9] | +9.0 [+6.9, +11.6] |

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
| Onshore wind | 51 |
| Offshore wind | 48 |
| Gas | 38 |
| Storage | 41 |
| Geothermal | 55 |
