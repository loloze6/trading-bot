# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 50 | 0.003084 | 5.211 |
| w18 | 35 | 0.004366 | -14.58 |
| w19 | 46 | 0.010228 | -24.494 |
| w20 | 30 | -0.015003 | -11.688 |
| w21 | 31 | 0.011603 | -15.124 |
| w22 | 50 | 0.025927 | 25.67 |
| w23 | 27 | -0.023729 | -13.358 |
| w24 | 78 | 0.027202 | 21.731 |
| w25 | 48 | 0.042447 | 16.727 |
| w26 | 40 | -0.022165 | -16.785 |
| w27 | 86 | 0.02735 | 64.722 |
| w28 | 11 | -0.008511 | -3.259 |
| w29 | 70 | 0.03683 | 11.499 |
| w30 | 25 | -0.017371 | -17.667 |
| w31 | 18 | -0.021444 | -20.924 |
| w32 | 42 | 0.006557 | -6.808 |

