# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 70 | 0.053596 | 63.555 |
| w15 | 31 | -0.02739 | -12.93 |
| w16 | 79 | 0.054198 | 47.133 |
| w17 | 37 | 0.012196 | 14.298 |
| w18 | 38 | 0.027994 | 34.186 |
| w19 | 15 | 0.000407 | -15.998 |
| w20 | 19 | 0.012163 | -7.96 |
| w21 | 28 | -0.016339 | 8.137 |
| w22 | 56 | -0.004024 | 6.531 |
| w23 | 18 | 0.007714 | -16.408 |
| w24 | 71 | 0.042033 | 66.248 |
| w25 | 41 | 0.02744 | 17.129 |
| w26 | 29 | 0.00481 | -3.727 |
| w27 | 66 | 0.020745 | 138.176 |
| w28 | 15 | 0.056867 | 1.128 |
| w29 | 56 | 0.039665 | 7.457 |
| w30 | 3 | -0.015917 | -1.264 |
| w31 | 50 | 0.000139 | -23.735 |
| w32 | 38 | 0.02862 | -43.915 |

