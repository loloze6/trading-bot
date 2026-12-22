# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.020718 | 0.0 |
| w2 | 48 | 0.014178 | -5.42 |
| w3 | 2 | 0.111811 | 1.75 |
| w4 | 66 | 0.062086 | -12.238 |
| w5 | 199 | -0.018894 | -26.972 |
| w6 | 201 | -0.025244 | -22.132 |
| w7 | 100 | -0.007822 | -7.431 |
| w8 | 203 | 1e-06 | 16.893 |
| w9 | 201 | 0.011978 | 23.895 |
| w10 | 193 | 0.005345 | -7.473 |
| w11 | 203 | 0.034973 | 36.545 |
| w12 | 209 | -0.02617 | 10.505 |
| w13 | 198 | -0.03132 | 33.276 |
| w14 | 220 | 0.008843 | -20.605 |
| w15 | 217 | 0.021091 | 36.892 |
| w16 | 210 | 0.07034 | 16.756 |
| w17 | 213 | -0.012479 | 87.464 |
| w18 | 224 | 0.029242 | -34.259 |
| w19 | 211 | 0.031465 | -1.436 |
| w20 | 181 | 0.004887 | -14.606 |
| w21 | 210 | 0.058845 | 20.58 |
| w22 | 197 | -0.000722 | 46.291 |
| w23 | 209 | 0.049104 | -42.369 |
| w24 | 215 | 0.013684 | -28.409 |
| w25 | 207 | -0.016181 | -16.689 |
| w26 | 215 | -0.039967 | -14.469 |
| w27 | 221 | -0.009581 | 2.173 |
| w28 | 207 | -0.002906 | 30.589 |
| w29 | 218 | 0.057481 | 36.313 |
| w30 | 202 | -0.00562 | 28.771 |
| w31 | 212 | -0.001602 | -11.513 |
| w32 | 198 | 0.017371 | -17.87 |

