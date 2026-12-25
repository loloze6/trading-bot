Made by `tables.py`.

**Answers of step 6, by bar, turnover and holder**

| of | which | records | pay at the engine's charge | at ours, way 1 | way 2 | refused to paying: way 1, way 2, both | paying to refused | Sharpe change, middle (lowest, highest), way 1 | way 2  | charge, engine, ours way 1, bps |
|---|---|---|---|---|---|---|---|---|---|---|
| all |  | 290 | 145 | 152 | 152 | 7, 7, 7 | 0, 0, 0 | +0.014 (-0.007, +0.215) | +0.022 (-0.001, +0.308) | 14.1, 11.5 |
| bars | 1d | 245 | 119 | 124 | 124 | 5, 5, 5 | 0, 0, 0 | +0.013 (-0.007, +0.215) | +0.022 (-0.001, +0.213) | 14.1, 11.5 |
| bars | 1h, 4h | 45 | 26 | 28 | 28 | 2, 2, 2 | 0, 0, 0 | +0.018 (+0.001, +0.202) | +0.027 (+0.004, +0.308) | 14.1, 11.3 |
| turnover | low | 97 | 61 | 64 | 64 | 3, 3, 3 | 0, 0, 0 | +0.004 (-0.007, +0.215) | +0.008 (-0.001, +0.213) | 13.3, 10.9 |
| turnover | middle | 96 | 60 | 61 | 61 | 1, 1, 1 | 0, 0, 0 | +0.008 (-0.004, +0.105) | +0.015 (+0.006, +0.143) | 14.0, 11.5 |
| turnover | high | 97 | 24 | 27 | 27 | 3, 3, 3 | 0, 0, 0 | +0.034 (+0.009, +0.202) | +0.052 (+0.015, +0.308) | 14.2, 11.5 |
| held | none | 186 | 106 | 112 | 112 | 6, 6, 6 | 0, 0, 0 | +0.010 (-0.007, +0.215) | +0.016 (-0.001, +0.213) | 14.0, 11.5 |
| held | replay only | 62 | 21 | 22 | 22 | 1, 1, 1 | 0, 0, 0 | +0.020 (-0.000, +0.099) | +0.029 (+0.004, +0.135) | 14.2, 11.5 |
| held | v28 | 27 | 10 | 10 | 10 | 0, 0, 0 | 0, 0, 0 | +0.019 (-0.003, +0.202) | +0.030 (+0.000, +0.308) | 14.2, 11.4 |
| held | v8 | 15 | 8 | 8 | 8 | 0, 0, 0 | 0, 0, 0 | +0.015 (+0.007, +0.056) | +0.025 (+0.014, +0.069) | 14.1, 11.5 |


**The records that turn** (engine's charge; ours way 1; ours way 2)

| record | bar | in | step 5 | traded a day | pays | Sharpe | minus holding | Calmar | fails, engine | fails, way 1 | fails, way 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.d2_nearness-without-the-short-side.b1_nearness-to-high-more-coins_1h | 1h |  | confirmed | 0.19 | False; True; True | 0.92; 0.95; 0.97 | 0.10; 0.13; 0.15 | 0.69; 0.75; 0.79 | Calmar | nothing | nothing |
| 016-03_up-jump-price-reversal.d1_grinding-rises-keep-rising_1h | 1h |  | no effect | 0.17 | False; True; True | 1.22; 1.24; 1.25 | 0.24; 0.27; 0.28 | 0.70; 0.75; 0.76 | Calmar | nothing | nothing |
| 031-01.g1_wide-day-low-close-rebounds_1d | 1d |  | inconclusive | 0.06 | False; True; True | 1.07; 1.09; 1.10 | -0.00; 0.02; 0.03 | 0.95; 0.96; 0.99 | minus holding | nothing | nothing |
| 049-01_wide-day-low-close-rebound_1d | 1d |  | confirmed | 0.32 | False; True; True | 1.06; 1.09; 1.11 | -0.02; 0.02; 0.04 | 0.75; 0.78; 0.80 | minus holding, Calmar | nothing | nothing |
| 047-01.b1_scaled-fall-rebound-more-coins_1d | 1d |  | inconclusive | 0.02 | False; True; True | 0.84; 0.93; 0.93 | 0.29; 0.38; 0.38 | 0.64; 0.78; 0.78 | Calmar | nothing | nothing |
| 034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d | 1d |  | inconclusive | 0.02 | False; True; True | 0.84; 0.93; 0.93 | 0.29; 0.38; 0.38 | 0.64; 0.78; 0.78 | Calmar | nothing | nothing |
| 036-01.g1.b1_scaled-fall-rebound-more-coins_1d | 1d | replay | confirmed | 0.02 | False; True; True | 0.84; 0.93; 0.93 | 0.29; 0.38; 0.38 | 0.64; 0.78; 0.78 | Calmar | nothing | nothing |


Reasons that change without the answer: 13. By measure, records on the other side of its line (now passes, now fails): Sharpe: way 1 1, 0; way 2 1, 0; minus holding: way 1 4, 0; way 2 6, 0; one window out: way 1 5, 0; way 2 7, 0; Calmar: way 1 8, 0; way 2 8, 0


**The book's money a day by year** (2026 to 31 August; the ways are the same from 2022 on)

| which | year | records | above 0: before costs, engine's, ours | loss to gain | gain to loss | middle, bps a day: before, engine's, ours |
|---|---|---|---|---|---|---|
| all | 2022 | 290 | 116, 85, 85 | 0 | 0 | -1.3, -3.1, -3.1 |
| all | 2025 | 290 | 169, 134, 144 | 10 | 0 | 0.6, -0.6, -0.0 |
| all | 2026 | 290 | 169, 125, 136 | 11 | 0 | 1.1, -0.5, -0.1 |
| 1d | 2022 | 245 | 97, 69, 69 | 0 | 0 | -1.2, -3.1, -3.1 |
| 1d | 2025 | 245 | 147, 117, 125 | 8 | 0 | 0.7, -0.3, 0.0 |
| 1d | 2026 | 245 | 148, 111, 119 | 8 | 0 | 1.4, -0.4, -0.0 |
| 1h, 4h | 2022 | 45 | 19, 16, 16 | 0 | 0 | -1.7, -3.8, -3.9 |
| 1h, 4h | 2025 | 45 | 22, 17, 19 | 2 | 0 | -0.0, -0.9, -0.6 |
| 1h, 4h | 2026 | 45 | 21, 14, 17 | 3 | 0 | -0.2, -1.1, -0.9 |
| v8 | 2022 | 15 | 11, 10, 10 | 0 | 0 | 1.5, 0.6, 0.6 |
| v8 | 2025 | 15 | 10, 8, 9 | 1 | 0 | 1.1, 0.2, 0.5 |
| v8 | 2026 | 15 | 11, 7, 8 | 1 | 0 | 1.0, -0.2, 0.2 |
| v28 | 2022 | 36 | 24, 21, 21 | 0 | 0 | 1.6, 0.7, 0.7 |
| v28 | 2025 | 36 | 28, 23, 25 | 2 | 0 | 2.1, 1.3, 1.6 |
| v28 | 2026 | 36 | 19, 11, 12 | 1 | 0 | 0.3, -0.7, -0.3 |


**Refused for cost alone** (refused at the engine's charge, passes with no cost at all): 59; of them confirmed by step 5 51; pass at ours both ways 7, confirmed too 3

| record | bar | in | step 5 | traded a day | Sharpe none; engine; ours 1; 2 | Calmar | minus holding |
|---|---|---|---|---|---|---|---|
| 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h | 1h | v28 replay | confirmed | 0.81 | 2.11; -0.04; 0.17; 0.27 | 2.70; -0.02; 0.02; 0.05 | 1.13; -1.01; -0.81; -0.70 |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.g2_heavy-volume-low-close-reversal_1d | 1d |  | confirmed | 0.36 | 1.27; 0.84; 0.88; 0.90 | 1.19; 0.54; 0.57; 0.59 | 0.20; -0.23; -0.19; -0.17 |
| 037-02_fall-range-beyond-loss-rebound_1d | 1d |  | confirmed | 0.35 | 1.13; 0.64; 0.69; 0.71 | 0.90; 0.29; 0.37; 0.38 | 0.06; -0.43; -0.38; -0.36 |
| 033-01.d1_wide-day-low-close-rebound_1d | 1d |  | confirmed | 0.32 | 1.40; 1.02; 1.06; 1.08 | 1.30; 0.70; 0.73; 0.75 | 0.33; -0.05; -0.01; 0.01 |
| 035-02_swing-wide-low-close-rebounds_1d | 1d |  | confirmed | 0.32 | 1.32; 0.95; 0.98; 1.00 | 1.31; 0.67; 0.70; 0.72 | 0.25; -0.13; -0.09; -0.07 |
| 035-01_wide-low-close-rebounds_1d | 1d |  | confirmed | 0.32 | 1.38; 1.00; 1.04; 1.05 | 1.30; 0.68; 0.72; 0.73 | 0.31; -0.07; -0.04; -0.02 |
| 049-01_wide-day-low-close-rebound_1d | 1d |  | confirmed | 0.32 | 1.43; 1.06; 1.09; 1.11 | 1.38; 0.75; 0.78; 0.80 | 0.35; -0.02; 0.02; 0.04 |
| 031-02.b1.d2_rebound-graded-by-turbulence_1d | 1d |  | inconclusive | 0.3 | 1.03; 0.69; 0.72; 0.74 | 0.80; 0.35; 0.42; 0.43 | 0.01; -0.33; -0.30; -0.28 |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close_1d | 1d |  | confirmed | 0.3 | 1.30; 0.93; 0.97; 0.99 | 1.13; 0.60; 0.63; 0.65 | 0.23; -0.14; -0.10; -0.09 |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d1_absorption-rebound-in-stressed-markets_1d | 1d | replay | confirmed | 0.3 | 1.03; 0.59; 0.64; 0.66 | 0.89; 0.26; 0.34; 0.35 | 0.09; -0.35; -0.30; -0.28 |
| 041-02_wide-down-day-next-day-rebound_1d | 1d |  | confirmed | 0.3 | 1.10; 0.61; 0.65; 0.68 | 0.89; 0.29; 0.38; 0.40 | 0.02; -0.46; -0.42; -0.40 |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.g2_low-close-rebound-in-volatility_1d | 1d | replay | confirmed | 0.29 | 1.18; 0.83; 0.86; 0.88 | 0.83; 0.48; 0.50; 0.52 | 0.11; -0.24; -0.21; -0.19 |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d1_extreme-surge-low-close-rise_1d | 1d | replay | confirmed | 0.29 | 1.34; 0.92; 0.96; 0.98 | 1.25; 0.60; 0.64; 0.66 | 0.27; -0.15; -0.11; -0.09 |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g1_volatile-regime-fall-rebound_1d | 1d |  | confirmed | 0.29 | 0.97; 0.51; 0.55; 0.58 | 0.78; 0.20; 0.26; 0.28 | 0.04; -0.43; -0.39; -0.36 |
| 017-05_settlement-move-reverses-after.d1_settlement-fall-recovers-over-day.d2_settlement-fall-recovers-after-runup.b1_settlement-fall-recovery-more-coins_1h | 1h | replay | confirmed | 0.26 | 1.42; 0.96; 1.00; 1.02 | 1.18; 0.54; 0.61; 0.63 | 0.45; -0.02; 0.03; 0.05 |
| 075-01.d2_heavy-volume-fall-two-day-rebound_1d | 1d |  | confirmed | 0.22 | 1.11; 0.78; 0.81; 0.82 | 0.92; 0.49; 0.54; 0.56 | 0.04; -0.30; -0.26; -0.25 |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise_1d | 1d | replay | confirmed | 0.21 | 1.35; 1.01; 1.04; 1.06 | 1.22; 0.70; 0.73; 0.74 | 0.28; -0.06; -0.03; -0.02 |
| 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.e1_weekly-momentum-three-day-continuation_4h | 4h |  | confirmed | 0.2 | 1.12; 0.89; 0.91; 0.93 | 1.27; 0.78; 0.88; 0.90 | 0.04; -0.18; -0.16; -0.15 |
| 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h | 1h | v28 replay | confirmed | 0.2 | 1.20; 0.49; 0.57; 0.60 | 1.05; 0.22; 0.30; 0.32 | 0.22; -0.48; -0.40; -0.37 |
| 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.d2_nearness-without-the-short-side.b1_nearness-to-high-more-coins_1h | 1h |  | confirmed | 0.19 | 1.23; 0.92; 0.95; 0.97 | 1.13; 0.69; 0.75; 0.79 | 0.42; 0.10; 0.13; 0.15 |
| 016-03_up-jump-price-reversal.d1_grinding-rises-keep-rising_1h | 1h |  | no effect | 0.17 | 1.42; 1.22; 1.24; 1.25 | 0.98; 0.70; 0.75; 0.76 | 0.45; 0.24; 0.27; 0.28 |
| 011-01_weekend-rise-reverses-monday.d2_weekend-falls-rebound-early-week.g2_two-week-trend-continues-weekly_1d | 1d |  | confirmed | 0.16 | 1.11; 0.89; 0.92; 0.93 | 1.19; 0.79; 0.82; 0.85 | 0.04; -0.18; -0.16; -0.15 |
| 134-01_absolute-shock-next-day-premium_1d | 1d |  | confirmed | 0.16 | 1.24; 0.95; 0.97; 0.99 | 0.89; 0.59; 0.60; 0.62 | 0.17; -0.12; -0.10; -0.08 |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d2_absorption-in-volatile-markets_1d | 1d | replay | confirmed | 0.15 | 1.21; 0.96; 0.98; 1.00 | 1.00; 0.69; 0.71; 0.73 | 0.29; 0.05; 0.07; 0.08 |
| 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h | 1h | v28 | confirmed | 0.14 | 1.16; 0.84; 0.88; 0.89 | 1.08; 0.63; 0.70; 0.73 | 0.21; -0.11; -0.08; -0.06 |
| 031-01.g1.g1.g1_two-week-run-carries-weekend_1d | 1d | v28 replay | confirmed | 0.13 | 1.23; 0.85; 0.89; 0.91 | 1.14; 0.62; 0.69; 0.71 | 0.16; -0.22; -0.18; -0.16 |
| 034-01.d1_wide-range-low-close-rebound_1d | 1d | v28 replay | confirmed | 0.12 | 1.05; 0.83; 0.85; 0.87 | 1.11; 0.67; 0.77; 0.79 | 0.15; -0.07; -0.05; -0.04 |
| 031-01.g1.g1.d2_midweek-fall-near-yearly-low_1d | 1d | replay | confirmed | 0.12 | 1.02; 0.51; 0.56; 0.60 | 0.92; 0.27; 0.34; 0.38 | 0.07; -0.44; -0.39; -0.35 |
| 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d | 1d | v28 replay | confirmed | 0.11 | 1.24; 1.07; 1.09; 1.10 | 0.96; 0.72; 0.74; 0.75 | 0.17; 0.00; 0.02; 0.03 |
| 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.g1_range-expansion-precedes-rises.d2_wide-range-days-lead-rises.b1_range-versus-norm-both-sides.g1_wide-falling-days-rebound.d1_wide-falling-days-long-only_1d | 1d | replay | confirmed | 0.11 | 1.09; 0.91; 0.93; 0.94 | 0.90; 0.64; 0.66; 0.67 | 0.02; -0.16; -0.14; -0.14 |
| 032-01.b1.b1.e2.d1.d2.d1_chop-continuation-along-30-day-drift_1d | 1d | replay | confirmed | 0.09 | 1.15; 1.00; 1.02; 1.02 | 1.03; 0.77; 0.84; 0.85 | 0.07; -0.07; -0.06; -0.05 |
| 032-01.b1.b1.e2.d1.d3_aligned-continuation-inside-chop_1d | 1d | replay | confirmed | 0.09 | 1.15; 1.00; 1.02; 1.02 | 1.03; 0.77; 0.84; 0.85 | 0.07; -0.07; -0.06; -0.05 |
| 032-01.b1.b1.e2.d2.d1_chop-continuation-while-chop-lasts_1d | 1d | replay | confirmed | 0.09 | 1.15; 1.00; 1.02; 1.02 | 1.03; 0.77; 0.84; 0.85 | 0.07; -0.07; -0.06; -0.05 |
| 032-01.b1.b1.e2.d2_chop-continuation-with-month_1d | 1d | replay | confirmed | 0.09 | 1.15; 1.00; 1.02; 1.02 | 1.03; 0.77; 0.84; 0.85 | 0.07; -0.07; -0.06; -0.05 |
| 032-01.b1.b1.e2.d1.d1_chop-continuation-with-monthly-lean_1d | 1d | replay | confirmed | 0.09 | 1.15; 1.00; 1.02; 1.02 | 1.03; 0.77; 0.84; 0.85 | 0.07; -0.07; -0.06; -0.05 |
| 031-01.g1.g1.d1_midweek-gain-lifts-saturday_1d | 1d |  | inconclusive | 0.09 | 1.18; 0.77; 0.80; 0.82 | 0.89; 0.46; 0.46; 0.49 | 0.11; -0.30; -0.27; -0.25 |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d | 1d | v28 replay | confirmed | 0.08 | 1.13; 0.85; 0.87; 0.89 | 1.07; 0.66; 0.67; 0.69 | 0.06; -0.22; -0.20; -0.18 |
| 070-01.g1_calm-decline-long-run-break_1d | 1d |  | confirmed | 0.08 | 1.23; 0.58; 0.69; 0.73 | 0.99; 0.27; 0.41; 0.44 | 1.05; 0.40; 0.51; 0.55 |
| 031-01.g1.g2.d1_monthly-gain-lifts-saturday_1d | 1d | replay | confirmed | 0.07 | 1.11; 0.82; 0.83; 0.85 | 1.06; 0.60; 0.60; 0.63 | 0.04; -0.26; -0.24; -0.22 |
| 074-01.b1.g2_calm-downtrend-relief-fade_1d | 1d |  | confirmed | 0.07 | 1.20; 0.56; 0.67; 0.70 | 0.95; 0.26; 0.39; 0.42 | 1.01; 0.38; 0.49; 0.52 |
| 138-01.e1.e2_choppy-fall-times-volume-rebound_1d | 1d | replay | confirmed | 0.06 | 1.13; 0.74; 0.79; 0.80 | 1.19; 0.53; 0.68; 0.70 | 0.45; 0.06; 0.10; 0.12 |
| 031-01.g1.g1.g2_volatile-weekends-follow-trend_1d | 1d | replay | confirmed | 0.06 | 1.24; 0.99; 1.01; 1.02 | 1.07; 0.68; 0.75; 0.76 | 0.17; -0.08; -0.06; -0.05 |
| 031-01.g1_wide-day-low-close-rebounds_1d | 1d |  | inconclusive | 0.06 | 1.32; 1.07; 1.09; 1.10 | 1.32; 0.95; 0.96; 0.99 | 0.25; -0.00; 0.02; 0.03 |
| 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h | 1h | v8 replay | confirmed | 0.05 | 1.07; 0.85; 0.88; 0.89 | 0.81; 0.50; 0.52; 0.53 | 0.24; 0.02; 0.04; 0.06 |
| 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d | 1d | v28 replay | confirmed | 0.05 | 1.24; 1.02; 1.04; 1.05 | 1.18; 0.88; 0.88; 0.91 | 0.17; -0.05; -0.03; -0.02 |
| 138-01.e1.e1_choppy-volume-graded-fall-rebound_1d | 1d |  | confirmed | 0.05 | 1.09; 0.77; 0.81; 0.82 | 0.97; 0.53; 0.56; 0.57 | 0.40; 0.09; 0.13; 0.14 |
| 135-01_rising-market-shock-next-rise_1d | 1d |  | confirmed | 0.05 | 1.41; 1.13; 1.13; 1.15 | 0.92; 0.66; 0.67; 0.68 | 0.38; 0.10; 0.11; 0.13 |
| 138-02_choppy-heavy-volume-fall-rebound_1d | 1d |  | confirmed | 0.05 | 1.09; 0.77; 0.81; 0.82 | 0.97; 0.53; 0.56; 0.57 | 0.40; 0.09; 0.13; 0.14 |
| 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d | 1d | v8 replay | confirmed | 0.04 | 1.09; 0.85; 0.87; 0.88 | 1.07; 0.79; 0.81; 0.82 | 0.01; -0.22; -0.21; -0.19 |
| 103-01.g1.b2_range-multiple-three-day-lift_1d | 1d | replay | confirmed | 0.03 | 0.95; 0.76; 0.79; 0.79 | 0.94; 0.63; 0.67; 0.67 | 0.68; 0.48; 0.52; 0.52 |
| 031-01.g1.d2_wide-low-close-in-volatile-coins_1d | 1d |  | inconclusive | 0.03 | 1.19; 1.04; 1.05; 1.06 | 1.29; 1.07; 1.08; 1.10 | 0.12; -0.04; -0.03; -0.02 |
| 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d | 1d | v28 replay | confirmed | 0.03 | 1.08; 0.78; 0.84; 0.83 | 1.13; 0.60; 0.70; 0.70 | 0.81; 0.51; 0.56; 0.56 |
| 034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d | 1d |  | inconclusive | 0.02 | 1.11; 0.84; 0.93; 0.93 | 1.03; 0.64; 0.78; 0.78 | 0.57; 0.29; 0.38; 0.38 |
| 103-02.d1.e1_wide-day-three-day-rise_1d | 1d |  | confirmed | 0.02 | 1.00; 0.87; 0.88; 0.88 | 0.86; 0.68; 0.69; 0.71 | 0.22; 0.09; 0.10; 0.11 |
| 047-01.b1_scaled-fall-rebound-more-coins_1d | 1d |  | inconclusive | 0.02 | 1.11; 0.84; 0.93; 0.93 | 1.03; 0.64; 0.78; 0.78 | 0.57; 0.29; 0.38; 0.38 |
| 036-01.g1.b1_scaled-fall-rebound-more-coins_1d | 1d | replay | confirmed | 0.02 | 1.11; 0.84; 0.93; 0.93 | 1.03; 0.64; 0.78; 0.78 | 0.57; 0.29; 0.38; 0.38 |
| 077-01_choppy-agitated-wide-low-close-rebound_1d | 1d |  | inconclusive | 0.01 | 1.18; 0.95; 0.97; 0.98 | 0.98; 0.64; 0.67; 0.69 | 0.21; -0.02; -0.01; 0.01 |
| 122-02_concentrated-fall-share-rebound_1d | 1d | v28 replay | confirmed | 0.01 | 0.84; 0.67; 0.73; 0.73 | 0.77; 0.52; 0.60; 0.60 | 0.30; 0.13; 0.18; 0.18 |
| 122-02.d1_concentrated-fall-of-real-size_1d | 1d | replay | confirmed | 0.01 | 0.92; 0.75; 0.80; 0.80 | 0.88; 0.63; 0.71; 0.71 | 0.37; 0.20; 0.26; 0.26 |


**Held by v8 or v28**

| record | bar | in | pays | Sharpe | Calmar |
|---|---|---|---|---|---|
| b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h | 4h | v28 | True; True; True | 1.86; 1.87; 1.88 | 1.85; 1.86; 1.87 |
| settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h | 1h | v28 replay | False; False; False | 0.49; 0.57; 0.60 | 0.22; 0.30; 0.32 |
| kend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h | 1h | v28 replay | False; False; False | 0.82; 0.85; 0.87 | 0.42; 0.47; 0.48 |
| ttlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h | 1h | v28 replay | False; False; False | 0.17; 0.26; 0.29 | 0.01; 0.07; 0.09 |
| -04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h | 1h | v28 replay | False; False; False | 0.80; 0.81; 0.82 | 0.47; 0.52; 0.53 |
| versal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h | 1h | v28 | False; False; False | 0.84; 0.88; 0.89 | 0.63; 0.70; 0.73 |
| 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h | 1h | v28 replay | False; False; False | -0.04; 0.17; 0.27 | -0.02; 0.02; 0.05 |
| 058-03.b1.d2.e1_calm-rise-signed-average-distance_1d | 1d | v28 | True; True; True | 2.09; 2.08; 2.09 | 3.76; 3.75; 3.76 |
| 034-01.d1_wide-range-low-close-rebound_1d | 1d | v28 replay | False; False; False | 0.83; 0.85; 0.87 | 0.67; 0.77; 0.79 |
| nce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d | 1d | v28 replay | False; False; False | 1.07; 1.09; 1.10 | 0.72; 0.74; 0.75 |
| 032-02.b1.e2_tight-range-breakouts-continue_1d | 1d | v28 | True; True; True | 1.32; 1.32; 1.32 | 1.19; 1.19; 1.19 |
| 031-01.g1.g1_midweek-run-carries-into-saturday_1d | 1d | v28 replay | False; False; False | 0.16; 0.21; 0.24 | 0.05; 0.07; 0.09 |
| -04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d | 1d | v28 replay | False; False; False | 0.98; 0.99; 1.00 | 0.58; 0.58; 0.59 |
| -volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d | 1d | v28 replay | False; False; False | 0.85; 0.87; 0.89 | 0.66; 0.67; 0.69 |
| 22-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d | 1d | v28 | True; True; True | 1.21; 1.22; 1.22 | 1.30; 1.31; 1.32 |
| ge-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d | 1d | v28 replay | True; True; True | 1.28; 1.28; 1.29 | 0.85; 0.86; 0.86 |
| 031-01.g1.g1.g1_two-week-run-carries-weekend_1d | 1d | v28 replay | False; False; False | 0.85; 0.89; 0.91 | 0.62; 0.69; 0.71 |
| day.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d | 1d | v28 replay | False; False; False | 0.83; 0.85; 0.86 | 0.58; 0.59; 0.60 |
| ce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d | 1d | v28 replay | True; True; True | 1.49; 1.50; 1.50 | 1.14; 1.14; 1.15 |
| 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d | 1d | v28 replay | True; True; True | 1.22; 1.23; 1.24 | 1.27; 1.28; 1.32 |
| 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d | 1d | v28 replay | False; False; False | 1.02; 1.04; 1.05 | 0.88; 0.88; 0.91 |
| 031-02.b1.b2_flat-day-after-strong-rise_1d | 1d | v28 replay | True; True; True | 1.43; 1.44; 1.44 | 1.21; 1.21; 1.22 |
| avy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d | 1d | v8 replay | False; False; False | 0.85; 0.87; 0.88 | 0.79; 0.81; 0.82 |
| 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d | 1d | v28 replay | False; False; False | 0.78; 0.84; 0.83 | 0.60; 0.70; 0.70 |
| 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h | 4h | v28 replay | True; True; True | 1.67; 1.73; 1.76 | 0.92; 1.09; 1.11 |
| 136-01.g1.e2_convex-scaled-fall-rebound_1d | 1d | v28 replay | True; True; True | 1.07; 1.08; 1.10 | 1.02; 1.06; 1.08 |
| 092-01.e1.e1.e1_long-run-pause-continues_4h | 4h | v8 v28 replay | True; True; True | 1.35; 1.37; 1.38 | 1.05; 1.05; 1.08 |
| 122-02_concentrated-fall-share-rebound_1d | 1d | v28 replay | False; False; False | 0.67; 0.73; 0.73 | 0.52; 0.60; 0.60 |
| 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d | 1d | v8 replay | False; False; False | 0.76; 0.78; 0.79 | 0.56; 0.57; 0.58 |
| 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d | 1d | v8 replay | True; True; True | 1.24; 1.25; 1.27 | 0.99; 1.08; 1.10 |
| 031-01.g1_weekly-gains-carry-into-saturday_1d | 1d | v8 v28 replay | False; False; False | 0.74; 0.76; 0.78 | 0.54; 0.56; 0.57 |
| 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d | 1d | v8 v28 replay | True; True; True | 1.04; 1.06; 1.06 | 0.80; 0.87; 0.88 |
| 074-01.b1.d2_run-break-fade-steep-slide_1d | 1d | v8 v28 replay | False; False; False | 0.41; 0.47; 0.48 | 0.15; 0.22; 0.23 |
| al.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d | 1d | v8 | True; True; True | 1.54; 1.55; 1.56 | 1.58; 1.59; 1.60 |
| 18-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h | 1h | v8 v28 | True; True; True | 1.25; 1.27; 1.27 | 1.06; 1.07; 1.08 |
| 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d | 1d | v8 v28 | True; True; True | 0.89; 0.90; 0.90 | 1.15; 1.18; 1.18 |
| 077-01.b1_choppy-agitated-width-graded-rebound_1d | 1d | v8 | True; True; True | 1.31; 1.33; 1.35 | 1.26; 1.34; 1.37 |
| ay-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d | 1d | v8 v28 replay | False; False; False | 0.39; 0.40; 0.42 | 0.11; 0.11; 0.12 |
| und.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d | 1d | v8 v28 replay | True; True; True | 0.96; 0.97; 0.98 | 0.88; 0.89; 0.90 |
| inuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h | 1h | v8 replay | False; False; False | 0.85; 0.88; 0.89 | 0.50; 0.52; 0.53 |
| weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h | 1h | v8 v28 | False; False; False | 0.44; 0.45; 0.46 | 0.37; 0.37; 0.38 |
| 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d | 1d | v28 replay | False; False; False | 0.51; 0.52; 0.52 | 0.22; 0.23; 0.23 |


Answers that depend on PEPE's traded read as it is or halved: 1 of 35.
