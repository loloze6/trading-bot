# The rule: a daily strategy must also earn at noon (`noon_rule.py`)

| | Without | Rule A: earned at noon | Rule B: noon at least half of midnight |
|---|---|---|---|
| sharpe | 2.38 | 2.34 | 2.12 |
| by year | {2018: 2.84, 2019: 2.68, 2020: 3.36, 2021: 3.04, 2022: 1.73, 2023: 2.7, 2024: 2.78, 2025: 1.02, 2026: 1.11} | {2018: 2.82, 2019: 2.74, 2020: 3.27, 2021: 2.8, 2022: 1.79, 2023: 2.77, 2024: 2.69, 2025: 1.02, 2026: 1.11} | {2018: 0.95, 2019: 2.64, 2020: 3.16, 2021: 2.71, 2022: 1.48, 2023: 2.58, 2024: 2.35, 2025: 0.99, 2026: 1.5} |
| from 2022, traded prices | 1.77 | 1.78 | 1.57 |
| yearly at a 20 % fall | 101.7 | 84.4 | 62.7 |
| difference |  | -0.04 | -0.26 |
| 5 to 95 |  | [-0.1, 0.03] | [-0.44, -0.07] |
| difference from 2022, traded prices |  | 0.01 | -0.2 |
| 5 to 95, from 2022 |  | [-0.04, 0.05] | [-0.41, 0.06] |
| strategy-windows left out, of the daily ones held |  | [30, 510] | [139, 510] |
| as many at random, median and 5 to 95 |  | [-0.01, -0.13, 0.04] | [-0.06, -0.19, 0.06] |
| the rule does better than, of 100 random |  | 25 | 0 |
| same from 2022, traded prices |  | 69 | 18 |
| left out most |  | {'011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d': 10, '011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d': 9, '011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d1_weekend-fall-rebound-volatile.d1_weekend-fall-rebound-in-downtrend_1d': 6, '031-01.g1.g1_midweek-run-carries-into-saturday_1d': 3, '103-01.g1.b2_range-multiple-three-day-lift_1d': 2} | {'074-01.b1.d2_run-break-fade-steep-slide_1d': 21, '011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d': 20, '011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d': 19, '076-02.b1_wide-day-low-close-rebound_1d': 18, '011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d1_weekend-fall-rebound-volatile.d1_weekend-fall-rebound-in-downtrend_1d': 12, '031-01.g1.g1_midweek-run-carries-into-saturday_1d': 12, '031-02.b1.b2_flat-day-after-strong-rise_1d': 8, '031-01.g1.g1.d2_midweek-fall-near-yearly-low_1d': 7} |
| READING |  | CHANGES NOTHING | COSTS |

Both periods: {"strategies seen in both": 44, "lean to 2021": 13, "lean from 2022": 10, "in both": 4, "expected if the two had nothing to do with each other": 3.0, "which": ["031-01.g1.g1.d2_midweek-fall-near-yearly-low_1d", "031-01.g1_weekly-gains-carry-into-saturday_1d", "022-01_learned-combined-signal-score.b1_rebound-after-large-daily-falls_1d", "011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d"]}

| Strategy | Days to 2021 | Midnight | Noon | From 2022: midnight, noon, weeks | Leans to 2021 | Leans from 2022 | In both |
|---|---|---|---|---|---|---|---|
| 074-01.b1.d2_run-break-fade-steep-slide_1d | 2173 | 0.94 | 0.09 | [-0.04, 0.11, 227] | yes |  |  |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d | 2174 | 1.05 | 1.23 | [1.18, 0.16, 244] |  | yes |  |
| 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d | 2174 | 0.33 | -0.07 | [0.93, 0.71, 244] | yes |  |  |
| 076-02.b1_wide-day-low-close-rebound_1d | 1932 | 1.42 | 0.64 | [0.21, 0.21, 244] | yes |  |  |
| 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d | 2174 | 1.17 | -0.1 | [0.79, 1.05, 244] | yes |  |  |
| 031-01.g1.d1_rebound-grows-with-volatility_1d | 2173 | 1.24 | 1.07 | [1.51, 0.35, 140] |  | yes |  |
| 122-02_concentrated-fall-share-rebound_1d | 2173 | 0.73 | 1.01 | [0.24, 0.43, 158] |  |  |  |
| 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d | 2174 | 0.88 | 1.02 | [1.06, 1.17, 227] |  |  |  |
| 134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days_1d | 2173 | 0.55 | 0.54 | [0.36, 0.49, 141] |  |  |  |
| 122-02.d1_concentrated-fall-of-real-size_1d | 2173 | 0.87 | 1.22 | [1.0, 0.99, 122] |  |  |  |
| 031-02.b1.b2_flat-day-after-strong-rise_1d | 2174 | 1.57 | 0.64 | [0.87, 1.04, 227] | yes |  |  |
| 031-01.g1.g1_midweek-run-carries-into-saturday_1d | 2174 | 0.38 | 0.05 | [0.11, 0.54, 193] | yes |  |  |
| 031-01.g1.g2.d1_monthly-gain-lifts-saturday_1d | 2174 | 0.97 | 0.64 | [0.57, 0.77, 158] |  |  |  |
| 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d1_weekend-fall-rebound-volatile.d1_weekend-fall-rebound-in-downtrend_1d | 2174 | 0.89 | 0.09 | [1.6, 1.0, 108] | yes |  |  |
| 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d | 2174 | 1.25 | 1.29 | [0.92, 1.11, 157] |  |  |  |
| 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d | 2174 | 1.47 | 1.08 | [0.14, 0.25, 141] |  |  |  |
| 103-02.g1.d1.b1_wide-day-lift-more-coins_1d | 2174 | 0.15 | 0.43 | [-0.81, -0.81, 72] |  |  |  |
| 036-01.g1.b1_scaled-fall-rebound-more-coins_1d | 2173 | 0.89 | 1.03 | [0.97, 0.99, 35] |  |  |  |
| 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d | 2174 | 1.49 | 1.19 | [1.03, 0.78, 88] |  |  |  |
| 031-01.g1.g1.d2_midweek-fall-near-yearly-low_1d | 2174 | 0.91 | 0.2 | [0.44, -1.3, 53] | yes | yes | **YES** |
| 031-01.g1.g1.g1.g2_thursday-run-carries-two-days_1d | 2174 | 0.84 | 1.09 | [1.02, 1.16, 70] |  |  |  |
| 031-01.g1.g1.g1_two-week-run-carries-weekend_1d | 2174 | 0.99 | 1.05 | [0.48, 0.1, 142] |  | yes |  |
| 031-01.g1.g1.g2_volatile-weekends-follow-trend_1d | 2174 | 1.1 | 1.22 | [-0.73, 0.63, 55] |  |  |  |
| 031-01.g1_weekly-gains-carry-into-saturday_1d | 2174 | 0.8 | 0.35 | [1.04, 0.18, 87] | yes | yes | **YES** |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g2_five-day-rise-continues_1d | 2054 | 1.24 | 1.51 | [0.44, 0.47, 53] |  |  |  |
| 138-01.e1.e2_choppy-fall-times-volume-rebound_1d | 1812 | 0.92 | 0.82 |  |  |  |  |
| 023-01_flat-range-top-reverts-down.d1_flat-top-reverts-after-rise.b1_range-top-continues-in-risers_1d | 2174 | 1.79 | 1.99 | [0.88, 0.89, 141] |  |  |  |
| 033-02.d1_upside-break-five-day-hold_1d | 2174 | 1.36 | 1.64 | [1.65, 1.46, 125] |  |  |  |
| 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d | 2174 | 1.06 | 1.21 | [0.45, 0.47, 124] |  |  |  |
| 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d | 2174 | 0.32 | 0.13 | [1.0, 0.89, 105] | yes |  |  |
| 136-01.g1.e2_convex-scaled-fall-rebound_1d | 2174 | 1.02 | 0.8 | [-0.1, 0.56, 87] |  |  |  |
| 022-01_learned-combined-signal-score.b1_rebound-after-large-daily-falls_1d | 2174 | 1.18 | 0.52 | [1.13, -0.45, 53] | yes | yes | **YES** |
| 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d | 2174 | 1.12 | 1.26 | [0.16, -0.26, 106] |  | yes |  |
| 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d | 2174 | 1.27 | 0.89 | [0.65, 1.13, 105] |  |  |  |
| 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.g1_range-expansion-precedes-rises.d2_wide-range-days-lead-rises.b1_range-versus-norm-both-sides.g1_wide-falling-days-rebound.d1_wide-falling-days-long-only_1d | 2174 | 1.34 | 0.85 | [-1.83, -1.27, 35] |  |  |  |
| 103-01.g2_wide-cluster-short-lift_1d | 2174 | 0.31 | 0.28 | [1.52, 1.41, 70] |  |  |  |
| 034-01.d1_wide-range-low-close-rebound_1d | 2174 | 1.11 | 0.79 | [2.28, -0.13, 19] |  |  |  |
| 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins.d2_strong-nearness-power-reversals.d1_nearness-power-reversal-long_1d | 1087 | 1.62 | 1.93 | [0.37, 0.48, 71] |  |  |  |
| 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d | 2174 | 0.89 | 0.09 | [0.17, -0.22, 89] | yes | yes | **YES** |
| 103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d | 1570 | 0.33 | 0.23 |  |  |  |  |
| 136-01.d1.b1_choppy-agitated-rebound-more-coins_1d | 2053 | 1.2 | 0.87 |  |  |  |  |
| 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d | 2174 | 1.76 | 2.02 | [-1.45, -1.73, 35] |  |  |  |
| 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d | 2174 | 1.32 | 1.52 | [-0.82, -0.29, 18] |  |  |  |
| 052-01_down-day-low-close-rebound_1d | 2174 | 1.0 | 0.53 | [-1.06, -0.71, 54] |  |  |  |
| 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d | 2174 | 0.62 | 0.52 | [1.13, 0.43, 53] |  | yes |  |
| 031-01.g1.g1.g1.g1_two-week-run-carries-saturday_1d | 2174 | 0.82 | 0.74 | [1.38, 0.79, 53] |  |  |  |
| 032-01.b1.b1.e2.d1.d1_chop-continuation-with-monthly-lean_1d | 2174 | 1.34 | 1.16 | [-0.72, -0.3, 19] |  |  |  |
| 032-01.b1.b1.e2.d1.d2.d1_chop-continuation-along-30-day-drift_1d | 2174 | 1.34 | 1.16 | [0.46, 0.08, 35] |  | yes |  |
| 032-01.b1.b1.e2.d2_chop-continuation-with-month_1d | 2174 | 1.34 | 1.16 | [0.35, -0.34, 18] |  |  |  |
| 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d1_weekend-fall-rebound-volatile.d2_agitated-downtrend-weekend-rebound_1d | 2174 | 0.96 | 0.15 | [0.82, 1.11, 55] | yes |  |  |
| 134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days_1d | 2174 | 0.55 | 0.54 | [-0.46, -0.34, 19] |  |  |  |
| 103-01.g1.b2_range-multiple-three-day-lift_1d | 1087 | -0.48 | -0.06 |  |  |  |  |
| 133-02.g2.d1_crowd-up-burst-keeps-rising_1d | 1569 | 1.72 | 1.83 |  |  |  |  |
| 122-01_heavy-volume-up-day-continues_1d | 2174 | 1.68 | 1.72 | [2.17, 1.74, 37] |  |  |  |
| 031-03.b1.b1.e2.e2_raw-scaled-rise-continuation_1d | 2174 | 0.96 | 1.25 | [-2.24, -1.11, 18] |  |  |  |
| 031-01.g1.g2_monthly-trend-carries-into-saturday_1d | 1449 | 0.47 | 0.94 |  |  |  |  |
| 033-02_upside-break-continues-rising_1d | 2174 | 1.36 | 1.64 | [-1.26, -0.74, 18] |  |  |  |
| 032-01.b1.b1.e2.d1.d3_aligned-continuation-inside-chop_1d | 2174 | 1.34 | 1.16 | [-0.1, -0.41, 18] |  |  |  |
| 032-01.b1.b1.e2.d2.d1_chop-continuation-while-chop-lasts_1d | 2174 | 1.34 | 1.16 | [2.52, 1.94, 18] |  |  |  |
| 134-01.g1.b1.g1_falling-calm-weak-rebound-slide_1d | 2174 | 0.66 | 0.37 | [nan, nan, 18] |  |  |  |
| 134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues_1d | 2174 | 0.66 | 0.37 | [-1.19, -3.12, 18] |  |  |  |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d1_absorption-rebound-in-stressed-markets_1d | 2174 | 1.04 | 0.61 | [5.75, 4.84, 18] |  |  |  |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d1_extreme-surge-low-close-rise_1d | 1569 | 1.04 | 0.58 |  |  |  |  |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d2_absorption-in-volatile-markets_1d | 966 | 1.66 | 1.35 |  |  |  |  |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.g2_low-close-rebound-in-volatility_1d | 1691 | 1.34 | 0.74 |  |  |  |  |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise_1d | 1691 | 1.14 | 1.6 |  |  |  |  |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d | 1328 | 0.61 | 1.11 |  |  |  |  |
| 103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d | 1932 | 1.05 | 1.33 | [1.83, 1.95, 18] |  |  |  |
| 031-02.b1.b1.b1.d1_small-body-wide-uprun-day_1d | 2174 | 1.39 | 1.48 | [-1.34, -2.43, 18] |  |  |  |
| 031-02.b1.b1.b1.g3_heavy-volume-extends-up-run_1d | 2174 | 1.68 | 1.86 | [1.47, 1.06, 18] |  |  |  |
| 031-03.g1.b1.d2.e2.g1.d1_xmr-next-day-fall-rebound_1d | 2174 | 1.06 | 0.76 | [0.97, -0.24, 19] |  |  |  |
| 031-03.g1.b1.g2_swelling-volume-after-rises_1d | 1691 | 1.3 | 1.37 |  |  |  |  |
| 035-02_break-swings-above-continues_1d | 1206 | 2.16 | 1.8 |  |  |  |  |
| 006-04_upside-squeeze-break-continuation.b1_wide-range-breakout-continuation.g1_one-day-drop-rebound_1d | 1087 | 0.91 | 0.81 |  |  |  |  |
| 134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip_1d | 1087 | 0.89 | 0.52 |  |  |  |  |
