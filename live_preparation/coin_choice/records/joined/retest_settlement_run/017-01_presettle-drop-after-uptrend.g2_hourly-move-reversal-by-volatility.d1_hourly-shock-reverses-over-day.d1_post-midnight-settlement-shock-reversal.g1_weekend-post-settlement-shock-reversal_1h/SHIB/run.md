# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 62 | -0.009997 | -6.945 |
| w21 | 59 | 0.031755 | 4.74 |
| w22 | 67 | 0.003209 | 17.846 |
| w23 | 40 | -0.000851 | -8.385 |
| w24 | 46 | -0.011865 | -9.384 |
| w25 | 43 | 0.01484 | -12.823 |
| w26 | 58 | 0.017963 | -13.787 |
| w27 | 64 | -0.020682 | -15.05 |
| w28 | 54 | 0.003824 | 36.145 |
| w29 | 67 | 0.000129 | 2.933 |
| w30 | 72 | -0.00079 | -0.173 |
| w31 | 74 | 0.004797 | -26.059 |
| w32 | 59 | -0.010354 | -5.223 |

