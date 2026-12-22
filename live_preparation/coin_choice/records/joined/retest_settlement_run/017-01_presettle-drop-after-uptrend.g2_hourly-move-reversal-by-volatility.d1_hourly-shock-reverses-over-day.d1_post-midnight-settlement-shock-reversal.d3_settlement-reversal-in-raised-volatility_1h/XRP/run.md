# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 203 | -0.033909 | -28.908 |
| w7 | 100 | 0.025555 | -4.421 |
| w8 | 210 | -0.017059 | -1.174 |
| w9 | 195 | -0.013986 | 5.967 |
| w10 | 201 | 0.009555 | 35.495 |
| w11 | 191 | -0.006629 | -8.364 |
| w12 | 201 | -0.013948 | -4.271 |
| w13 | 205 | -0.002584 | 5.846 |
| w14 | 207 | 0.003038 | 45.465 |
| w15 | 212 | -0.030296 | -9.517 |
| w16 | 201 | 0.025538 | -3.114 |
| w17 | 207 | 0.022926 | 41.202 |
| w18 | 220 | 0.026841 | -16.296 |
| w19 | 193 | 0.045546 | 65.497 |
| w20 | 191 | -0.014699 | 48.669 |
| w21 | 206 | 0.001303 | -13.599 |
| w22 | 221 | 0.012219 | 20.39 |
| w23 | 216 | 0.013942 | 3.511 |
| w24 | 212 | 0.025112 | -27.394 |
| w25 | 208 | 0.011128 | 27.2 |
| w26 | 205 | 0.00864 | -15.71 |
| w27 | 212 | -0.009186 | 48.294 |
| w28 | 199 | 0.008403 | 14.043 |
| w29 | 214 | 0.036502 | 32.47 |
| w30 | 204 | 0.008459 | 52.683 |
| w31 | 201 | -0.036305 | -44.44 |
| w32 | 200 | 0.012675 | 23.737 |

