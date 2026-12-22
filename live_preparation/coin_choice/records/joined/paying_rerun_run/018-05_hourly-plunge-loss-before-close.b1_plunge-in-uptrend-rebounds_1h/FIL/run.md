# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 29 | 0.012737 | 18.375 |
| w18 | 30 | -0.025645 | -10.181 |
| w19 | 21 | 0.00766 | -10.035 |
| w20 | 34 | -0.02882 | -12.086 |
| w21 | 7 | -0.020685 | -22.989 |
| w22 | 64 | 0.008916 | 15.467 |
| w23 | 24 | 0.023009 | -3.241 |
| w24 | 76 | 0.02918 | 86.846 |
| w25 | 42 | 0.045554 | 23.704 |
| w26 | 33 | -0.012041 | -12.964 |
| w27 | 62 | 0.003488 | 24.21 |
| w28 | 9 | 0.054852 | -6.872 |
| w29 | 56 | 0.007921 | 4.556 |
| w30 | 29 | 0.033224 | -25.443 |
| w31 | 43 | 0.003565 | -15.387 |
| w32 | 46 | 0.010501 | -11.156 |

