# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 196 | 0.017091 | 54.022 |
| w23 | 100 | 0.03741 | -10.38 |
| w24 | 134 | -0.001166 | -36.164 |
| w25 | 182 | 0.03613 | 10.208 |
| w26 | 212 | -0.014792 | 6.399 |
| w27 | 216 | 0.003175 | 13.565 |
| w28 | 198 | 0.020931 | 24.921 |
| w29 | 210 | 0.02574 | -1.441 |
| w30 | 201 | 0.033779 | -6.31 |
| w31 | 203 | -0.033192 | -24.678 |
| w32 | 215 | 0.014771 | 23.169 |

