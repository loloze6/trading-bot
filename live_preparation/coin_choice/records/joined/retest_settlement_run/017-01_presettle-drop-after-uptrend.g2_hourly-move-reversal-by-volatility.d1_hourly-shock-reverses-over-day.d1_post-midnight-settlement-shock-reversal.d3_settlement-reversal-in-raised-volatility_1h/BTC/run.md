# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 169 | 0.037148 | 5.664 |
| w2 | 198 | -0.008944 | -15.456 |
| w3 | 186 | -0.011672 | -7.253 |
| w4 | 204 | 0.003929 | 2.854 |
| w5 | 209 | -0.000969 | -21.312 |
| w6 | 209 | -0.05096 | -28.199 |
| w7 | 207 | 0.004067 | 18.419 |
| w8 | 216 | -0.008066 | 18.107 |
| w9 | 195 | -0.000525 | 20.437 |
| w10 | 210 | 0.009624 | -27.644 |
| w11 | 200 | 0.010336 | -10.099 |
| w12 | 206 | -0.049952 | 16.11 |
| w13 | 212 | -0.028864 | -27.573 |
| w14 | 223 | -0.010603 | -6.565 |
| w15 | 223 | 0.030643 | 46.717 |
| w16 | 215 | 0.023375 | 29.608 |
| w17 | 219 | -0.002368 | 61.361 |
| w18 | 221 | 0.005211 | -37.623 |
| w19 | 208 | 0.043433 | 52.545 |
| w20 | 204 | -0.033824 | -12.682 |
| w21 | 209 | 0.026224 | -37.637 |
| w22 | 203 | 0.007509 | 42.94 |
| w23 | 215 | 0.046604 | -28.059 |
| w24 | 218 | -0.00571 | -39.162 |
| w25 | 196 | 0.020651 | 5.526 |
| w26 | 216 | -0.013174 | -21.398 |
| w27 | 216 | 0.004176 | -1.61 |
| w28 | 202 | 0.030163 | 6.652 |
| w29 | 209 | 0.041871 | 37.566 |
| w30 | 207 | 0.002367 | 16.574 |
| w31 | 203 | -0.05541 | -40.518 |
| w32 | 201 | 0.006117 | 3.137 |

