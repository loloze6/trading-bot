# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.010778 | 0.0 |
| w2 | 15 | -0.010124 | 1.41 |
| w3 | 2 | 0.113948 | -0.578 |
| w4 | 20 | 0.017461 | 4.404 |
| w5 | 51 | -0.026055 | 1.645 |
| w6 | 58 | -0.031547 | -13.357 |
| w7 | 27 | -0.009066 | -8.546 |
| w8 | 55 | 0.005363 | 14.455 |
| w9 | 63 | -0.001149 | 5.525 |
| w10 | 53 | -0.009394 | -4.887 |
| w11 | 62 | 0.01899 | 3.548 |
| w12 | 62 | -0.055697 | -3.853 |
| w13 | 59 | 0.002822 | -1.522 |
| w14 | 67 | 0.01058 | -1.71 |
| w15 | 57 | 0.014733 | -0.585 |
| w16 | 64 | 0.014061 | 8.27 |
| w17 | 64 | -0.000517 | 41.559 |
| w18 | 65 | 0.011751 | -16.693 |
| w19 | 63 | 0.012898 | 4.472 |
| w20 | 49 | 0.015393 | 10.716 |
| w21 | 64 | 0.016123 | -0.519 |
| w22 | 59 | -0.025716 | 18.277 |
| w23 | 60 | 0.038751 | -11.653 |
| w24 | 64 | -0.007053 | -11.992 |
| w25 | 57 | 0.000429 | -32.759 |
| w26 | 65 | 0.006195 | -8.081 |
| w27 | 59 | -0.019444 | 13.967 |
| w28 | 55 | 0.000721 | 11.6 |
| w29 | 61 | 0.00657 | 6.974 |
| w30 | 51 | -0.011697 | 10.29 |
| w31 | 61 | 0.031963 | 1.511 |
| w32 | 54 | 0.005995 | 4.741 |

