# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 57 | 0.013189 | -6.282 |
| w13 | 45 | 0.012884 | -13.907 |
| w14 | 85 | 0.069924 | 70.268 |
| w15 | 57 | -0.001348 | -15.438 |
| w16 | 80 | 0.018748 | 41.15 |
| w17 | 50 | 0.023149 | 25.01 |
| w18 | 65 | 0.00045 | 29.655 |
| w19 | 37 | -0.021301 | -19.811 |
| w20 | 43 | -0.001298 | 13.786 |
| w21 | 47 | 0.009375 | 9.868 |
| w22 | 46 | 0.02528 | 8.708 |
| w23 | 18 | 0.016048 | -3.661 |
| w24 | 62 | 0.037998 | 35.436 |
| w25 | 31 | 0.028557 | 14.295 |
| w26 | 21 | -0.011809 | 3.05 |
| w27 | 60 | -0.017641 | 34.022 |
| w28 | 26 | -0.001347 | -8.214 |
| w29 | 56 | 0.015302 | -2.242 |
| w30 | 18 | -0.008057 | -10.942 |
| w31 | 31 | 0.020042 | -14.313 |
| w32 | 25 | 0.016594 | -8.237 |

