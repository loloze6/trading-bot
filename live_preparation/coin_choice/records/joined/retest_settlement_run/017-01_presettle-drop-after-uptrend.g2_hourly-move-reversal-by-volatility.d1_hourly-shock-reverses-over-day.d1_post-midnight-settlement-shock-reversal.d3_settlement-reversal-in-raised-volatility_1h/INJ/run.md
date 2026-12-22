# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 120 | 0.034787 | 28.165 |
| w20 | 131 | 0.016059 | -3.018 |
| w21 | 105 | 0.01432 | 0.368 |
| w22 | 160 | 0.011571 | 3.482 |
| w23 | 144 | 0.02172 | -5.72 |
| w24 | 146 | 0.012477 | -32.852 |
| w25 | 198 | 0.032802 | 18.986 |
| w26 | 202 | 0.002643 | 0.526 |
| w27 | 220 | 0.00284 | -19.41 |
| w28 | 203 | 0.007426 | 0.867 |
| w29 | 223 | 0.019707 | -5.145 |
| w30 | 205 | -0.006241 | -2.306 |
| w31 | 208 | 0.017381 | -34.962 |
| w32 | 204 | 0.007721 | -17.851 |

