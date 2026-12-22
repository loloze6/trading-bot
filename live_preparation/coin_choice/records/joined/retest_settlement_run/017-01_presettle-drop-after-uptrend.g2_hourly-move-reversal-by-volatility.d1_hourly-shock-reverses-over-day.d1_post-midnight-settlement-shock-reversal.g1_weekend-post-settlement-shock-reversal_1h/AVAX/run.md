# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 58 | -0.008912 | 12.389 |
| w21 | 62 | -0.004393 | -0.495 |
| w22 | 64 | -0.009303 | -4.251 |
| w23 | 48 | 0.014234 | -17.85 |
| w24 | 65 | 0.006245 | -9.738 |
| w25 | 64 | 0.007247 | -9.562 |
| w26 | 56 | 0.003522 | -2.621 |
| w27 | 52 | -0.002263 | 13.471 |
| w28 | 54 | 0.028059 | 9.581 |
| w29 | 64 | 0.002209 | 17.916 |
| w30 | 55 | 0.001236 | 2.884 |
| w31 | 58 | 0.017034 | -1.904 |
| w32 | 51 | -0.005651 | 7.387 |

