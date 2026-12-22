# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 144 | 0.000218 | -17.142 |
| w13 | 137 | -0.016121 | 15.482 |
| w14 | 155 | 0.054234 | 79.907 |
| w15 | 189 | 0.009133 | 67.608 |
| w16 | 207 | 0.055119 | 2.579 |
| w17 | 218 | -0.005226 | 66.733 |
| w18 | 216 | 0.056709 | -15.146 |
| w19 | 198 | 0.038648 | -0.58 |
| w20 | 209 | -0.013494 | 61.348 |
| w21 | 212 | 0.032473 | -35.266 |
| w22 | 202 | 0.006377 | 34.586 |
| w23 | 213 | 0.010496 | -41.32 |
| w24 | 208 | 0.0033 | -24.723 |
| w25 | 203 | 0.016232 | -26.793 |
| w26 | 225 | -0.043153 | -5.445 |
| w27 | 216 | -0.008794 | -13.632 |
| w28 | 202 | 0.024108 | 39.843 |
| w29 | 218 | 0.014664 | 12.034 |
| w30 | 196 | -0.001107 | -24.104 |
| w31 | 205 | -0.00911 | -13.109 |
| w32 | 207 | -0.00249 | 3.397 |

