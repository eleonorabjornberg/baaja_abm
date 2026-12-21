# Joint uncertainty: all assumption ranges at once

400 Latin-hypercube samples per row, each paired current law vs BAAJA with its own seed and political path. Every [A] assumption (permitting, courts, halts, supply) is drawn from its range; values are drawn so the central value is the median. 'Grid dials' are the interconnection study-time cuts the bill does not size: Sec.2110 (0-5%) and Sec.2106 (0 to ERCOT's pace, RTO/ISO markets only). The grid-agents row replaces the dials with Phase 2's queue model and also draws its assumptions (entry, scarcity response, cost growth, re-study, transmission hosting; Sec.2106 adoption, published-location share, fee, Sec.2110 throughput, Sec.2109 hosting).

## Median [5th, 95th percentile] of BAAJA minus current law, by 2041 unless noted

New GW excludes relicensed hydro (existing plants kept in service).

| sample | new GW | renewable GW | gas GW | storage GW | suits 2026-41 | firm GW 2035 | shortfall GW 2035 | shortfall GW 2041 | current-law shortfall GW 2035 |
|---|---|---|---|---|---|---|---|---|---|
| grid dials at 0 (data-sized provisions) | +5.8 [+1.7, +10.4] | +2.6 [+1.0, +5.4] | +2.9 [+0.0, +6.4] | +0.3 [+0.0, +0.8] | -36.0 [-57.0, -17.0] | +2.0 [+0.4, +4.2] | -0.2 [-0.9, +0.2] | -0.3 [-1.2, +0.2] | 42 [8, 105] |
| grid dials across their ranges | +20.0 [+3.9, +66.7] | +9.8 [+1.7, +31.8] | +5.6 [+0.0, +20.9] | +4.5 [+0.2, +20.1] | -36.0 [-57.0, -17.0] | +3.7 [+0.8, +14.0] | -0.9 [-6.1, -0.0] | -2.5 [-16.3, -0.1] | 40 [7, 104] |
| grid agents (Phase 2), their assumptions drawn | +1.2 [-28.5, +19.3] | -0.2 [-16.5, +8.1] | +2.2 [+0.0, +14.7] | -1.8 [-14.1, +3.3] | -54.0 [-86.0, -25.0] | +1.0 [-0.2, +7.4] | -0.2 [-4.0, +0.5] | +0.0 [-4.7, +6.2] | 47 [8, 114] |

## What drives the result (grid dials at 0 (data-sized provisions))

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.67 | gas_cap 28% [21, 34]; admin_1403 12% [8, 16]; gas_404 8% [5, 12]; deadline_bind 4% [2, 5]; intake_oth 2% [1, 4]; halt_mult_1401 2% [1, 4]; ce_shift 2% [1, 4]; admin_faa_delay 2% [1, 4] |
| shortfall change GW 2035 | 0.29 | gas_cap 9% [5, 14]; demand_growth_mult 3% [1, 7]; intake_oth 2% [1, 6]; admin_1403 2% [0, 4]; comply_2213 1% [0, 4]; miso_tail_growth 1% [0, 4]; halt_mult_1401 1% [0, 4]; deadline_bind 1% [0, 3] |

## What drives the result (grid dials across their ranges)

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.89 | ix_2106 60% [54, 66]; ix_2110 28% [24, 33]; gas_cap 3% [2, 5]; admin_1403 1% [0, 1]; ix_law_level 0% [0, 1]; ce_shift 0% [0, 1]; gas_404 0% [0, 1]; admin_delay 0% [0, 1] |
| shortfall change GW 2035 | 0.74 | ix_2106 49% [43, 56]; ix_2110 11% [8, 16]; demand_growth_mult 7% [5, 10]; gas_cap 2% [1, 3]; elcc_decline 1% [0, 2]; ix_law_level 1% [0, 2]; p_kill_build 1% [0, 2]; claim_nonNEPA 0% [0, 1] |

## What drives the result (grid agents (Phase 2), their assumptions drawn)

| result | R^2 (rank regression) | largest shares of variance [bootstrap 90%] |
|---|---|---|
| GW new | 0.79 (without realised adoption 0.53; realised adoption alone 0.47) | adoption realised (share of RTO capacity) 52% [42, 62]; g_2110 10% [7, 14]; restudy_scale 7% [4, 10]; hosting_2109 2% [1, 4]; entry_wait_elast 2% [1, 4]; tx_hosting_gw 2% [1, 4]; kappa 1% [0, 3]; nepa_win_mult 1% [0, 3] |
| shortfall change GW 2035 | 0.53 (without realised adoption 0.52; realised adoption alone 0.00) | demand_growth_mult 23% [16, 33]; g_2110 14% [9, 20]; lit_1402 2% [0, 4]; p_kill_build 2% [0, 4]; claim_nonNEPA 1% [0, 3]; deadline_slack 1% [0, 3]; adoption realised (share of RTO capacity) 1% [0, 5]; pjm_fpr 1% [0, 4] |

| realised Sec.2106 adoption | new GW, BAAJA minus current law: median [5th, 95th] |
|---|---|
| no RTO adopts | +5.1 [+1.2, +27.4] |
| some adopt | -4.8 [-22.2, +19.1] |
| every RTO adopts | -14.6 [-34.7, +10.0] |
