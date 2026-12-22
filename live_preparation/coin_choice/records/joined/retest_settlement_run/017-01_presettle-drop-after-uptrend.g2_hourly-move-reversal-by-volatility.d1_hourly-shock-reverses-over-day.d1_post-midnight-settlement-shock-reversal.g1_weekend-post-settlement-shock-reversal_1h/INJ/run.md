# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 42 | 0.004502 | 7.431 |
| w20 | 34 | 0.037044 | 7.03 |
| w21 | 36 | -0.019998 | -0.051 |
| w22 | 47 | -0.006566 | 3.048 |
| w23 | 35 | 0.009544 | -6.342 |
| w24 | 46 | 0.001686 | -7.018 |
| w25 | 62 | 0.009022 | 9.537 |
| w26 | 63 | 0.003651 | 4.586 |
| w27 | 55 | 0.027852 | 6.179 |
| w28 | 54 | 0.032247 | 11.724 |
| w29 | 62 | -0.005128 | 8.014 |
| w30 | 52 | -0.011298 | 13.079 |
| w31 | 55 | 0.020599 | -9.911 |
| w32 | 57 | 0.022925 | 12.136 |

