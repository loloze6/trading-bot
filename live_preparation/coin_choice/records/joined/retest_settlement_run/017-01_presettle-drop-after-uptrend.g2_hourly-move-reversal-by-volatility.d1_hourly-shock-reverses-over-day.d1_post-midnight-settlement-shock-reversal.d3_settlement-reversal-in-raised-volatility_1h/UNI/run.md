# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 210 | -0.004269 | 65.579 |
| w18 | 218 | 0.010079 | 17.449 |
| w19 | 214 | 0.022066 | 80.122 |
| w20 | 202 | 0.007625 | 0.606 |
| w21 | 200 | 0.032577 | 41.324 |
| w22 | 194 | -0.010329 | 54.101 |
| w23 | 204 | 0.032043 | -42.5 |
| w24 | 218 | 0.02385 | -22.077 |
| w25 | 203 | 0.021923 | -28.119 |
| w26 | 202 | -0.040393 | -39.851 |
| w27 | 212 | 0.003089 | 11.545 |
| w28 | 206 | 0.009153 | 35.483 |
| w29 | 200 | 0.007623 | -0.01 |
| w30 | 198 | -0.004262 | -11.37 |
| w31 | 202 | -0.009835 | -13.806 |
| w32 | 213 | -0.000985 | -17.546 |

