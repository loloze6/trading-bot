# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.084159 | 9.583 |
| w18 | 14 | -0.056443 | -8.385 |
| w19 | 11 | -0.068432 | -5.592 |
| w20 | 9 | 0.08685 | 5.918 |
| w21 | 12 | -0.051494 | -13.032 |
| w22 | 13 | -0.039671 | -3.214 |
| w23 | 11 | -0.041232 | -5.1 |
| w24 | 17 | 0.016894 | 13.428 |
| w25 | 12 | 0.152936 | 17.612 |
| w26 | 17 | -0.114559 | -9.368 |
| w27 | 10 | 0.037411 | 4.429 |
| w28 | 10 | 0.259104 | 15.902 |
| w29 | 8 | -0.093598 | -4.207 |
| w30 | 9 | 0.139749 | 9.211 |
| w31 | 10 | 0.100488 | 4.587 |
| w32 | 12 | -0.032441 | -2.282 |

