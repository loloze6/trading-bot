# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 195 | -0.018729 | 71.207 |
| w21 | 218 | 0.023342 | -16.972 |
| w22 | 211 | 0.021429 | 64.477 |
| w23 | 191 | 0.01813 | -29.245 |
| w24 | 209 | -0.013825 | -10.19 |
| w25 | 209 | 0.003848 | 26.622 |
| w26 | 194 | -0.057758 | -0.76 |
| w27 | 202 | -0.00165 | -6.233 |
| w28 | 204 | 0.016431 | 41.533 |
| w29 | 218 | 0.021485 | 23.536 |
| w30 | 202 | 0.005391 | 23.053 |
| w31 | 199 | -0.036834 | -27.621 |
| w32 | 200 | -0.010352 | -5.379 |

