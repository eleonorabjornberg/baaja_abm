# Joint uncertainty: all assumption ranges at once

400 Latin-hypercube samples per row, each paired current law vs BAAJA with its own seed and political path. Every [A] assumption (permitting, courts, halts, supply) is drawn from its range; values are drawn so the central value is the median. 'Grid dials' are the interconnection study-time cuts the bill does not size: Sec.2110 (0-5%) and Sec.2106 (0 to ERCOT's pace, RTO/ISO markets only). The grid-agents row replaces the dials with Phase 2's queue model and also draws its assumptions (entry, scarcity response, cost growth, re-study, transmission hosting; Sec.2106 adoption, published-location share, fee, Sec.2110 throughput, Sec.2109 hosting).

## Median [5th, 95th percentile] of BAAJA minus current law, by 2041 unless noted

New GW excludes relicensed hydro (existing plants kept in service).

| sample | new GW | renewable GW | gas GW | storage GW | suits 2026-41 | firm GW 2035 | shortfall GW 2035 | shortfall GW 2041 | current-law shortfall GW 2035 |
|---|---|---|---|---|---|---|---|---|---|
| grid dials at 0 (data-sized provisions) | +6.9 [+3.9, +10.8] | +2.6 [+1.0, +5.4] | +3.8 [+1.6, +6.7] | +0.3 [+0.0, +0.7] | -36.0 [-58.0, -18.0] | +2.6 [+1.3, +4.4] | -0.2 [-1.0, +0.0] | -0.3 [-1.4, -0.0] | 42 [7, 101] |
| grid dials across their ranges | +26.6 [+5.1, +78.1] | +10.9 [+1.7, +34.4] | +10.0 [+2.2, +24.7] | +5.1 [+0.1, +20.1] | -36.0 [-58.0, -17.0] | +6.0 [+1.8, +15.2] | -1.0 [-7.3, -0.0] | -2.7 [-15.8, -0.1] | 40 [8, 99] |
| grid agents (Phase 2), their assumptions drawn | +1.8 [-27.7, +26.2] | +0.6 [-16.7, +9.5] | +3.6 [-0.7, +16.2] | -1.1 [-14.3, +4.9] | -53.0 [-85.0, -25.0] | +1.5 [-0.3, +9.6] | -0.2 [-4.4, +0.6] | -0.0 [-5.4, +6.3] | 46 [8, 110] |

## What drives the result (grid dials at 0 (data-sized provisions))

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.65 | gas_404 20% [15, 26]; admin_1403 11% [7, 15]; ce_shift 7% [4, 11]; deadline_bind 7% [4, 10]; ix_law_level 7% [4, 10]; intake_oth 3% [1, 5]; admin_faa_delay 3% [1, 5]; intake_agency_share 1% [0, 3] |
| shortfall change GW 2035 | 0.38 | demand_growth_mult 17% [12, 24]; intake_oth 3% [1, 6]; halt_mult_1401 3% [1, 6]; elcc_decline 2% [1, 5]; halt_mult_1401_build 2% [0, 4]; nepa_suit_mult 2% [0, 4]; nonnepa_hydro_baaja 1% [0, 3]; comply_2213 1% [0, 3] |

## What drives the result (grid dials across their ranges)

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.92 | ix_2106 50% [45, 55]; ix_2110 36% [31, 42]; ix_law_level 2% [1, 3]; gas_404 1% [0, 2]; ce_shift 0% [0, 1]; ix_rule_month 0% [0, 1]; intake_oth 0% [0, 1]; intake_pub_eis 0% [0, 1] |
| shortfall change GW 2035 | 0.79 | ix_2106 47% [41, 53]; ix_2110 12% [9, 16]; demand_growth_mult 10% [7, 13]; elcc_decline 1% [0, 2]; intake_oth 1% [0, 2]; ix_rule_month 1% [0, 2]; ret_hazard_old 1% [0, 2]; p_kill_build 1% [0, 1] |

## What drives the result (grid agents (Phase 2), their assumptions drawn)

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.79 (without realised adoption 0.61; realised adoption alone 0.41) | adoption realised (share of RTO capacity) 37% [27, 44]; g_2110 16% [12, 22]; restudy_scale 5% [3, 8]; entry_wait_elast 4% [2, 7]; hosting_2109 4% [2, 5]; kappa 2% [1, 3]; tx_hosting_gw 1% [1, 3]; screen_2106 1% [0, 2] |
| shortfall change GW 2035 | 0.49 (without realised adoption 0.48; realised adoption alone 0.02) | demand_growth_mult 20% [14, 28]; g_2110 11% [6, 17]; adoption realised (share of RTO capacity) 2% [0, 6]; halt_mult_other 2% [0, 4]; admin_1403 1% [0, 3]; restudy_scale 1% [0, 3]; miso_tail_growth 1% [0, 3]; admin_faa_delay 1% [0, 3] |

| realised Sec.2106 adoption | new GW, BAAJA minus current law: median [5th, 95th] |
|---|---|
| no RTO adopts | +6.2 [+1.0, +28.4] |
| some adopt | -0.1 [-26.7, +29.9] |
| every RTO adopts | -13.1 [-33.5, +12.2] |
