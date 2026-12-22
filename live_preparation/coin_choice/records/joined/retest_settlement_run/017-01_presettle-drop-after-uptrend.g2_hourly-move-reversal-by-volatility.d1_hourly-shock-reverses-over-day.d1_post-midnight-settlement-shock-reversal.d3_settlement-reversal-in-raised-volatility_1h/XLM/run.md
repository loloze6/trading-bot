# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 196 | 0.011533 | -0.722 |
| w9 | 177 | -0.008482 | -4.844 |
| w10 | 192 | -0.038371 | -2.139 |
| w11 | 201 | 0.000337 | -9.295 |
| w12 | 155 | -0.000471 | -33.964 |
| w13 | 178 | -0.0226 | -12.813 |
| w14 | 202 | -0.001704 | -3.946 |
| w15 | 208 | -0.00822 | -18.723 |
| w16 | 218 | 0.025544 | -6.316 |
| w17 | 211 | -0.010245 | 9.516 |
| w18 | 217 | 0.002827 | -50.697 |
| w19 | 221 | 0.026342 | 54.682 |
| w20 | 152 | -0.031933 | -18.576 |
| w21 | 105 | -0.001989 | -3.258 |
| w22 | 197 | -0.004338 | -26.675 |
| w23 | 158 | 0.020599 | -18.404 |
| w24 | 184 | 0.023845 | -28.491 |
| w25 | 183 | 0.037338 | -26.401 |
| w26 | 189 | 0.006881 | -21.609 |
| w27 | 205 | -0.046506 | -17.857 |
| w28 | 201 | 0.025762 | 18.577 |
| w29 | 217 | 0.049671 | 86.384 |
| w30 | 208 | 0.001857 | -10.306 |
| w31 | 217 | -0.032342 | -49.415 |
| w32 | 214 | -0.008777 | 17.103 |

