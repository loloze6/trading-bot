# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 173 | 0.026281 | 38.63 |
| w11 | 187 | 0.017035 | 7.447 |
| w12 | 169 | -0.014217 | -8.232 |
| w13 | 178 | -0.00576 | 9.86 |
| w14 | 205 | -0.006386 | -10.409 |
| w15 | 209 | 0.032413 | 55.626 |
| w16 | 204 | 0.044959 | 14.008 |
| w17 | 209 | 0.009185 | -0.568 |
| w18 | 222 | 0.041049 | -29.615 |
| w19 | 206 | 0.011712 | 6.697 |
| w20 | 198 | -0.015761 | 12.634 |
| w21 | 214 | 0.023768 | -28.584 |
| w22 | 206 | -0.017106 | 85.191 |
| w23 | 205 | 0.038381 | -27.061 |
| w24 | 222 | 0.051812 | -39.632 |
| w25 | 201 | 0.00965 | -16.033 |
| w26 | 207 | -0.019026 | 14.463 |
| w27 | 223 | -0.031715 | -15.578 |
| w28 | 206 | -0.006786 | 18.014 |
| w29 | 215 | 0.027076 | 42.256 |
| w30 | 192 | 0.007505 | -1.046 |
| w31 | 212 | -0.0162 | -33.408 |
| w32 | 198 | 0.006131 | -3.893 |

