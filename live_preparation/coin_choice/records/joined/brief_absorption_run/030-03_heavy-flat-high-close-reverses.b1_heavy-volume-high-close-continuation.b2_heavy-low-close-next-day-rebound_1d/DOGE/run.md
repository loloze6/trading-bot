# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 11 | 0.006908 | 7.935 |
| w15 | 17 | 0.236487 | 45.87 |
| w16 | 17 | -0.035347 | 11.902 |
| w17 | 11 | 0.093719 | 8.89 |
| w18 | 10 | 0.159683 | 9.341 |
| w19 | 12 | 0.018075 | 0.997 |
| w20 | 10 | -0.046066 | -6.526 |
| w21 | 15 | 0.086202 | 28.278 |
| w22 | 5 | -0.037263 | -1.757 |
| w23 | 13 | 0.198219 | 16.619 |
| w24 | 14 | 0.053514 | 8.442 |
| w25 | 13 | 0.140251 | 19.323 |
| w26 | 3 | 0.055 | 0.921 |
| w27 | 12 | 0.112578 | 13.777 |
| w28 | 9 | -0.0663 | -6.595 |
| w29 | 14 | 0.138738 | 17.034 |
| w30 | 5 | 0.171871 | 8.986 |
| w31 | 10 | 0.17192 | 8.934 |
| w32 | 7 | 0.204559 | 11.091 |

