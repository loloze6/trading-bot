# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 28 | -0.017691 | -10.228 |
| w20 | 24 | 0.015266 | 8.853 |
| w21 | 40 | 0.029217 | 0.415 |
| w22 | 62 | 0.016339 | 26.375 |
| w23 | 41 | -0.004794 | -17.802 |
| w24 | 76 | 0.046198 | 163.146 |
| w25 | 44 | 0.03727 | 2.048 |
| w26 | 37 | 0.029973 | -29.706 |
| w27 | 66 | -5.4e-05 | 20.299 |
| w28 | 10 | 0.032391 | -2.816 |
| w29 | 71 | 0.02256 | 20.783 |
| w30 | 14 | 0.010969 | -10.481 |
| w31 | 20 | -0.024843 | -7.586 |
| w32 | 58 | 0.003353 | 19.61 |

