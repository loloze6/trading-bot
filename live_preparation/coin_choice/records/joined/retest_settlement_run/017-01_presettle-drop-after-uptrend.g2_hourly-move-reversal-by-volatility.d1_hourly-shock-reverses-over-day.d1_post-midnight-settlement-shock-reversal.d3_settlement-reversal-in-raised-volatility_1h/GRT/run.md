# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 186 | -0.004319 | 40.839 |
| w18 | 188 | -0.001879 | -20.661 |
| w19 | 192 | 0.001491 | 22.845 |
| w20 | 185 | 0.002705 | 13.54 |
| w21 | 84 | 0.003106 | -2.891 |
| w22 | 198 | 0.007338 | 12.59 |
| w23 | 106 | 0.000657 | -32.411 |
| w24 | 142 | -0.002023 | -45.783 |
| w25 | 188 | 0.008447 | -31.095 |
| w26 | 191 | -0.049728 | -10.807 |
| w27 | 204 | -0.007121 | -15.618 |
| w28 | 174 | -0.018085 | -0.703 |
| w29 | 144 | 0.010202 | -18.075 |
| w30 | 156 | 0.01423 | -38.2 |
| w31 | 188 | 0.006939 | -31.872 |
| w32 | 208 | 0.008398 | -34.485 |

