# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 230 | -0.033335 | 18.142 |
| w21 | 209 | 0.041165 | 4.679 |
| w22 | 238 | -0.00982 | 32.266 |
| w23 | 165 | 0.003394 | -29.061 |
| w24 | 152 | 0.014448 | -9.655 |
| w25 | 162 | 0.000276 | 5.724 |
| w26 | 201 | -0.02267 | -2.282 |
| w27 | 224 | -0.01223 | -0.41 |
| w28 | 206 | -0.006604 | 28.638 |
| w29 | 225 | 0.034988 | 17.713 |
| w30 | 221 | -0.011083 | -27.636 |
| w31 | 244 | -0.021323 | -49.531 |
| w32 | 242 | 0.008453 | -12.923 |

