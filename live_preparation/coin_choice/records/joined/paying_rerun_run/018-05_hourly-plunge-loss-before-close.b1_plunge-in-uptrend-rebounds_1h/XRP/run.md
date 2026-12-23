# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 55 | 0.043374 | 79.68 |
| w7 | 27 | 0.034867 | 7.321 |
| w8 | 15 | -0.001682 | -1.588 |
| w9 | 34 | -0.01277 | -12.157 |
| w10 | 37 | -9.9e-05 | -16.202 |
| w11 | 35 | 0.006007 | 2.095 |
| w12 | 35 | 0.003816 | -17.163 |
| w13 | 58 | -0.017243 | 16.339 |
| w14 | 70 | 0.032024 | 21.298 |
| w15 | 73 | 0.005303 | 51.978 |
| w16 | 58 | 0.02613 | 76.159 |
| w17 | 47 | 0.019057 | 51.272 |
| w18 | 38 | -0.001473 | -4.023 |
| w19 | 47 | 0.020789 | -14.121 |
| w20 | 36 | 0.015668 | -12.815 |
| w21 | 30 | 0.049844 | 35.187 |
| w22 | 61 | 0.043184 | 16.301 |
| w23 | 40 | 0.023755 | 6.975 |
| w24 | 53 | 0.025556 | -9.116 |
| w25 | 28 | 0.036626 | 20.043 |
| w26 | 36 | -0.011651 | 24.191 |
| w27 | 62 | 0.026688 | 231.107 |
| w28 | 39 | 0.013548 | -8.958 |
| w29 | 68 | 0.029799 | 38.671 |
| w30 | 23 | -0.000802 | -31.417 |
| w31 | 39 | -0.002694 | -29.755 |
| w32 | 31 | -0.005258 | -16.882 |

