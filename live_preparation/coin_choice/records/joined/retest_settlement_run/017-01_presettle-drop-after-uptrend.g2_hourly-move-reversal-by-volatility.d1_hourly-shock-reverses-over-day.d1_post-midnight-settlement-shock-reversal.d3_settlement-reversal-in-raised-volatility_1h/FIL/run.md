# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 196 | 0.021421 | 34.715 |
| w18 | 208 | -0.016033 | -18.458 |
| w19 | 204 | 0.012391 | 6.195 |
| w20 | 157 | -0.024634 | -46.453 |
| w21 | 165 | 0.005334 | -15.746 |
| w22 | 213 | 0.034528 | -28.502 |
| w23 | 180 | 0.005295 | -33.422 |
| w24 | 160 | 0.013138 | -5.778 |
| w25 | 206 | 0.034778 | 2.832 |
| w26 | 198 | -0.024137 | -18.609 |
| w27 | 202 | 0.004074 | 14.774 |
| w28 | 200 | 0.033431 | 41.291 |
| w29 | 215 | 0.027482 | 2.571 |
| w30 | 198 | 0.004187 | -1.627 |
| w31 | 205 | -0.030985 | -24.417 |
| w32 | 210 | 0.004705 | -35.962 |

