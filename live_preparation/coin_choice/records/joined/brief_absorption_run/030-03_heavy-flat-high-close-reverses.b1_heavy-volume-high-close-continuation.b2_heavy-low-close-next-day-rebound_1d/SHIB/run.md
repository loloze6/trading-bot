# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 11 | 0.042049 | 1.585 |
| w21 | 9 | 0.187616 | 17.219 |
| w22 | 10 | 0.085062 | 10.89 |
| w23 | 13 | -0.005284 | -4.576 |
| w24 | 16 | 0.061696 | 5.949 |
| w25 | 9 | 0.29122 | 55.043 |
| w26 | 7 | -0.05384 | -4.3 |
| w27 | 14 | -0.016549 | 3.408 |
| w28 | 6 | 0.156639 | 9.119 |
| w29 | 8 | 0.088351 | 5.932 |
| w30 | 9 | -0.013339 | -4.244 |
| w31 | 10 | 0.162863 | 5.587 |
| w32 | 12 | -0.052675 | -11.319 |

