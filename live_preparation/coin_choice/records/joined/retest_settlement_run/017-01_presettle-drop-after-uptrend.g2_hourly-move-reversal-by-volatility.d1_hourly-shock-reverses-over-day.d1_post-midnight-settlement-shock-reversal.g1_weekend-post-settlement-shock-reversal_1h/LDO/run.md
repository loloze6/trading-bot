# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 40 | 0.004893 | -4.894 |
| w22 | 47 | -0.005113 | -20.538 |
| w23 | 28 | -7.3e-05 | -12.956 |
| w24 | 36 | 0.0298 | -6.925 |
| w25 | 56 | 0.015559 | 11.952 |
| w26 | 57 | 0.006744 | 2.007 |
| w27 | 54 | 0.028356 | 8.685 |
| w28 | 51 | 0.04445 | 14.892 |
| w29 | 55 | 0.018216 | -7.057 |
| w30 | 51 | -0.003399 | 2.958 |
| w31 | 46 | 0.021743 | -13.145 |
| w32 | 56 | -0.000483 | -7.083 |

