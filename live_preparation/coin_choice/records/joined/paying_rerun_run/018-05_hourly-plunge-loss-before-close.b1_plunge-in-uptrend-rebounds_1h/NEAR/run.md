# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 63 | 0.005597 | 15.23 |
| w23 | 20 | 0.006306 | -4.18 |
| w24 | 51 | 0.037669 | 109.921 |
| w25 | 50 | 0.041 | 34.73 |
| w26 | 34 | 0.00497 | -21.296 |
| w27 | 65 | 0.01649 | 18.174 |
| w28 | 7 | 0.043478 | -2.293 |
| w29 | 64 | -0.001481 | -11.849 |
| w30 | 35 | -0.003963 | -20.795 |
| w31 | 59 | 0.006548 | -14.303 |
| w32 | 42 | -0.004692 | 49.958 |

