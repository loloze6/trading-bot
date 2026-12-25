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
| 9 | `022-02_combination-beats-best-single` 28-day-momentum-over-10-days | 1d | v28 | 8 of 465 | 5.76, 6.04 | 1.18, 1.21 | 1.13, 1.30 | confirmed | profitable enough | nothing | nothing | same |
| 10 | `032-01` chop-continuation-with-monthly-lean | 1d | replay | 8 of 465 | 2.88, 3.00 | 0.97, 1.00 | 0.74, 0.77 | confirmed | not profitable enough | Calmar, minus holding | minus holding | **CHANGED** |
| 11 | `031-03` raw-scaled-rise-continuation | 1d | replay | 4 of 457 | 3.05, 3.04 | 1.00, 1.00 | 0.66, 0.66 | confirmed | not profitable enough | Calmar, minus holding | Calmar, minus holding | same |
| 12 | `031-01` uptrend-thursday-weekend-momentum | 1d | v28 replay | 4 of 465 | 2.87, 2.88 | 1.23, 1.22 | 1.29, 1.27 | confirmed | profitable enough | nothing | nothing | same |
| 13 | `011-01_weekend-rise-reverses-monday` weekend-fall-rebound-in-downtrend | 1d | replay | 8 of 465 | 6.02, 6.03 | 0.79, 0.83 | 0.53, 0.58 | confirmed | not profitable enough | Calmar, minus holding | Calmar, minus holding | same |
| 14 | `035-02_break-swings-above-continues_1d` break-swings-above-continues | 1d | replay | 4 of 465 | 2.57, 2.51 | 1.55, 1.56 | 1.39, 1.40 | confirmed | profitable enough | nothing | nothing | same |
| 15 | `031-03` xmr-next-day-fall-rebound | 1d | replay | 4 of 465 | 5.84, 5.93 | 0.46, 0.46 | 0.20, 0.20 | confirmed | not profitable enough | Calmar, minus holding | Calmar, minus holding | same |
| 16 | `019-03_upward-breakout-quiet-continuation` break-size-in-ranges | 4h |  | 185 of 465 | 3.63, 4.21 | 1.69, 1.54 | 2.15, 1.70 | confirmed | profitable enough | nothing | nothing | same |
| 17 | `018-05_hourly-plunge-loss-before-close` dip-depth-in-uptrend-rebounds | 1h |  | 176 of 464 | 4.17, 5.20 | 1.41, 1.33 | 1.19, 1.09 | confirmed | profitable enough | nothing | nothing | same |

**Measures that crossed their line**

| record | measure | then | now | line |
|---|---|---|---|---|
| `017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal_1h` | one window out | 0.0686 | -0.0910 | 0.0 |
| `028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h` | Sharpe | 0.4205 | -0.0356 | 0.0 |
| `028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h` | one window out | 0.2926 | -0.1951 | 0.0 |
| `016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h` | Calmar | 0.8788 | 0.6347 | 0.75 |
| `032-01.b1.b1.e2.d1.d3_aligned-continuation-inside-chop_1d` | Calmar | 0.7436 | 0.7720 | 0.75 |
| `032-01.b1.b1.e2.d1.d1_chop-continuation-with-monthly-lean_1d` | Calmar | 0.7436 | 0.7720 | 0.75 |

**Size of the changes, both directions**

| bar | measure | records | went up | went down | mean change | lowest | highest |
|---|---|---|---|---|---|---|---|
| 1d | Calmar | 11 | 6 | 5 | 0.0208 | -0.0228 | 0.1685 |
| 1d | one window out | 11 | 6 | 5 | 0.0084 | -0.0155 | 0.038 |
| 1d | Sharpe | 11 | 5 | 6 | 0.0107 | -0.0105 | 0.0447 |
| 1d | minus holding | 11 | 1 | 10 | -0.0192 | -0.0642 | 0.0288 |
| 1d | trades a day | 11 | 7 | 4 | 0.0001 | -0.0003 | 0.0007 |
| 1h, 4h | Calmar | 6 | 0 | 6 | -0.1994 | -0.4555 | -0.0685 |
| 1h, 4h | one window out | 6 | 0 | 6 | -0.1677 | -0.4877 | -0.0287 |
| 1h, 4h | Sharpe | 6 | 0 | 6 | -0.1661 | -0.4561 | -0.0547 |
| 1h, 4h | minus holding | 6 | 3 | 3 | -0.0421 | -0.3427 | 0.1461 |
| 1h, 4h | trades a day | 6 | 1 | 5 | -0.0092 | -0.0281 | 0.0057 |

## Why the short bars earn less and gain t once whole (6 records; made by `why_b.py`)
**(b) first: the added windows cost more.** They are mostly nine coins (ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE), for which the engine has no measure and takes its default: 23.2 bps a side, against 10 on the old windows. We measured about 13 on them (`spread/by_coin.csv`).
- **The two that trade every day** (`028-04`, `017-01`: about 0.6 to 0.9 of the money a coin-day): cost is nearly the whole story. Before costs the Sharpe does not fall (2.11 and 2.11; 0.85 and 0.92); with the nine at our cost, 0.34 and 0.18 after costs, for 0.42 and 0.17 on the old windows.
- **The four that trade seldom** (0.04 to 0.2 a coin-day): the fall is small (0.06 to 0.15 of Sharpe); our cost gives back a quarter to a half of it. The rest is (a), a smaller gain before costs on the nine (39 to 136 bps a dollar, for 53 to 161 on the old windows), each difference within its error.
- **(a) the year 2026** is weak on the old coins too: under 0 after costs for all four hourly ones. 2022 and 2025 are above 0 after costs on the old windows for three of six and four of six, on the nine for one and two.
- **(c) explains t.** Step 5 looks at the price after a bet, before any cost, one case a bet. With 1.6 times the coin-days, the same effect would multiply t by 1.26 to 1.29; it was multiplied by 1.13 to 1.25: more cases, each a little weaker. So t up and Sharpe down do not contradict: one has no cost in it.
- **What it changes for `016-03` (v28):** Calmar 0.63 whole, 0.73 with the nine at our cost, 0.70 with every coin at our cost: still under 0.75, by little.
- Limits: our cost is for an order of 250 USD, from 2022; before, the first year measured is used (a guess, probably too kind). The error of a difference of Sharpe is not computed.

## The 032-01 twins
Never held together: of the replay's 24 dates, one is held at 3 (steps 8, 10, 20), the other at 2 (17, 21), both at 0. No line of the rule failed: rule 4 (`combine.py`, `same_bet_graph`, `largest_set`) refuses two books that move together at 0.6 or more, and theirs is 1. Which of the two is taken is only its tie-break. Neither is in v28.

**The book**

| strategy | Sharpe after costs: old windows | whole | step 6 then, now | before costs: old | before costs, whole | whole, the nine at the old coins' cost | whole without the nine | whole, the nine at OUR cost | whole, all at OUR cost | Calmar: then, now | Calmar here: whole; nine at the old coins' cost; nine at OURS; all at OURS | OUR cost of the nine, bps | cost a dollar, old, bps | t then, now | coin-days, whole / old |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 0.17 | 0.01 | 0.17, 0.01 | 0.85 | 0.92 | 0.24 | 0.19 | 0.18 | 0.11 | 0.01, -0.06 | -0.06; 0.05; 0.02; -0.01 | 13.1 | 10.1 | 7.95, 9.21 | 1.63 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 0.42 | -0.04 | 0.42, -0.04 | 2.11 | 2.11 | 0.46 | 0.36 | 0.34 | 0.17 | 0.10, -0.02 | -0.02; 0.11; 0.07; 0.02 | 13.0 | 10.0 | 6.45, 7.96 | 1.59 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 1.92 | 1.86 | 1.92, 1.86 | 2.01 | 1.98 | 1.89 | 1.88 | 1.88 | 1.87 | 2.06, 1.85 | 1.85; 1.88; 1.88; 1.86 | 12.8 | 9.8 | 4.77, 5.64 | 1.67 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 0.95 | 0.84 | 0.95, 0.84 | 1.19 | 1.16 | 0.92 | 1.01 | 0.9 | 0.88 | 0.88, 0.63 | 0.63; 0.76; 0.73; 0.70 | 13.0 | 10.2 | 8.69, 9.85 | 1.62 |
| 019-03 b1_break-size-in-ranges_4h | 1.69 | 1.54 | 1.69, 1.54 | 1.84 | 1.74 | 1.59 | 1.64 | 1.58 | 1.56 | 2.15, 1.70 | 1.70; 1.84; 1.82; 1.82 | 13.0 | 10.2 | 3.63, 4.21 | 1.66 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 1.41 | 1.33 | 1.41, 1.33 | 1.49 | 1.43 | 1.36 | 1.42 | 1.35 | 1.34 | 1.19, 1.09 | 1.09; 1.13; 1.12; 1.10 | 12.8 | 9.9 | 4.17, 5.20 | 1.61 |

**Added windows apart from old ones**

| strategy | years | windows | coin-days | traded a coin-day | before costs, bps a dollar | costs | after | after, bps a coin-day |
|---|---|---|---|---|---|---|---|---|
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | all years | old | 34416 | 0.63 | +15.1 (4.4) | 10.1 | +5.0 (4.4) | 3.18 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | all years | added: nine | 18476 | 0.55 | +14.9 (6.1) | 23.2 | -8.3 (6.1) | -4.53 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | all years | added: 2026 | 2410 | 0.71 | -8.8 (11.1) | 12.0 | -20.8 (11.1) | -14.72 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | all years | added: rest | 723 | 0.21 | -2.3 (36.9) | 12.4 | -14.8 (36.9) | -3.13 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2022 | old | 4103 | 0.62 | +26.1 (14.0) | 10.6 | +15.6 (14.0) | 9.65 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2022 | added: nine | 2655 | 0.54 | +18.4 (18.1) | 23.2 | -4.8 (18.1) | -2.55 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2025 | old | 5792 | 0.59 | +26.9 (12.6) | 10.8 | +16.1 (12.6) | 9.52 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2025 | added: nine | 3258 | 0.51 | +27.2 (17.2) | 23.2 | +4.0 (17.2) | 2.04 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2026 | old | 1446 | 0.75 | -8.0 (12.2) | 8.9 | -16.9 (12.2) | -12.69 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2026 | added: nine | 2169 | 0.66 | -7.7 (11.8) | 23.2 | -30.9 (11.8) | -20.32 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2026 | added: 2026 | 2410 | 0.71 | -8.8 (11.1) | 12.0 | -20.8 (11.1) | -14.72 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2016-21 | old | 13045 | 0.54 | +14.2 (7.5) | 9.1 | +5.1 (7.5) | 2.79 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2016-21 | added: nine | 4110 | 0.44 | +36.2 (13.6) | 23.2 | +13.0 (13.6) | 5.72 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2016-21 | added: rest | 723 | 0.21 | -2.3 (36.9) | 12.4 | -14.8 (36.9) | -3.13 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2023-24 | old | 10030 | 0.75 | +10.3 (7.1) | 10.7 | -0.4 (7.1) | -0.33 |
| 017-01 d1_post-midnight-settlement-shock-reversal_1h | 2023-24 | added: nine | 6284 | 0.61 | +6.7 (10.1) | 23.2 | -16.5 (10.1) | -10.02 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | all years | old | 35139 | 0.87 | +10.0 (1.7) | 10.0 | -0.0 (1.7) | -0.03 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | all years | added: nine | 18476 | 0.67 | +9.1 (2.6) | 23.2 | -14.1 (2.6) | -9.43 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | all years | added: 2026 | 2410 | 1.06 | +2.3 (5.0) | 12.2 | -9.9 (5.0) | -10.51 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2022 | old | 4103 | 0.66 | +4.6 (5.1) | 10.6 | -6.0 (5.1) | -3.95 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2022 | added: nine | 2655 | 0.49 | -11.2 (7.1) | 23.2 | -34.4 (7.1) | -16.97 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2025 | old | 5792 | 0.86 | +0.9 (4.9) | 10.8 | -9.9 (4.9) | -8.52 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2025 | added: nine | 3258 | 0.63 | -5.1 (7.1) | 23.2 | -28.3 (7.1) | -17.8 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2026 | old | 1446 | 1.2 | +6.9 (4.7) | 9.0 | -2.1 (4.7) | -2.57 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2026 | added: nine | 2169 | 0.82 | +0.9 (6.2) | 23.2 | -22.3 (6.2) | -18.32 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2026 | added: 2026 | 2410 | 1.06 | +2.3 (5.0) | 12.2 | -9.9 (5.0) | -10.51 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2016-21 | old | 13768 | 0.75 | +15.7 (3.1) | 9.0 | +6.7 (3.1) | 5.03 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2016-21 | added: nine | 4110 | 0.58 | +21.9 (5.9) | 23.2 | -1.3 (5.9) | -0.78 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2023-24 | old | 10030 | 1.09 | +10.6 (2.6) | 10.7 | -0.1 (2.5) | -0.11 |
| 028-04 b1_quiet-dip-in-uptrend-recovers_1h | 2023-24 | added: nine | 6284 | 0.77 | +17.4 (4.1) | 23.2 | -5.8 (4.1) | -4.49 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | all years | old | 33693 | 0.05 | +160.8 (25.5) | 9.8 | +151.0 (25.5) | 7.9 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | all years | added: nine | 18476 | 0.04 | +135.9 (37.2) | 23.2 | +112.7 (37.2) | 3.96 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | all years | added: 2026 | 3856 | 0.06 | +93.5 (87.4) | 10.9 | +82.5 (87.4) | 4.81 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | all years | added: rest | 120 | 0.02 | +382.4 (452.0) | 11.4 | +371.0 (452.0) | 6.85 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2022 | old | 4103 | 0.03 | +69.0 (73.9) | 11.1 | +57.9 (73.9) | 1.75 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2022 | added: nine | 2655 | 0.02 | +81.3 (88.9) | 23.2 | +58.1 (88.9) | 1.1 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2025 | old | 5792 | 0.04 | +73.3 (62.2) | 10.5 | +62.8 (62.2) | 2.49 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2025 | added: nine | 3258 | 0.02 | +46.0 (90.3) | 23.2 | +22.8 (90.3) | 0.54 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2026 | added: nine | 2169 | 0.04 | -2.9 (100.0) | 23.2 | -26.1 (100.0) | -1.02 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2026 | added: 2026 | 3856 | 0.06 | +93.5 (87.4) | 10.9 | +82.5 (87.4) | 4.81 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2016-21 | old | 13768 | 0.05 | +243.1 (45.7) | 8.8 | +234.2 (45.7) | 12.23 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2016-21 | added: nine | 4110 | 0.03 | +169.3 (73.7) | 23.2 | +146.1 (73.7) | 5.01 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2016-21 | added: rest | 120 | 0.02 | +382.4 (452.0) | 11.4 | +371.0 (452.0) | 6.85 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2023-24 | old | 10030 | 0.07 | +120.6 (36.7) | 10.3 | +110.3 (36.7) | 7.59 |
| 019-03 b1_large-breakouts-in-rising-coins_4h | 2023-24 | added: nine | 6284 | 0.05 | +192.7 (61.7) | 23.2 | +169.5 (61.7) | 7.97 |
| 016-03 d2_volatile-evening-fall-rebound_1h | all years | old | 34294 | 0.15 | +53.4 (12.1) | 10.2 | +43.2 (12.1) | 6.28 |
| 016-03 d2_volatile-evening-fall-rebound_1h | all years | added: nine | 18354 | 0.13 | +38.9 (17.5) | 23.2 | +15.7 (17.5) | 1.98 |
| 016-03 d2_volatile-evening-fall-rebound_1h | all years | added: 2026 | 2410 | 0.19 | -14.0 (37.6) | 12.1 | -26.1 (37.6) | -4.91 |
| 016-03 d2_volatile-evening-fall-rebound_1h | all years | added: rest | 482 | 0.03 | +124.5 (90.2) | 9.8 | +114.7 (90.2) | 3.37 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2022 | old | 4103 | 0.12 | +29.9 (59.7) | 10.7 | +19.2 (59.7) | 2.35 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2022 | added: nine | 2655 | 0.1 | -13.9 (78.5) | 23.2 | -37.1 (78.5) | -3.85 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2025 | old | 5792 | 0.14 | +46.4 (36.5) | 10.6 | +35.8 (36.5) | 5.13 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2025 | added: nine | 3258 | 0.11 | -18.0 (57.8) | 23.2 | -41.2 (57.8) | -4.64 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2026 | old | 1446 | 0.18 | -16.6 (49.2) | 9.1 | -25.7 (49.2) | -4.63 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2026 | added: nine | 2169 | 0.19 | +1.1 (33.8) | 23.2 | -22.1 (33.8) | -4.21 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2026 | added: 2026 | 2410 | 0.19 | -14.0 (37.6) | 12.1 | -26.1 (37.6) | -4.91 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2016-21 | old | 12923 | 0.12 | +57.0 (19.1) | 9.3 | +47.7 (19.1) | 5.73 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2016-21 | added: nine | 3988 | 0.09 | +84.1 (35.2) | 23.2 | +60.9 (35.2) | 5.56 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2016-21 | added: rest | 482 | 0.03 | +124.5 (90.2) | 9.8 | +114.7 (90.2) | 3.37 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2023-24 | old | 10030 | 0.18 | +69.9 (14.9) | 10.7 | +59.2 (14.9) | 10.84 |
| 016-03 d2_volatile-evening-fall-rebound_1h | 2023-24 | added: nine | 6284 | 0.14 | +77.3 (21.2) | 23.2 | +54.1 (21.2) | 7.74 |
| 019-03 b1_break-size-in-ranges_4h | all years | old | 33813 | 0.17 | +91.8 (18.5) | 10.2 | +81.6 (18.4) | 13.83 |
| 019-03 b1_break-size-in-ranges_4h | all years | added: nine | 18476 | 0.14 | +58.1 (26.9) | 23.2 | +34.9 (26.9) | 4.98 |
| 019-03 b1_break-size-in-ranges_4h | all years | added: 2026 | 3856 | 0.2 | +43.6 (55.7) | 10.8 | +32.7 (55.7) | 6.42 |
| 019-03 b1_break-size-in-ranges_4h | 2022 | old | 4103 | 0.14 | -16.2 (46.8) | 11.1 | -27.3 (46.8) | -3.88 |
| 019-03 b1_break-size-in-ranges_4h | 2022 | added: nine | 2655 | 0.11 | -78.4 (66.8) | 23.2 | -101.6 (66.8) | -11.43 |
| 019-03 b1_break-size-in-ranges_4h | 2025 | old | 5792 | 0.16 | +5.6 (48.0) | 10.8 | -5.2 (48.0) | -0.86 |
| 019-03 b1_break-size-in-ranges_4h | 2025 | added: nine | 3258 | 0.14 | -57.1 (65.6) | 23.2 | -80.3 (65.6) | -11.51 |
| 019-03 b1_break-size-in-ranges_4h | 2026 | added: nine | 2169 | 0.16 | +20.0 (74.8) | 23.2 | -3.2 (74.8) | -0.52 |
| 019-03 b1_break-size-in-ranges_4h | 2026 | added: 2026 | 3856 | 0.2 | +43.6 (55.7) | 10.8 | +32.7 (55.7) | 6.42 |
| 019-03 b1_break-size-in-ranges_4h | 2016-21 | old | 13888 | 0.15 | +164.0 (32.9) | 9.2 | +154.8 (32.9) | 22.86 |
| 019-03 b1_break-size-in-ranges_4h | 2016-21 | added: nine | 4110 | 0.12 | +140.9 (54.6) | 23.2 | +117.7 (54.6) | 13.84 |
| 019-03 b1_break-size-in-ranges_4h | 2023-24 | old | 10030 | 0.21 | +90.4 (28.9) | 10.7 | +79.7 (28.9) | 17.04 |
| 019-03 b1_break-size-in-ranges_4h | 2023-24 | added: nine | 6284 | 0.16 | +124.1 (46.7) | 23.2 | +100.9 (46.7) | 16.55 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | all years | old | 34778 | 0.08 | +156.7 (38.4) | 9.9 | +146.8 (38.4) | 12.06 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | all years | added: nine | 18476 | 0.06 | +98.4 (54.4) | 23.2 | +75.2 (54.4) | 4.87 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | all years | added: 2026 | 2410 | 0.09 | -5.5 (94.3) | 12.0 | -17.5 (94.3) | -1.62 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | all years | added: rest | 361 | 0.01 | +813.5 (460.2) | 11.4 | +802.1 (460.2) | 11.4 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2022 | old | 4103 | 0.06 | -127.1 (162.5) | 10.6 | -137.7 (162.5) | -8.11 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2022 | added: nine | 2655 | 0.04 | -278.8 (213.2) | 23.2 | -302.0 (213.2) | -12.89 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2025 | old | 5792 | 0.08 | +47.8 (92.0) | 10.6 | +37.2 (92.0) | 2.96 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2025 | added: nine | 3258 | 0.06 | -13.0 (112.4) | 23.2 | -36.2 (112.4) | -2.32 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2026 | old | 1446 | 0.11 | -3.4 (84.4) | 8.8 | -12.2 (84.4) | -1.34 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2026 | added: nine | 2169 | 0.08 | -168.0 (117.1) | 23.2 | -191.2 (117.1) | -14.39 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2026 | added: 2026 | 2410 | 0.09 | -5.5 (94.3) | 12.0 | -17.5 (94.3) | -1.62 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2016-21 | old | 13407 | 0.07 | +272.0 (67.0) | 9.0 | +263.0 (67.0) | 19.02 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2016-21 | added: nine | 4110 | 0.05 | +301.8 (125.1) | 23.2 | +278.6 (125.1) | 14.62 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2016-21 | added: rest | 361 | 0.01 | +813.5 (460.2) | 11.4 | +802.1 (460.2) | 11.4 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2023-24 | old | 10030 | 0.1 | +188.2 (64.3) | 10.6 | +177.7 (64.2) | 18.19 |
| 018-05 e1_dip-depth-in-uptrend-rebounds_1h | 2023-24 | added: nine | 6284 | 0.08 | +231.2 (91.6) | 23.2 | +208.0 (91.6) | 16.36 |

**The twins in the replay**: dates 24; `d3_aligned-continuation-inside-chop_1d` held at [17, 21], `d1_chop-continuation-with-monthly-lean_1d` at [8, 10, 20]; both at once: 0
