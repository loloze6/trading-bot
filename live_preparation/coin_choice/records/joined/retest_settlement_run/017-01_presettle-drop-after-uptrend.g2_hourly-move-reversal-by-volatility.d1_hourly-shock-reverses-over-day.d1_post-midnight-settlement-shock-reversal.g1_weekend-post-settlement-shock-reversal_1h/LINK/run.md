# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 46 | 0.011602 | -0.262 |
| w14 | 60 | -0.000616 | -7.784 |
| w15 | 64 | -0.007911 | 1.652 |
| w16 | 55 | 0.012425 | 17.041 |
| w17 | 64 | 0.006698 | 41.886 |
| w18 | 57 | 0.021706 | -13.513 |
| w19 | 61 | 0.026724 | 1.174 |
| w20 | 58 | 0.017551 | 12.926 |
| w21 | 60 | -0.00192 | -7.617 |
| w22 | 66 | -0.011886 | 6.96 |
| w23 | 58 | 0.008351 | -22.195 |
| w24 | 62 | 0.024414 | -12.045 |
| w25 | 60 | 0.053289 | 7.516 |
| w26 | 61 | 0.006693 | -0.89 |
| w27 | 60 | 0.038843 | 10.773 |
| w28 | 53 | 0.037907 | 21.284 |
| w29 | 62 | -0.01334 | -0.847 |
| w30 | 51 | 0.014788 | 21.062 |
| w31 | 59 | 0.001857 | -10.904 |
| w32 | 57 | -0.04223 | -6.747 |

