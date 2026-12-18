# Joint uncertainty: all assumption ranges at once

400 Latin-hypercube samples per row, each paired current law vs BAAJA with its own seed and political path. Every [A] assumption (permitting, courts, halts, supply) is drawn from its range; values are drawn so the central value is the median. 'Grid dials' are the interconnection study-time cuts the bill does not size: Sec.2110 (0-5%) and Sec.2106 (0 to ERCOT's pace, RTO/ISO markets only). The grid-agents row replaces the dials with Phase 2's queue model and also draws its assumptions (entry, scarcity response, cost growth, re-study, transmission hosting; Sec.2106 adoption, published-location share, fee, Sec.2110 throughput, Sec.2109 hosting).

## Median [5th, 95th percentile] of BAAJA minus current law, by 2041 unless noted

New GW excludes relicensed hydro (existing plants kept in service).

| sample | new GW | renewable GW | gas GW | storage GW | suits 2026-41 | firm GW 2035 | shortfall GW 2035 | shortfall GW 2041 | current-law shortfall GW 2035 |
|---|---|---|---|---|---|---|---|---|---|
| grid dials at 0 (data-sized provisions) | +11.4 [+6.9, +19.6] | +5.2 [+2.8, +9.1] | +1.1 [+0.4, +2.0] | +5.3 [+2.5, +10.2] | -55.5 [-88.0, -24.0] | +2.5 [+1.3, +4.2] | -0.6 [-1.4, -0.1] | -1.4 [-3.3, -0.5] | 60 [21, 116] |
| grid dials across their ranges | +36.6 [+9.0, +193.2] | +19.7 [+3.9, +123.0] | +4.0 [+0.7, +16.9] | +12.5 [+3.6, +54.4] | -55.5 [-88.0, -24.0] | +6.1 [+1.7, +30.6] | -1.7 [-13.7, -0.2] | -5.2 [-40.7, -0.7] | 59 [21, 119] |
| grid agents (Phase 2), their assumptions drawn | +4.2 [-31.0, +32.5] | +1.1 [-23.9, +18.9] | +4.2 [-0.7, +12.7] | -0.2 [-13.3, +6.4] | -98.0 [-146.0, -52.0] | +3.7 [+0.4, +8.9] | -1.2 [-5.4, +0.1] | +0.4 [-6.6, +11.7] | 69 [26, 133] |

## What drives the result (grid dials at 0 (data-sized provisions))

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.83 | comply_2213 72% [66, 78]; intake_pub 8% [6, 9]; deadline_bind 2% [1, 3]; intake_pub_baaja 1% [0, 2]; nepa_win_mult 1% [0, 2]; ce_shift 1% [0, 2]; lit_ce 0% [0, 1]; halt_mult_1401 0% [0, 1] |
| shortfall change GW 2035 | 0.48 | demand_growth_mult 14% [10, 19]; comply_2213 14% [9, 19]; elcc_decline 7% [4, 10]; intake_pub 3% [1, 6]; deadline_bind 1% [0, 3]; ret_hazard_old 1% [0, 3]; exhaust_injury 1% [0, 2]; p_kill_vac 1% [0, 2] |

## What drives the result (grid dials across their ranges)

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.92 | ix_2106 77% [70, 83]; ix_2110 11% [9, 14]; comply_2213 1% [1, 2]; intake_oth 0% [0, 0]; deadline_bind 0% [0, 0]; intake_pub 0% [0, 0]; exhaust_injury 0% [0, 0]; ix_rule_month 0% [0, 0] |
| shortfall change GW 2035 | 0.89 | ix_2106 74% [67, 81]; ix_2110 5% [3, 6]; demand_growth_mult 4% [3, 5]; elcc_decline 2% [1, 3]; comply_2213 1% [0, 2]; ix_rule_month 0% [0, 1]; ret_hazard_old 0% [0, 1]; deadline_bind 0% [0, 1] |

## What drives the result (grid agents (Phase 2), their assumptions drawn)

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.71 (without realised adoption 0.65; realised adoption alone 0.21) | g_2110 23% [18, 29]; adoption realised (share of RTO capacity) 22% [14, 31]; restudy_scale 12% [9, 17]; tx_hosting_gw 4% [2, 6]; hosting_2109 3% [1, 5]; screen_2106 2% [1, 4]; entry_wait_elast 2% [1, 4]; kappa 1% [0, 3] |
| shortfall change GW 2035 | 0.60 (without realised adoption 0.54; realised adoption alone 0.16) | adoption realised (share of RTO capacity) 19% [10, 30]; demand_growth_mult 15% [10, 20]; g_2110 7% [5, 11]; elcc_decline 5% [3, 8]; screen_2106 5% [3, 8]; restudy_scale 4% [1, 6]; ret_announced 1% [0, 3]; restudy_months 1% [0, 3] |

| realised Sec.2106 adoption | new GW, BAAJA minus current law: median [5th, 95th] |
|---|---|
| no RTO adopts | +13.7 [+3.1, +35.0] |
| some adopt | +3.4 [-26.7, +31.6] |
| every RTO adopts | -5.5 [-51.4, +25.0] |
