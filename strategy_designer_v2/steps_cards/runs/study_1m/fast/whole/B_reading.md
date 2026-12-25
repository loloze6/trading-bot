Made by `read_b.py`. Compared: the five measures step 6 has today. The mean daily gain was a sixth one until 2026-11-30 (A18) and is only information now: it is left out of both sides.

**Each record**

| # | Strategy | bar | in | windows missing of asked | t then, now | Sharpe then, now | Calmar then, now | step 5 | step 6 | fails then | fails now | reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `031-03` swelling-volume-after-rises | 1d | replay | 4 of 465 | 2.29, 2.29 | 1.25, 1.25 | 1.05, 1.05 | confirmed | profitable enough | nothing | nothing | same |
| 2 | `017-01_presettle-drop-after-uptrend` post-midnight-settlement-shock-reversal | 1h | replay | 179 of 464 | 7.95, 9.21 | 0.17, 0.01 | 0.01, -0.06 | confirmed | not profitable enough | minus holding, Calmar | minus holding, one window out, Calmar | **CHANGED** |
| 3 | `028-04_low-volume-down-fade` quiet-dip-in-uptrend-recovers | 1h | v28 replay | 173 of 464 | 6.45, 7.96 | 0.42, -0.04 | 0.10, -0.02 | confirmed | not profitable enough | minus holding, Calmar | Sharpe, minus holding, one window out, Calmar | **CHANGED** |
| 4 | `019-03_upward-breakout-quiet-continuation` large-breakouts-in-rising-coins | 4h | v28 | 186 of 465 | 4.77, 5.64 | 1.92, 1.86 | 2.06, 1.85 | confirmed | profitable enough | nothing | nothing | same |
| 5 | `016-03_up-jump-price-reversal` volatile-evening-fall-rebound | 1h | v28 | 176 of 460 | 8.69, 9.85 | 0.95, 0.84 | 0.88, 0.63 | confirmed | not profitable enough | minus holding | minus holding, Calmar | **CHANGED** |
| 6 | `030-03_heavy-flat-high-close-reverses` heavy-low-close-next-day-rebound | 1d | v28 replay | 8 of 465 | 4.46, 4.32 | 0.85, 0.85 | 0.67, 0.66 | confirmed | not profitable enough | minus holding, Calmar | minus holding, Calmar | same |
| 7 | `031-01` monthly-gain-lifts-saturday | 1d | replay | 8 of 465 | 2.77, 2.78 | 0.83, 0.82 | 0.61, 0.60 | confirmed | not profitable enough | minus holding, Calmar | minus holding, Calmar | same |
| 8 | `032-01` aligned-continuation-inside-chop | 1d | replay | 8 of 465 | 4.04, 3.96 | 0.97, 1.00 | 0.74, 0.77 | confirmed | not profitable enough | minus holding, Calmar | minus holding | **CHANGED** |

**Measures that crossed their line**

| record | measure | then | now | line |
|---|---|---|---|---|
| `017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal_1h` | one window out | 0.0686 | -0.0910 | 0.0 |
| `028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h` | Sharpe | 0.4205 | -0.0356 | 0.0 |
| `028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h` | one window out | 0.2926 | -0.1951 | 0.0 |
| `016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h` | Calmar | 0.8788 | 0.6347 | 0.75 |
| `032-01.b1.b1.e2.d1.d3_aligned-continuation-inside-chop_1d` | Calmar | 0.7436 | 0.7720 | 0.75 |

**Size of the changes, both directions**

| bar | measure | records | went up | went down | mean change | lowest | highest |
|---|---|---|---|---|---|---|---|
| 1d | Calmar | 4 | 1 | 3 | -0.0008 | -0.0146 | 0.0285 |
| 1d | one window out | 4 | 1 | 3 | 0.0046 | -0.0155 | 0.038 |
| 1d | Sharpe | 4 | 1 | 3 | 0.0047 | -0.0105 | 0.0329 |
| 1d | minus holding | 4 | 0 | 4 | -0.038 | -0.0642 | -0.0124 |
| 1d | trades a day | 4 | 3 | 1 | 0.0003 | -0.0003 | 0.0007 |
| 1h, 4h | Calmar | 4 | 0 | 4 | -0.1597 | -0.2441 | -0.0685 |
| 1h, 4h | one window out | 4 | 0 | 4 | -0.1976 | -0.4877 | -0.0287 |
| 1h, 4h | Sharpe | 4 | 0 | 4 | -0.1929 | -0.4561 | -0.0547 |
| 1h, 4h | minus holding | 4 | 1 | 3 | -0.0758 | -0.3427 | 0.1461 |
| 1h, 4h | trades a day | 4 | 1 | 3 | -0.0087 | -0.0281 | 0.0057 |
