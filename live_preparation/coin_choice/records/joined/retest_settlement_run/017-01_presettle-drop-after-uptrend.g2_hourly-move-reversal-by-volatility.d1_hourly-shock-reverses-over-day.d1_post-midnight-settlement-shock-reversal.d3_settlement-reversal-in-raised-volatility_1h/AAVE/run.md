# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 219 | -0.015856 | 35.92 |
| w18 | 216 | 0.042604 | -36.284 |
| w19 | 215 | 0.025445 | 9.422 |
| w20 | 176 | -0.007157 | 32.6 |
| w21 | 164 | 0.014386 | 8.703 |
| w22 | 177 | -0.010432 | 12.392 |
| w23 | 196 | 0.020644 | -4.702 |
| w24 | 192 | 0.035506 | 27.297 |
| w25 | 198 | 0.017993 | -1.238 |
| w26 | 211 | -0.012537 | 0.012 |
| w27 | 210 | -0.003454 | -29.049 |
| w28 | 191 | 0.025568 | 11.398 |
| w29 | 220 | 0.028921 | 10.712 |
| w30 | 213 | 0.030784 | -15.852 |
| w31 | 186 | -0.030941 | -40.42 |
| w32 | 209 | 0.00955 | -3.045 |

