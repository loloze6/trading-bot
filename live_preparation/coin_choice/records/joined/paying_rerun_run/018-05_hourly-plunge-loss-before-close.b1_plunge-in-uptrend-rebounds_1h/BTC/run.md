# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 48 | 0.01512 | 7.976 |
| w2 | 61 | 0.015716 | 27.891 |
| w3 | 88 | 0.012479 | 71.385 |
| w4 | 43 | -0.04703 | -11.215 |
| w5 | 68 | 0.029161 | 62.754 |
| w6 | 70 | 0.029289 | 25.987 |
| w7 | 26 | 0.017421 | -9.63 |
| w8 | 34 | 0.009774 | -15.31 |
| w9 | 23 | -0.02395 | -37.229 |
| w10 | 66 | -0.013716 | 19.939 |
| w11 | 77 | -0.010869 | 39.186 |
| w12 | 26 | 0.017687 | -12.092 |
| w13 | 61 | -0.007609 | 0.995 |
| w14 | 77 | 0.015904 | 20.277 |
| w15 | 86 | -0.005164 | 73.783 |
| w16 | 88 | 0.018545 | 21.005 |
| w17 | 30 | 0.0173 | 15.833 |
| w18 | 44 | -0.013503 | -5.672 |
| w19 | 44 | -0.007259 | -14.381 |
| w20 | 31 | 0.015938 | -17.912 |
| w21 | 41 | -0.022927 | -27.761 |
| w22 | 81 | 0.003996 | 64.315 |
| w23 | 34 | 0.010595 | -5.465 |
| w24 | 90 | 0.03863 | 44.773 |
| w25 | 50 | 0.01031 | 11.259 |
| w26 | 44 | -0.017836 | -30.48 |
| w27 | 94 | 0.024614 | 37.472 |
| w28 | 41 | 0.030207 | 7.048 |
| w29 | 79 | 0.033272 | 14.441 |
| w30 | 32 | -0.030904 | -18.832 |
| w31 | 58 | -0.017948 | -14.323 |
| w32 | 50 | 0.003045 | -4.236 |

