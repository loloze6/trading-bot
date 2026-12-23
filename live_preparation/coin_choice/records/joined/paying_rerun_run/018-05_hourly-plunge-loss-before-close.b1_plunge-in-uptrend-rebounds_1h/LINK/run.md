# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 64 | 0.024005 | 1.195 |
| w14 | 87 | 0.038588 | 89.467 |
| w15 | 65 | 0.011535 | 7.213 |
| w16 | 76 | 0.028114 | 83.435 |
| w17 | 42 | 0.037941 | 11.694 |
| w18 | 42 | -0.025506 | -16.338 |
| w19 | 41 | 0.010768 | -20.02 |
| w20 | 32 | -0.026934 | -22.243 |
| w21 | 32 | -0.001666 | -17.453 |
| w22 | 66 | -0.001833 | 7.194 |
| w23 | 39 | 0.011134 | 1.235 |
| w24 | 69 | 0.030854 | 36.95 |
| w25 | 45 | 0.024778 | -4.23 |
| w26 | 38 | 0.009197 | -10.381 |
| w27 | 79 | -0.005312 | 25.421 |
| w28 | 25 | 0.029179 | -2.28 |
| w29 | 81 | 0.012382 | 36.325 |
| w30 | 10 | 0.013697 | 2.632 |
| w31 | 50 | -0.0109 | -4.992 |
| w32 | 43 | 0.011865 | -4.008 |

