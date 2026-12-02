# Leave-one-out picture: results (runs/COMBINATION_PICTURE_LEAVE_ONE_OUT_RUN.md)

Proof: v7 rebuilt in memory by `update.select` equals its stored weights: True.

Usefulness = the portfolio's yearly return at a 20 % worst fall with the strategy minus without it (points).
Better with = windows of 32 where the portfolio's return at equal risk is larger with it (in brackets: by the window's Sharpe).
Verdict by the bar fixed before: helps 22 or more, hurts 10 or fewer, neutral between.
Weak = change in the count of weak windows (with minus without); falling = change in the mean return at equal risk over the 14 falling-market windows (points).

## v7: 19 strategies of 122 candidates; Sharpe 2.068, worst fall 7.2%, yearly at a 20 % fall +60.8%, weak windows 7 (w12 w18 w21 w28 w30 w31 w32), mean falling-window return at equal risk +3.64%

### Alone (common record) and (a) removed alone

| Strategy | Weight | Regime named | Side | Step 5 | Step 6 | Sharpe | Calmar | Usefulness (a) | Sharpe change | Worst fall change | Better with (a) | Verdict (a) | Weak | Falling |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| replay_night9_fallcalmwide 077-01 choppy-agitated-wide-low-close-rebound_1d | 0.333 | choppy agitated | long | inconclusive | profitable enough | 1.08 | 0.76 | +0.3 | +0.021 | +0.14 | 13 (15) | **neutral** | +0 | +0.09 |
| night9_fallcalmfade 074-01 run-break-fade-steep-slide_1d | 0.167 | none | short | confirmed | not profitable enough | 0.42 | 0.15 | -4.5 | +0.030 | +0.61 | 9 (14) | **hurts** | -2 | +1.23 |
| retest_weekend 026-04 thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h | 0.167 | none | short | confirmed | not profitable enough | 0.46 | 0.40 | +1.3 | +0.027 | -0.04 | 18 (15) | **neutral** | -1 | +0.41 |
| replay_night8_choppycalm 058-02 agitated-falling-selloffs-rebound_1d | 0.111 | falling agitated | long | no effect | not profitable enough | 0.28 | 0.10 | -2.0 | +0.003 | +0.23 | 7 (14) | **hurts** | +0 | -0.05 |
| night6_yearlow 031-01 volatile-down-day-next-day-rebound_1d | 0.100 | none | long | confirmed | not profitable enough | 0.78 | 0.58 | -0.7 | -0.013 | +0.30 | 12 (19) | **neutral** | +0 | +0.30 |
| replay_night9_chopmonth 067-02 calm-choppy-month-rise-continues_1d | 0.083 | choppy calm | both | confirmed | profitable enough | 1.05 | 1.63 | -2.4 | -0.002 | +0.39 | 9 (12) | **hurts** | +0 | -0.14 |
| brief_absorption 030-03 heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d | 0.077 | none | long | confirmed | not profitable enough | 0.85 | 0.79 | +3.8 | +0.007 | -0.19 | 26 (20) | **helps** | +0 | +0.49 |
| night11_riserun 092-01 long-run-pause-continues_4h | 0.077 | none | long | confirmed | profitable enough | 1.45 | 1.21 | +6.4 | +0.036 | -0.17 | 29 (18) | **helps** | -1 | +0.30 |
| night4_volumehour 028-04 low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h | 0.077 | none | long | confirmed | not profitable enough | 0.49 | 0.12 | -5.4 | -0.062 | +0.73 | 4 (7) | **hurts** | +0 | -1.24 |
| night6_indecision 031-02 width-graded-flat-uprun-day_1d | 0.077 | none | long | inconclusive | profitable enough | 1.13 | 0.92 | +0.9 | +0.008 | +0.23 | 18 (15) | **neutral** | +1 | -0.24 |
| night6_yearlow 031-01 thursday-rise-into-weekend_1d | 0.077 | none | long | confirmed | profitable enough | 1.25 | 1.01 | +0.5 | +0.030 | +0.53 | 16 (17) | **neutral** | +0 | +0.15 |
| night6_yearlow 031-01 weekly-gains-carry-into-saturday_1d | 0.077 | none | long | confirmed | not profitable enough | 0.74 | 0.55 | +3.3 | +0.003 | -0.12 | 21 (20) | **neutral** | +0 | +0.05 |
| night7c_chopreversal 032-01 calm-chop-continuation-lean_1d | 0.077 | none | both | confirmed | profitable enough | 1.09 | 0.84 | +7.1 | +0.032 | +0.27 | 22 (17) | **helps** | -1 | +0.95 |
| paying_rerun 001-01 rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d | 0.077 | none | long | confirmed | profitable enough | 1.72 | 1.87 | +4.1 | +0.082 | +1.31 | 15 (10) | **neutral** | +1 | -1.97 |
| paying_rerun 005-02 bullish-rsi-divergence-rebound.g1_volatile-day-move-reversal.g2_volatile-reversal-completes-quickly_1d | 0.077 | none | both | inconclusive | not profitable enough | 0.25 | 0.08 | -4.0 | -0.023 | +0.47 | 12 (21) | **neutral** | +0 | +0.44 |
| paying_rerun 018-05 hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h | 0.077 | none | long | confirmed | profitable enough | 1.28 | 1.14 | +2.1 | +0.010 | +0.70 | 14 (14) | **neutral** | +1 | -1.41 |
| retest_monday 011-01 weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d | 0.077 | none | both | confirmed | not profitable enough | 0.38 | 0.10 | -0.0 | +0.020 | +0.16 | 22 (22) | **helps** | +1 | +0.43 |
| retest_monday 011-01 weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d | 0.077 | none | long | confirmed | profitable enough | 0.97 | 0.87 | +0.8 | +0.031 | +0.14 | 19 (21) | **neutral** | -1 | +0.17 |
| retest_weekend 026-03 weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h | 0.077 | none | both | confirmed | not profitable enough | 1.03 | 0.70 | +2.0 | +0.025 | -0.03 | 27 (24) | **helps** | -1 | +0.29 |

### (b) removed and the rules rerun

| Strategy | Usefulness (b) | Better with (b) | Verdict (b) | Entered in its place | Left besides it | Others reweighted |
|---|---|---|---|---|---|---|
| replay_night9_fallcalmwide 077-01 choppy-agitated-wide-low-close-rebound_1d | -4.6 | 6 | hurts | replay_night9_fallcalmwide 077-01 choppy-agitated-width-graded-rebound_1d | - | 17 |
| night9_fallcalmfade 074-01 run-break-fade-steep-slide_1d | -5.7 | 9 | hurts | replay_night9_fallcalmfade 070-01 deep-calm-decline-relief-fade_1d | - | 17 |
| retest_weekend 026-04 thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h | +2.7 | 26 | helps | - | - | 17 |
| replay_night8_choppycalm 058-02 agitated-falling-selloffs-rebound_1d | +1.0 | 27 | helps | replay_night7_steadydecline 041-03 agitated-fall-drop-vs-range-rebound_1d | - | 17 |
| night6_yearlow 031-01 volatile-down-day-next-day-rebound_1d | +12.3 | 31 | helps | night6_longreversal 031-03 xmr-rebound-after-volatility-scaled-falls_1d | replay_night8_choppycalm 058-02 agitated-falling-selloffs-rebound_1d | 17 |
| replay_night9_chopmonth 067-02 calm-choppy-month-rise-continues_1d | -2.4 | 9 | hurts | - | - | 17 |
| brief_absorption 030-03 heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d | +6.9 | 24 | helps | brief_absorption 030-03 heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.g1_heavy-volume-selloff-next-day-rebound_1d; night6_indecision 031-01 rebound-grows-with-volatility_1d; night7_steadydecline 034-01 wide-range-low-close-rebound_1d | night6_yearlow 031-01 volatile-down-day-next-day-rebound_1d; replay_night8_choppycalm 058-02 agitated-falling-selloffs-rebound_1d | 16 |
| night11_riserun 092-01 long-run-pause-continues_4h | +6.0 | 26 | helps | - | - | 18 |
| night4_volumehour 028-04 low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h | -4.9 | 4 | hurts | - | - | 18 |
| night6_indecision 031-02 width-graded-flat-uprun-day_1d | +0.6 | 17 | neutral | - | - | 18 |
| night6_yearlow 031-01 thursday-rise-into-weekend_1d | -1.5 | 11 | neutral | night6_yearlow 031-01 uptrend-thursday-weekend-momentum_1d | - | 17 |
| night6_yearlow 031-01 weekly-gains-carry-into-saturday_1d | +0.4 | 15 | neutral | night6_yearlow 031-01 midweek-gain-lifts-saturday_1d | - | 17 |
| night7c_chopreversal 032-01 calm-chop-continuation-lean_1d | +8.2 | 22 | helps | - | - | 17 |
| paying_rerun 001-01 rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d | -2.6 | 9 | hurts | paying_rerun 001-01 rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-uptrend-continuation_1d | - | 17 |
| paying_rerun 005-02 bullish-rsi-divergence-rebound.g1_volatile-day-move-reversal.g2_volatile-reversal-completes-quickly_1d | -3.5 | 12 | neutral | - | - | 17 |
| paying_rerun 018-05 hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h | +4.4 | 20 | neutral | night6_streak 031-02 sharp-fall-rebounds-in-turbulence_1d; night7_steadydecline 034-01 wide-range-low-close-rebound_1d | night6_yearlow 031-01 volatile-down-day-next-day-rebound_1d; replay_night8_choppycalm 058-02 agitated-falling-selloffs-rebound_1d | 16 |
| retest_monday 011-01 weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d | +0.2 | 21 | neutral | - | - | 17 |
| retest_monday 011-01 weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d | +0.4 | 17 | neutral | - | - | 18 |
| retest_weekend 026-03 weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h | -0.1 | 18 | neutral | retest_weekend 026-04 thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d1_heavy-weekend-extends-week_1h | - | 18 |

### Alone x together (a)

| | helps | neutral | hurts |
|---|---|---|---|
| paying alone | 2 | 4 | 1 |
| not paying alone | 3 | 6 | 3 |

Rank correlation of usefulness (a) with the strategy's own sharpe: +0.63 (19 strategies)

Rank correlation of usefulness (a) with the strategy's own calmar: +0.56 (19 strategies)

(a) and (b) of opposite sign: 7 of 19.

## strict: 9 strategies of 84 candidates; Sharpe 2.089, worst fall 8.6%, yearly at a 20 % fall +73.5%, weak windows 9 (w8 w9 w12 w18 w19 w20 w26 w28 w30), mean falling-window return at equal risk +1.48%

### Alone (common record) and (a) removed alone

| Strategy | Weight | Regime named | Side | Step 5 | Step 6 | Sharpe | Calmar | Usefulness (a) | Sharpe change | Worst fall change | Better with (a) | Verdict (a) | Weak | Falling |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| replay_night9_fallcalmwide 077-01 choppy-agitated-width-graded-rebound_1d | 0.500 | choppy agitated | long | confirmed | profitable enough | 1.48 | 1.40 | +4.6 | +0.045 | -0.12 | 25 (18) | **helps** | +0 | +0.46 |
| paying_rerun 001-01 rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d | 0.143 | none | long | confirmed | profitable enough | 1.72 | 1.87 | +4.3 | +0.013 | +2.26 | 14 (9) | **neutral** | -1 | -2.49 |
| paying_rerun 018-05 hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h | 0.143 | none | long | confirmed | profitable enough | 1.28 | 1.14 | -2.9 | +0.009 | +1.70 | 12 (13) | **neutral** | +2 | -1.98 |
| retest_monday 011-01 weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d | 0.143 | none | long | confirmed | profitable enough | 0.97 | 0.87 | +2.6 | +0.051 | +0.10 | 22 (21) | **helps** | +0 | +0.35 |
| night6_yearlow 031-01 thursday-rise-into-weekend_1d | 0.143 | none | long | confirmed | profitable enough | 1.25 | 1.01 | +3.2 | +0.037 | +0.64 | 17 (16) | **neutral** | -1 | +0.55 |
| night6_indecision 031-01 rebound-grows-with-volatility_1d | 0.143 | none | long | confirmed | profitable enough | 1.09 | 1.04 | +9.3 | +0.072 | -0.45 | 23 (25) | **helps** | -1 | +0.85 |
| night7c_chopreversal 032-01 calm-chop-continuation-lean_1d | 0.143 | none | both | confirmed | profitable enough | 1.09 | 0.84 | +6.0 | +0.003 | +0.92 | 22 (15) | **helps** | -2 | +1.58 |
| night11_riserun 092-01 long-run-pause-continues_4h | 0.143 | none | long | confirmed | profitable enough | 1.45 | 1.21 | +4.4 | +0.040 | +0.44 | 20 (17) | **neutral** | +1 | +0.28 |
| replay_night9_chopmonth 067-02 calm-choppy-month-rise-continues_1d | 0.143 | choppy calm | both | confirmed | profitable enough | 1.05 | 1.63 | +0.1 | -0.012 | +0.22 | 15 (12) | **neutral** | +0 | +0.07 |

### (b) removed and the rules rerun

| Strategy | Usefulness (b) | Better with (b) | Verdict (b) | Entered in its place | Left besides it | Others reweighted |
|---|---|---|---|---|---|---|
| replay_night9_fallcalmwide 077-01 choppy-agitated-width-graded-rebound_1d | +4.6 | 25 | helps | - | - | 0 |
| paying_rerun 001-01 rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d | -5.3 | 10 | hurts | paying_rerun 001-01 rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-uptrend-continuation_1d | - | 0 |
| paying_rerun 018-05 hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h | -2.3 | 12 | neutral | - | - | 7 |
| retest_monday 011-01 weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d | -0.7 | 13 | neutral | - | - | 8 |
| night6_yearlow 031-01 thursday-rise-into-weekend_1d | -5.8 | 11 | neutral | night6_yearlow 031-01 uptrend-thursday-weekend-momentum_1d | - | 0 |
| night6_indecision 031-01 rebound-grows-with-volatility_1d | +9.9 | 24 | helps | - | - | 7 |
| night7c_chopreversal 032-01 calm-chop-continuation-lean_1d | +6.0 | 22 | helps | - | - | 0 |
| night11_riserun 092-01 long-run-pause-continues_4h | +5.1 | 22 | helps | - | - | 7 |
| replay_night9_chopmonth 067-02 calm-choppy-month-rise-continues_1d | +0.1 | 15 | neutral | - | - | 0 |

### Alone x together (a)

| | helps | neutral | hurts |
|---|---|---|---|
| paying alone | 4 | 5 | 0 |
| not paying alone | 0 | 0 | 0 |

Rank correlation of usefulness (a) with the strategy's own sharpe: +0.18 (9 strategies)

Rank correlation of usefulness (a) with the strategy's own calmar: -0.20 (9 strategies)

(a) and (b) of opposite sign: 3 of 9.

