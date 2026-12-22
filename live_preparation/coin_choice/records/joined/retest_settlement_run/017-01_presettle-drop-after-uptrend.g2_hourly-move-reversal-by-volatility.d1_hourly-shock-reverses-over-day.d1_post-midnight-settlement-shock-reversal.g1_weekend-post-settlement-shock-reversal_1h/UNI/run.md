# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 63 | 0.005901 | 38.273 |
| w18 | 59 | 0.003765 | 6.024 |
| w19 | 63 | 0.01619 | 14.759 |
| w20 | 58 | 0.009068 | 12.514 |
| w21 | 52 | 0.027739 | 7.324 |
| w22 | 52 | -0.01778 | -8.676 |
| w23 | 53 | 0.02141 | -9.275 |
| w24 | 60 | 0.018489 | 12.701 |
| w25 | 61 | 0.035732 | 5.047 |
| w26 | 61 | 0.009998 | -4.21 |
| w27 | 57 | 0.041487 | 2.852 |
| w28 | 56 | 0.033814 | 28.268 |
| w29 | 56 | -0.003149 | -7.532 |
| w30 | 64 | -0.001834 | 14.835 |
| w31 | 52 | 0.026447 | 12.854 |
| w32 | 60 | -0.009808 | 5.242 |

