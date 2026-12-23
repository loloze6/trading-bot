# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 211 | 0.033711 | 7.485 |
| w20 | 208 | 0.008842 | 50.411 |
| w21 | 192 | 0.020796 | -66.86 |
| w22 | 206 | 0.025126 | 57.897 |
| w23 | 209 | 0.027847 | 6.472 |
| w24 | 219 | -0.000532 | -24.613 |
| w25 | 211 | 0.011433 | -17.521 |
| w26 | 206 | -0.008608 | -9.685 |
| w27 | 207 | 0.025076 | 12.848 |
| w28 | 202 | 0.026714 | -3.341 |
| w29 | 207 | 0.015705 | 18.724 |
| w30 | 212 | 0.003042 | 41.109 |
| w31 | 189 | -0.005261 | -17.939 |
| w32 | 204 | 0.024132 | 16.523 |

