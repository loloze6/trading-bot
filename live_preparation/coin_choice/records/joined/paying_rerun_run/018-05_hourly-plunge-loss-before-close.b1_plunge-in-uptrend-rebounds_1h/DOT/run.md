# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 77 | 0.054888 | 68.458 |
| w17 | 39 | 0.027891 | -4.717 |
| w18 | 41 | 0.006408 | 8.214 |
| w19 | 34 | -0.012694 | -16.69 |
| w20 | 24 | 0.009928 | -11.729 |
| w21 | 17 | 0.009049 | -6.881 |
| w22 | 72 | 0.004421 | 16.617 |
| w23 | 25 | 0.049109 | 0.87 |
| w24 | 49 | 0.038988 | 63.122 |
| w25 | 52 | 0.041252 | 29.451 |
| w26 | 30 | 0.00557 | -3.477 |
| w27 | 61 | -0.012699 | 43.668 |
| w28 | 8 | 0.033948 | -3.691 |
| w29 | 63 | 0.01249 | -2.669 |
| w30 | 41 | 0.003234 | -27.531 |
| w31 | 52 | 0.007505 | -12.462 |
| w32 | 17 | 0.007444 | -20.245 |

