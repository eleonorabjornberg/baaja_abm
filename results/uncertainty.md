# Joint uncertainty: all assumption ranges at once

400 Latin-hypercube samples per row, each paired current law vs BAAJA with its own seed and political path. Every [A] assumption (permitting, courts, halts, supply) is drawn from its range; values are drawn so the central value is the median. 'Grid dials' are the interconnection study-time cuts the bill does not size: Sec.2110 (0-5%) and Sec.2106 (0 to ERCOT's pace, RTO/ISO markets only). The grid-agents row replaces the dials with Phase 2's queue model and also draws its assumptions (entry, scarcity response, cost growth, re-study, transmission hosting; Sec.2106 adoption, published-location share, fee, Sec.2110 throughput, Sec.2109 hosting).

## Median [5th, 95th percentile] of BAAJA minus current law, by 2041 unless noted

New GW excludes relicensed hydro (existing plants kept in service).

| sample | new GW | renewable GW | gas GW | storage GW | suits 2026-41 | firm GW 2035 | shortfall GW 2035 | shortfall GW 2041 | current-law shortfall GW 2035 |
|---|---|---|---|---|---|---|---|---|---|
| grid dials at 0 (data-sized provisions) | +8.1 [+4.7, +12.7] | +3.4 [+1.3, +7.3] | +4.0 [+1.8, +6.9] | +0.3 [+0.0, +0.8] | -38.0 [-60.0, -17.9] | +2.9 [+1.5, +4.8] | -0.3 [-1.0, +0.0] | -0.4 [-1.6, -0.0] | 41 [6, 99] |
| grid dials across their ranges | +28.0 [+6.2, +83.3] | +11.5 [+1.8, +36.7] | +10.9 [+2.9, +26.0] | +5.1 [+0.2, +21.7] | -38.0 [-60.0, -17.0] | +6.5 [+2.1, +16.4] | -1.1 [-7.4, -0.0] | -2.6 [-16.5, -0.1] | 41 [7, 101] |
| grid agents (Phase 2), their assumptions drawn | +1.5 [-26.6, +26.1] | +0.1 [-16.7, +10.5] | +3.3 [-1.1, +17.5] | -1.6 [-13.1, +4.5] | -53.0 [-89.0, -29.0] | +1.7 [-0.3, +8.7] | -0.2 [-4.5, +0.8] | +0.1 [-6.5, +5.8] | 46 [7, 106] |

## What drives the result (grid dials at 0 (data-sized provisions))

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.68 | admin_1403 28% [22, 35]; gas_404 14% [11, 19]; deadline_bind 9% [6, 13]; ce_shift 5% [3, 9]; admin_faa_delay 5% [3, 8]; ix_law_level 4% [2, 7]; intake_oth 3% [1, 6]; deadline_slack 1% [0, 2] |
| shortfall change GW 2035 | 0.35 | demand_growth_mult 12% [6, 18]; admin_1403 4% [1, 7]; intake_oth 3% [1, 6]; ce_shift 2% [0, 4]; halt_mult_1401 2% [0, 4]; deadline_bind 2% [0, 5]; ret_hazard_old 1% [0, 4]; intake_pub_eis 1% [0, 3] |

## What drives the result (grid dials across their ranges)

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.91 | ix_2106 50% [44, 58]; ix_2110 36% [31, 41]; admin_1403 1% [1, 2]; ix_law_level 1% [0, 2]; deadline_bind 0% [0, 1]; gas_404 0% [0, 1]; ce_shift 0% [0, 1]; nonnepa_hydro 0% [0, 1] |
| shortfall change GW 2035 | 0.80 | ix_2106 47% [41, 54]; demand_growth_mult 16% [12, 20]; ix_2110 12% [9, 16]; ret_hazard_old 2% [1, 3]; elcc_decline 1% [0, 2]; admin_1403 1% [0, 1]; pjm_scale 0% [0, 1]; gas_404 0% [0, 1] |

## What drives the result (grid agents (Phase 2), their assumptions drawn)

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.78 (without realised adoption 0.60; realised adoption alone 0.41) | adoption realised (share of RTO capacity) 40% [30, 49]; g_2110 18% [14, 23]; entry_wait_elast 5% [3, 7]; restudy_scale 4% [2, 6]; hosting_2109 2% [1, 4]; tx_hosting_gw 1% [0, 3]; scarcity_beta 1% [0, 3]; kappa 1% [0, 2] |
| shortfall change GW 2035 | 0.56 (without realised adoption 0.55; realised adoption alone 0.02) | demand_growth_mult 24% [19, 32]; g_2110 12% [8, 18]; ix_rule_month 2% [0, 4]; halt_len_build 1% [0, 3]; adoption realised (share of RTO capacity) 1% [0, 4]; p_kill_build 1% [0, 3]; suit_payoff 1% [0, 3]; deadline_bind_law 1% [0, 3] |

| realised Sec.2106 adoption | new GW, BAAJA minus current law: median [5th, 95th] |
|---|---|
| no RTO adopts | +7.2 [+1.2, +34.5] |
| some adopt | -2.2 [-19.5, +19.5] |
| every RTO adopts | -12.3 [-33.6, +16.7] |
