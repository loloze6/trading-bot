# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | 0.001798 | 8.023 |
| w2 | 11 | -0.031484 | -0.256 |
| w3 | 5 | -0.090192 | 1.545 |
| w4 | 21 | 0.075287 | 14.323 |
| w5 | 35 | -0.004769 | 25.453 |
| w6 | 24 | 0.062898 | 75.467 |
| w7 | 5 | -0.034287 | -6.049 |
| w8 | 5 | 0.001855 | -2.207 |
| w9 | 10 | 0.005452 | -11.729 |
| w10 | 35 | 0.049295 | 28.465 |
| w11 | 18 | 0.038248 | -3.632 |
| w12 | 8 | 0.060889 | 1.22 |
| w13 | 31 | 0.014821 | 11.146 |
| w14 | 26 | -0.133629 | 13.294 |
| w15 | 29 | -0.007108 | 56.425 |
| w16 | 34 | 0.001312 | 3.83 |
| w17 | 19 | -0.031235 | -2.397 |
| w18 | 19 | 0.058922 | 6.303 |
| w19 | 14 | 0.030995 | 2.722 |
| w20 | 13 | -0.025166 | -0.436 |
| w21 | 18 | -0.067332 | 7.367 |
| w22 | 27 | 0.014955 | 0.775 |
| w23 | 14 | -0.028964 | 8.945 |
| w24 | 27 | 0.005322 | -6.653 |
| w25 | 23 | 0.052073 | 18.672 |
| w26 | 10 | 0.011284 | -8.105 |
| w27 | 38 | -0.03084 | 4.117 |
| w28 | 13 | 0.052328 | -3.757 |
| w29 | 26 | 0.008022 | 10.112 |
| w30 | 8 | 0.081541 | -23.935 |
| w31 | 6 | -0.07835 | -2.651 |
| w32 | 18 | 0.070652 | 5.136 |

