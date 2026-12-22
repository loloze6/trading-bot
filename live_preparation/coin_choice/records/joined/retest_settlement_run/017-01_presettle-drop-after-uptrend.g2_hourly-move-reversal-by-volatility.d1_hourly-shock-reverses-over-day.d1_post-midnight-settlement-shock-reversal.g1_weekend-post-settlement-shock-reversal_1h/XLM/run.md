# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 54 | 0.026073 | 19.024 |
| w9 | 52 | 0.017723 | 15.512 |
| w10 | 61 | -0.003347 | 1.887 |
| w11 | 58 | 0.02029 | -0.033 |
| w12 | 48 | -0.005018 | -1.291 |
| w13 | 46 | 0.021321 | 0.646 |
| w14 | 56 | -0.008493 | -0.343 |
| w15 | 61 | 0.01248 | -11.707 |
| w16 | 56 | 0.006288 | 1.888 |
| w17 | 59 | 0.013605 | 26.718 |
| w18 | 60 | -0.015929 | -24.493 |
| w19 | 66 | 0.009741 | -6.197 |
| w20 | 41 | -0.001108 | -13.376 |
| w21 | 26 | -0.002464 | -6.567 |
| w22 | 61 | -0.000406 | -8.946 |
| w23 | 48 | 0.021148 | -13.012 |
| w24 | 52 | 0.007966 | -10.735 |
| w25 | 48 | 0.012332 | -12.254 |
| w26 | 55 | 0.004545 | -30.159 |
| w27 | 61 | -0.056627 | -10.747 |
| w28 | 57 | 0.019166 | 16.665 |
| w29 | 60 | 0.015257 | -1.477 |
| w30 | 52 | 5.1e-05 | 0.804 |
| w31 | 52 | 0.003652 | -16.805 |
| w32 | 64 | 0.007586 | 5.99 |

