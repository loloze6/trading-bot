# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 39 | 0.036302 | 25.919 |
| w18 | 44 | 6.8e-05 | -3.554 |
| w19 | 22 | 0.004658 | -9.06 |
| w20 | 27 | -0.012167 | -12.895 |
| w21 | 10 | 0.00699 | -19.12 |
| w22 | 62 | 0.028409 | 20.693 |
| w23 | 27 | 0.023321 | -12.47 |
| w24 | 63 | 0.049537 | 81.845 |
| w25 | 52 | 0.038614 | 41.104 |
| w26 | 33 | -0.010133 | -1.656 |
| w27 | 64 | -0.005913 | 20.437 |
| w28 | 9 | 0.054043 | -6.148 |
| w29 | 59 | 0.014133 | 3.429 |
| w30 | 15 | -0.009684 | -12.798 |
| w31 | 25 | -0.01172 | -8.997 |
| w32 | 29 | 0.007841 | -18.772 |

