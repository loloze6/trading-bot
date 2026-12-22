# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 155 | 0.010058 | 3.269 |
| w22 | 173 | 0.00525 | 11.284 |
| w23 | 127 | 0.023405 | -14.429 |
| w24 | 104 | 0.043698 | -29.557 |
| w25 | 190 | 0.017627 | -13.807 |
| w26 | 203 | -0.009941 | 6.42 |
| w27 | 198 | 0.019263 | -16.98 |
| w28 | 202 | 0.038107 | 23.832 |
| w29 | 208 | 0.033022 | 24.418 |
| w30 | 202 | -0.030055 | 8.571 |
| w31 | 185 | 0.032402 | -44.839 |
| w32 | 190 | -0.013824 | -18.307 |

