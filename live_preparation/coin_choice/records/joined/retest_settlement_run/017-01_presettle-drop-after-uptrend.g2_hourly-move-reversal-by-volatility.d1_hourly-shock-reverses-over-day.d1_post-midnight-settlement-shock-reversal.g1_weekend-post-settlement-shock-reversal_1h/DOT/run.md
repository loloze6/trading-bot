# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 57 | 0.01955 | 13.805 |
| w17 | 55 | 0.006468 | 22.628 |
| w18 | 54 | 0.025443 | -24.905 |
| w19 | 62 | 0.014681 | 11.98 |
| w20 | 62 | 0.00526 | -5.298 |
| w21 | 55 | -0.001654 | 3.201 |
| w22 | 66 | -0.008544 | -3.576 |
| w23 | 59 | 0.011978 | 1.031 |
| w24 | 58 | 0.010323 | -0.069 |
| w25 | 60 | 0.033743 | -5.181 |
| w26 | 62 | 0.006863 | 4.087 |
| w27 | 57 | 0.018287 | -10.122 |
| w28 | 43 | 0.043339 | 22.055 |
| w29 | 59 | -0.008299 | -2.498 |
| w30 | 54 | 0.015943 | -3.507 |
| w31 | 55 | 0.011446 | -3.724 |
| w32 | 56 | -0.0263 | -4.824 |

