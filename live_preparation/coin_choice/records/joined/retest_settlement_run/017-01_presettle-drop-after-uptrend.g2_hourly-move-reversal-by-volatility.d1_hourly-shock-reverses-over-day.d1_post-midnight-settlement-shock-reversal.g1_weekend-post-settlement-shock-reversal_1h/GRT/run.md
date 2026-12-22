# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 58 | 0.00352 | 16.818 |
| w18 | 50 | -0.00885 | -12.69 |
| w19 | 55 | 0.020363 | 19.923 |
| w20 | 49 | 0.009856 | -7.006 |
| w21 | 28 | 0.007336 | -5.355 |
| w22 | 53 | -0.017405 | 19.781 |
| w23 | 22 | -0.015537 | -22.241 |
| w24 | 39 | -0.021959 | -18.956 |
| w25 | 57 | -0.00747 | -18.423 |
| w26 | 48 | -0.006007 | 1.045 |
| w27 | 53 | -0.023034 | -13.935 |
| w28 | 46 | 0.024546 | 3.67 |
| w29 | 38 | -0.016127 | 0.37 |
| w30 | 42 | 0.001585 | -1.342 |
| w31 | 53 | 0.000626 | -16.741 |
| w32 | 56 | 0.013047 | -8.603 |

