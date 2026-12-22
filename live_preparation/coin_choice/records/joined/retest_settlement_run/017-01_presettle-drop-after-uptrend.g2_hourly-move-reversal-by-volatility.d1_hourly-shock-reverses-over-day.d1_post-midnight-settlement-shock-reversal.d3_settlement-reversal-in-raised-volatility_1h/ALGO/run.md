# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 144 | 0.019459 | 29.417 |
| w15 | 176 | 0.0106 | 40.867 |
| w16 | 210 | 0.026622 | -21.059 |
| w17 | 220 | 0.003769 | 16.93 |
| w18 | 202 | 0.040459 | -21.435 |
| w19 | 212 | 0.035426 | 20.958 |
| w20 | 161 | -0.018722 | 77.339 |
| w21 | 135 | -0.026942 | -27.658 |
| w22 | 177 | -0.020142 | -28.412 |
| w23 | 107 | 0.003922 | -20.435 |
| w24 | 153 | 0.02973 | -35.712 |
| w25 | 187 | 0.013755 | -22.791 |
| w26 | 188 | -0.010727 | 19.848 |
| w27 | 194 | -0.004228 | -57.515 |
| w28 | 194 | 0.03651 | 57.785 |
| w29 | 211 | 0.034224 | 0.638 |
| w30 | 209 | 0.010025 | -2.986 |
| w31 | 220 | -0.001468 | -49.39 |
| w32 | 202 | 0.009003 | 19.982 |

