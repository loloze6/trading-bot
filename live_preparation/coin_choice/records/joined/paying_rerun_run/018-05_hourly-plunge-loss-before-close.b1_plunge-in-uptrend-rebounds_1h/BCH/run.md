# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 23 | -0.030051 | -2.255 |
| w8 | 35 | 0.029954 | -2.711 |
| w9 | 11 | -0.034017 | -41.845 |
| w10 | 66 | 0.019138 | 33.399 |
| w11 | 52 | -0.026352 | 1.326 |
| w12 | 31 | -0.034967 | -5.294 |
| w13 | 57 | 0.003793 | 24.852 |
| w14 | 66 | 0.000161 | -3.983 |
| w15 | 60 | -0.029082 | 7.814 |
| w16 | 83 | 0.011809 | 40.913 |
| w17 | 57 | 0.027594 | -0.055 |
| w18 | 38 | -0.026055 | -23.057 |
| w19 | 38 | -0.005978 | -3.215 |
| w20 | 32 | 0.00339 | -3.16 |
| w21 | 38 | -0.029604 | -15.67 |
| w22 | 53 | 0.009204 | 20.643 |
| w23 | 25 | 0.024711 | 37.153 |
| w24 | 61 | 0.040734 | 9.875 |
| w25 | 66 | 0.016479 | 9.073 |
| w26 | 23 | -0.024833 | -30.023 |
| w27 | 61 | -0.014024 | 21.231 |
| w28 | 32 | 0.010789 | -12.156 |
| w29 | 110 | 0.045971 | 48.083 |
| w30 | 58 | 0.01091 | 12.862 |
| w31 | 17 | 0.009918 | -13.737 |
| w32 | 56 | -0.002953 | -26.929 |

