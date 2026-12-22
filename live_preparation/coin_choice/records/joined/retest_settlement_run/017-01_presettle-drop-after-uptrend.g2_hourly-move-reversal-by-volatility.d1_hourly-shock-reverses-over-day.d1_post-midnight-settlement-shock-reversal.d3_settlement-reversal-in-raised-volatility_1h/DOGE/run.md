# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 126 | 0.017959 | -26.358 |
| w15 | 146 | 0.042046 | 14.827 |
| w16 | 193 | 0.044508 | -83.465 |
| w17 | 202 | 0.004811 | 13.132 |
| w18 | 206 | 0.032496 | 11.66 |
| w19 | 205 | 0.021269 | 19.897 |
| w20 | 170 | 0.004804 | 6.898 |
| w21 | 174 | 0.02524 | 62.834 |
| w22 | 211 | 0.014369 | 68.867 |
| w23 | 211 | 0.020556 | -5.6 |
| w24 | 218 | 0.044573 | -38.217 |
| w25 | 219 | 0.005569 | 29.162 |
| w26 | 206 | -0.036498 | 5.968 |
| w27 | 222 | 0.01288 | -6.785 |
| w28 | 196 | 0.014246 | 38.147 |
| w29 | 207 | 0.006234 | -2.899 |
| w30 | 205 | 0.016732 | 4.712 |
| w31 | 201 | -0.018441 | -34.843 |
| w32 | 208 | -0.01013 | -30.043 |

