# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 69 | 0.013325 | 22.165 |
| w11 | 36 | -0.038844 | 5.761 |
| w12 | 32 | 0.012545 | -26.744 |
| w13 | 56 | -0.015292 | 32.834 |
| w14 | 104 | 0.053133 | 67.259 |
| w15 | 65 | 0.016609 | 21.721 |
| w16 | 75 | 0.058626 | 84.171 |
| w17 | 61 | 0.034906 | 113.969 |
| w18 | 17 | 0.012102 | -13.389 |
| w19 | 45 | 0.017952 | -17.782 |
| w20 | 28 | 0.012629 | -16.982 |
| w21 | 9 | -0.041279 | -3.373 |
| w22 | 75 | 0.020669 | 58.003 |
| w23 | 25 | 0.035568 | -2.441 |
| w24 | 54 | 0.061324 | 79.063 |
| w25 | 40 | 0.020733 | -6.022 |
| w26 | 20 | 0.004014 | -11.773 |
| w27 | 71 | -0.004046 | 42.992 |
| w28 | 23 | 0.043306 | -6.526 |
| w29 | 78 | 0.038462 | 22.577 |
| w30 | 20 | 0.013877 | -11.831 |
| w31 | 18 | -0.010698 | -11.535 |
| w32 | 48 | 0.006537 | -24.909 |

