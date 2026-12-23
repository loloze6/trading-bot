# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 42 | 0.023254 | 17.416 |
| w18 | 32 | 0.010218 | -6.165 |
| w19 | 31 | 0.014264 | -21.696 |
| w20 | 48 | 0.018341 | 0.81 |
| w21 | 38 | 0.027286 | -7.368 |
| w22 | 45 | 0.015311 | 9.835 |
| w23 | 34 | 0.005257 | -16.078 |
| w24 | 55 | 0.03499 | 35.759 |
| w25 | 51 | 0.025941 | 16.865 |
| w26 | 31 | -0.005523 | 25.651 |
| w27 | 84 | 0.004249 | 86.277 |
| w28 | 5 | 0.046036 | -3.671 |
| w29 | 81 | 0.036918 | 19.829 |
| w30 | 24 | 0.017675 | -17.315 |
| w31 | 44 | -0.021935 | -13.888 |
| w32 | 55 | 0.005638 | 5.812 |

