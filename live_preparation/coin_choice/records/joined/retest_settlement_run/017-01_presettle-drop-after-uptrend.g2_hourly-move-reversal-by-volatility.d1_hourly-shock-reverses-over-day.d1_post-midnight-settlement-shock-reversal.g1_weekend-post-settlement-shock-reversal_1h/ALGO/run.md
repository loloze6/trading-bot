# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 54 | 0.000503 | -4.407 |
| w15 | 51 | -0.024426 | -2.498 |
| w16 | 62 | 0.011093 | -5.258 |
| w17 | 62 | 0.008615 | 35.876 |
| w18 | 59 | 0.027246 | 3.839 |
| w19 | 60 | 0.008835 | -5.604 |
| w20 | 45 | 0.007132 | 12.505 |
| w21 | 37 | -0.013268 | -12.424 |
| w22 | 53 | -0.029242 | -15.195 |
| w23 | 23 | -0.003108 | -10.627 |
| w24 | 47 | 0.02457 | -4.617 |
| w25 | 55 | 0.032974 | -6.981 |
| w26 | 55 | 0.024132 | -12.004 |
| w27 | 50 | -0.006994 | -2.798 |
| w28 | 55 | 0.032152 | 17.863 |
| w29 | 67 | -0.008534 | -5.065 |
| w30 | 51 | 0.003842 | 1.167 |
| w31 | 54 | 0.023026 | -1.944 |
| w32 | 54 | -0.003396 | 7.539 |

