# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 163 | -0.00249 | 78.31 |
| w14 | 221 | -0.020162 | 18.157 |
| w15 | 210 | 0.022024 | 12.336 |
| w16 | 205 | 0.039449 | 35.484 |
| w17 | 206 | -0.000243 | 36.753 |
| w18 | 218 | 0.0282 | -30.305 |
| w19 | 201 | 0.004352 | 12.274 |
| w20 | 190 | 0.014016 | 15.347 |
| w21 | 203 | 0.012099 | -11.502 |
| w22 | 220 | -0.005313 | 70.375 |
| w23 | 208 | 0.04685 | -32.314 |
| w24 | 213 | -0.006448 | -31.049 |
| w25 | 202 | 0.044105 | 4.725 |
| w26 | 208 | -0.016124 | -15.566 |
| w27 | 224 | 0.01116 | -10.749 |
| w28 | 201 | 0.031075 | 35.763 |
| w29 | 222 | 0.029139 | -1.377 |
| w30 | 193 | 0.028301 | 56.276 |
| w31 | 202 | -0.048588 | -40.972 |
| w32 | 202 | -0.002384 | -26.64 |

