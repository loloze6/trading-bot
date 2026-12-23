# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 62 | 0.026438 | 3.019 |
| w20 | 62 | 0.003863 | 13.65 |
| w21 | 62 | -0.004959 | -21.156 |
| w22 | 62 | -0.011728 | -10.457 |
| w23 | 57 | 0.02482 | 5.021 |
| w24 | 67 | 0.011837 | 2.324 |
| w25 | 61 | 0.029244 | 4.026 |
| w26 | 62 | 1.9e-05 | 1.696 |
| w27 | 56 | 0.002746 | -3.776 |
| w28 | 61 | 0.025442 | 1.565 |
| w29 | 55 | -0.003782 | 8.155 |
| w30 | 57 | 0.000994 | 29.986 |
| w31 | 53 | -0.00107 | -8.136 |
| w32 | 57 | -0.006854 | -1.415 |

