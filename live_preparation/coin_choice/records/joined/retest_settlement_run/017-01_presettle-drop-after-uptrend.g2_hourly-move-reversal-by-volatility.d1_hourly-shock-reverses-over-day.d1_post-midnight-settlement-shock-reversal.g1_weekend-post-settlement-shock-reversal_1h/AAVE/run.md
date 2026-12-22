# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 63 | -3e-05 | 30.621 |
| w18 | 60 | 0.033468 | -8.943 |
| w19 | 61 | 0.004848 | 9.839 |
| w20 | 51 | 0.008572 | 3.548 |
| w21 | 43 | 0.002768 | 1.526 |
| w22 | 56 | -0.018846 | -6.567 |
| w23 | 52 | 0.023743 | -18.714 |
| w24 | 62 | 0.017942 | -6.652 |
| w25 | 58 | 0.019685 | 2.302 |
| w26 | 55 | 0.002567 | -3.621 |
| w27 | 54 | -0.004687 | -14.964 |
| w28 | 54 | 0.034703 | 9.284 |
| w29 | 64 | -0.011996 | 0.087 |
| w30 | 57 | 0.009414 | 8.841 |
| w31 | 45 | 0.002357 | -4.557 |
| w32 | 66 | -0.011047 | -7.929 |

