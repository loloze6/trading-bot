# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 59 | -0.003299 | 24.1 |
| w17 | 58 | 0.01209 | 11.225 |
| w18 | 57 | 0.007247 | 4.235 |
| w19 | 60 | 0.014219 | -0.302 |
| w20 | 58 | 0.01406 | 23.56 |
| w21 | 44 | 0.010674 | -11.738 |
| w22 | 60 | -0.009696 | -5.077 |
| w23 | 56 | 0.014783 | -20.353 |
| w24 | 60 | 0.022153 | -9.269 |
| w25 | 62 | 0.033033 | -10.111 |
| w26 | 60 | 0.007324 | -9.435 |
| w27 | 58 | 0.001528 | 11.25 |
| w28 | 54 | 0.03753 | 8.795 |
| w29 | 55 | 0.002387 | -6.98 |
| w30 | 57 | -0.002367 | 9.651 |
| w31 | 59 | 0.008131 | -8.666 |
| w32 | 60 | -0.001343 | -4.29 |

