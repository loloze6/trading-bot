# Daily strategies held from 2022: days closing at midnight or at noon (`noon_lines.py`)

Count: {"LEANS ON MIDNIGHT": 4, "LEANS ON NOON": 1, "too short": 16, "lines counted": 44, "by luck, each side": 2.2, "chance of as many on midnight, by luck": 0.177, "on noon": 0.895, "midnight better, of the lines counted": 20}

| Kind | Strategies | Weight, % | Lean on midnight | Weeks | Midnight | Noon | Difference | Error | 5 to 95 of 100 | Correlation |
|---|---|---|---|---|---|---|---|---|---|---|
| sells short | 5 | 14.0 | 0 | 244 | 0.1 | 0.21 | -0.11 | 0.38 | [-0.79, 0.45] | 0.67 |
| reads the weekday | 15 | 18.5 | 1 | 244 | 1.39 | 0.99 | 0.41 | 0.39 | [-0.3, 1.0] | 0.43 |
| buys after a fall | 11 | 17.3 | 1 | 244 | 0.95 | 0.63 | 0.32 | 0.56 | [-0.62, 1.21] | 0.17 |
| buys after a rise | 29 | 22.6 | 2 | 244 | 1.14 | 0.98 | 0.17 | 0.15 | [-0.07, 0.43] | 0.91 |
| all | 60 | 72.4 | 4 | 244 | 1.67 | 1.31 | 0.36 | 0.37 | [-0.29, 0.93] | 0.58 |

| Strategy | Kind | Weight, % | Weeks | Midnight | Noon | Difference | Error | 5 to 95 of 100 | Correlation | Reading |
|---|---|---|---|---|---|---|---|---|---|---|
| 034-01.d1_wide-range-low-close-rebound_1d | buys after a fall | 0.1 | 19 | 2.28 | -0.13 | 2.41 | 2.48 | [-3.56, 5.08] | -0.75 | too short |
| 134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues_1d | sells short | 0.6 | 18 | -1.19 | -3.12 | 1.93 | 1.94 | [0.0, 6.07] | 0.01 | too short |
| 031-01.g1.g1.d2_midweek-fall-near-yearly-low_1d | reads the weekday | 0.6 | 53 | 0.44 | -1.3 | 1.74 | 1.14 | [-0.11, 3.57] | 0.36 |  |
| 022-01_learned-combined-signal-score.b1_rebound-after-large-daily-falls_1d | buys after a fall | 0.2 | 53 | 1.13 | -0.45 | 1.58 | 0.94 | [0.23, 3.29] | 0.56 | LEANS ON MIDNIGHT |
| 031-03.g1.b1.d2.e2.g1.d1_xmr-next-day-fall-rebound_1d | buys after a fall | 0.1 | 19 | 0.97 | -0.24 | 1.21 | 1.39 | [-1.96, 2.31] | 0.67 | too short |
| 031-01.g1.d1_rebound-grows-with-volatility_1d | buys after a fall | 2.1 | 140 | 1.51 | 0.35 | 1.16 | 0.7 | [-0.01, 2.26] | -0.43 |  |
| 031-02.b1.b1.b1.d1_small-body-wide-uprun-day_1d | buys after a rise | 0.1 | 18 | -1.34 | -2.43 | 1.1 | 2.97 | [-4.72, 4.13] | 0.22 | too short |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d | buys after a rise | 1.9 | 244 | 1.18 | 0.16 | 1.02 | 0.37 | [0.39, 1.62] | 0.51 | LEANS ON MIDNIGHT |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d1_absorption-rebound-in-stressed-markets_1d | buys after a rise | 0.1 | 18 | 5.75 | 4.84 | 0.92 | 1.19 | [-1.08, 2.48] | 0.75 | too short |
| 031-01.g1_weekly-gains-carry-into-saturday_1d | reads the weekday | 1.1 | 87 | 1.04 | 0.18 | 0.86 | 0.57 | [-0.11, 1.79] | 0.55 |  |
| 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d | sells short | 1.1 | 53 | 1.13 | 0.43 | 0.7 | 0.41 | [-0.0, 1.21] | 0.66 |  |
| 032-01.b1.b1.e2.d2_chop-continuation-with-month_1d | buys after a rise | 0.1 | 18 | 0.35 | -0.34 | 0.69 | 1.16 | [-0.71, 3.09] | 0.93 | too short |
| 031-01.g1.g1.g1.g1_two-week-run-carries-saturday_1d | reads the weekday | 0.5 | 53 | 1.38 | 0.79 | 0.59 | 0.8 | [-0.8, 1.71] | 0.47 |  |
| 032-01.b1.b1.e2.d2.d1_chop-continuation-while-chop-lasts_1d | buys after a rise | 0.1 | 18 | 2.52 | 1.94 | 0.59 | 0.64 | [-0.62, 1.26] | 0.93 | too short |
| 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d1_weekend-fall-rebound-volatile.d1_weekend-fall-rebound-in-downtrend_1d | reads the weekday | 1.2 | 108 | 1.6 | 1.0 | 0.59 | 0.34 | [0.11, 1.19] | 0.75 | LEANS ON MIDNIGHT |
| 122-01_heavy-volume-up-day-continues_1d | buys after a fall | 0.1 | 37 | 2.17 | 1.74 | 0.43 | 0.63 | [-0.8, 1.33] | 0.89 |  |
| 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d | buys after a rise | 0.4 | 106 | 0.16 | -0.26 | 0.42 | 0.4 | [-0.16, 1.14] | 0.79 |  |
| 031-02.b1.b1.b1.g3_heavy-volume-extends-up-run_1d | buys after a rise | 0.1 | 18 | 1.47 | 1.06 | 0.42 | 0.33 | [-0.22, 0.81] | 0.98 | too short |
| 031-01.g1.g1.g1_two-week-run-carries-weekend_1d | reads the weekday | 1.1 | 142 | 0.48 | 0.1 | 0.39 | 0.49 | [-0.37, 1.22] | 0.66 |  |
| 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d | reads the weekday | 0.9 | 89 | 0.17 | -0.22 | 0.39 | 0.62 | [-0.67, 1.31] | 0.8 |  |
| 032-01.b1.b1.e2.d1.d2.d1_chop-continuation-along-30-day-drift_1d | buys after a rise | 0.1 | 35 | 0.46 | 0.08 | 0.38 | 0.39 | [-0.21, 1.0] | 0.91 |  |
| 032-01.b1.b1.e2.d1.d3_aligned-continuation-inside-chop_1d | buys after a rise | 0.1 | 18 | -0.1 | -0.41 | 0.31 | 0.38 | [-0.39, 0.81] | 0.96 | too short |
| 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d | buys after a rise | 0.1 | 35 | -1.45 | -1.73 | 0.28 | 0.17 | [0.07, 0.62] | 0.97 | LEANS ON MIDNIGHT |
| 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d | buys after a rise | 0.4 | 88 | 1.03 | 0.78 | 0.25 | 0.42 | [-0.29, 1.07] | 0.85 |  |
| 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d | reads the weekday | 3.2 | 244 | 0.93 | 0.71 | 0.22 | 0.49 | [-0.59, 0.97] | 0.26 |  |
| 033-02.d1_upside-break-five-day-hold_1d | buys after a rise | 0.9 | 125 | 1.65 | 1.46 | 0.2 | 0.24 | [-0.23, 0.54] | 0.9 |  |
| 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d | buys after a rise | 1.8 | 105 | 1.0 | 0.89 | 0.12 | 0.63 | [-0.87, 1.16] | 0.63 |  |
| 103-01.g2_wide-cluster-short-lift_1d | buys after a rise | 1.2 | 70 | 1.52 | 1.41 | 0.11 | 0.32 | [-0.45, 0.59] | 0.87 |  |
| 122-02.d1_concentrated-fall-of-real-size_1d | buys after a rise | 3.8 | 122 | 1.0 | 0.99 | 0.02 | 0.26 | [-0.36, 0.48] | 0.83 |  |
| 076-02.b1_wide-day-low-close-rebound_1d | buys after a fall | 6.9 | 244 | 0.21 | 0.21 | 0.0 | 0.41 | [-0.69, 0.65] | 0.68 |  |
| 103-02.g1.d1.b1_wide-day-lift-more-coins_1d | buys after a rise | 1.2 | 72 | -0.81 | -0.81 | 0.0 | 0.67 | [-0.97, 1.08] | 0.83 |  |
| 036-01.g1.b1_scaled-fall-rebound-more-coins_1d | buys after a rise | 0.9 | 35 | 0.97 | 0.99 | -0.01 | 0.47 | [-0.96, 0.43] | 0.91 |  |
| 023-01_flat-range-top-reverts-down.d1_flat-top-reverts-after-rise.b1_range-top-continues-in-risers_1d | buys after a rise | 0.5 | 141 | 0.88 | 0.89 | -0.01 | 0.14 | [-0.23, 0.22] | 0.93 |  |
| 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d | buys after a rise | 0.4 | 124 | 0.45 | 0.47 | -0.02 | 0.12 | [-0.22, 0.17] | 0.96 |  |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g2_five-day-rise-continues_1d | buys after a rise | 0.1 | 53 | 0.44 | 0.47 | -0.03 | 0.29 | [-0.47, 0.48] | 0.94 |  |
| 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d | buys after a fall | 2.3 | 227 | 1.06 | 1.17 | -0.1 | 0.45 | [-0.84, 0.61] | 0.21 |  |
| 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins.d2_strong-nearness-power-reversals.d1_nearness-power-reversal-long_1d | buys after a rise | 0.4 | 71 | 0.37 | 0.48 | -0.1 | 0.15 | [-0.35, 0.12] | 0.97 |  |
| 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d | buys after a rise | 0.7 | 141 | 0.14 | 0.25 | -0.11 | 0.14 | [-0.33, 0.12] | 0.86 |  |
| 103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d | buys after a rise | 0.2 | 18 | 1.83 | 1.95 | -0.12 | 0.66 | [-0.96, 0.18] | 0.96 | too short |
| 134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days_1d | sells short | 4.0 | 141 | 0.36 | 0.49 | -0.12 | 0.43 | [-0.85, 0.57] | 0.75 |  |
| 134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days_1d | sells short | 0.5 | 19 | -0.46 | -0.34 | -0.12 | 1.48 | [-2.66, 1.99] | 0.65 | too short |
| 031-01.g1.g1.g1.g2_thursday-run-carries-two-days_1d | reads the weekday | 0.4 | 70 | 1.02 | 1.16 | -0.14 | 0.61 | [-1.21, 0.78] | 0.54 |  |
| 074-01.b1.d2_run-break-fade-steep-slide_1d | sells short | 7.8 | 227 | -0.04 | 0.11 | -0.15 | 0.43 | [-0.9, 0.53] | 0.55 |  |
| 031-02.b1.b2_flat-day-after-strong-rise_1d | buys after a rise | 1.3 | 227 | 0.87 | 1.04 | -0.17 | 0.3 | [-0.63, 0.35] | 0.62 |  |
| 122-02_concentrated-fall-share-rebound_1d | buys after a rise | 4.8 | 158 | 0.24 | 0.43 | -0.19 | 0.23 | [-0.42, 0.32] | 0.87 |  |
| 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d | reads the weekday | 1.3 | 157 | 0.92 | 1.11 | -0.19 | 0.32 | [-0.77, 0.27] | 0.8 |  |
| 031-01.g1.g2.d1_monthly-gain-lifts-saturday_1d | reads the weekday | 1.8 | 158 | 0.57 | 0.77 | -0.2 | 0.64 | [-1.2, 0.91] | 0.32 |  |
| 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d | reads the weekday | 2.5 | 244 | 0.79 | 1.05 | -0.26 | 0.49 | [-1.07, 0.54] | 0.18 |  |
| 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d1_weekend-fall-rebound-volatile.d2_agitated-downtrend-weekend-rebound_1d | reads the weekday | 0.8 | 55 | 0.82 | 1.11 | -0.29 | 1.29 | [-2.46, 1.95] | -0.23 |  |
| 052-01_down-day-low-close-rebound_1d | buys after a fall | 0.1 | 54 | -1.06 | -0.71 | -0.35 | 0.57 | [-1.34, 0.55] | 0.85 |  |
| 032-01.b1.b1.e2.d1.d1_chop-continuation-with-monthly-lean_1d | buys after a rise | 0.1 | 19 | -0.72 | -0.3 | -0.42 | 1.15 | [-2.76, 0.92] | 0.89 | too short |
| 031-01.g1.g1_midweek-run-carries-into-saturday_1d | reads the weekday | 2.5 | 193 | 0.11 | 0.54 | -0.43 | 0.56 | [-1.32, 0.56] | 0.48 |  |
| 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d | buys after a fall | 1.5 | 105 | 0.65 | 1.13 | -0.48 | 0.66 | [-1.67, 0.5] | 0.15 |  |
| 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d | reads the weekday | 0.1 | 18 | -0.82 | -0.29 | -0.53 | 0.97 | [-0.95, 1.34] | 0.92 | too short |
| 033-02_upside-break-continues-rising_1d | buys after a rise | 0.1 | 18 | -1.26 | -0.74 | -0.53 | 1.63 | [-2.26, 3.2] | 0.76 | too short |
| 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.g1_range-expansion-precedes-rises.d2_wide-range-days-lead-rises.b1_range-versus-norm-both-sides.g1_wide-falling-days-rebound.d1_wide-falling-days-long-only_1d | buys after a fall | 0.1 | 35 | -1.83 | -1.27 | -0.56 | 0.7 | [-2.02, 0.21] | 0.8 |  |
| 136-01.g1.e2_convex-scaled-fall-rebound_1d | buys after a fall | 3.8 | 87 | -0.1 | 0.56 | -0.66 | 0.64 | [-1.71, 0.4] | 0.4 |  |
| 031-03.b1.b1.e2.e2_raw-scaled-rise-continuation_1d | buys after a rise | 0.1 | 18 | -2.24 | -1.11 | -1.13 | 1.43 | [-2.41, 1.99] | 0.82 | too short |
| 031-01.g1.g1.g2_volatile-weekends-follow-trend_1d | reads the weekday | 0.5 | 55 | -0.73 | 0.63 | -1.36 | 0.74 | [-2.52, -0.13] | 0.75 | LEANS ON NOON |
| 134-01.g1.b1.g1_falling-calm-weak-rebound-slide_1d | buys after a rise | 0.6 | 18 | nan | nan | nan | nan | [nan, nan] | nan | too short |
