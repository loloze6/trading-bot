# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | -0.004851 | -0.878 |
| w15 | 6 | -0.016277 | -0.896 |
| w16 | 3 | 0.002058 | 0.391 |
| w17 | 3 | 0.027944 | -1.341 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | -0.008995 | 0.89 |
| w20 | 1 | 0.036587 | 3.883 |
| w21 | 0 | -0.014446 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.004299 | -0.831 |
| w24 | 1 | None | -0.034 |
| w25 | 2 | 0.027868 | -1.242 |
| w26 | 1 | 0.106498 | 11.358 |
| w27 | 0 | 7.3e-05 | 0.0 |
| w28 | 3 | 0.086964 | -3.848 |
| w29 | 2 | -0.015104 | -0.922 |
| w30 | 6 | -0.030253 | 0.872 |
| w31 | 4 | -0.036781 | -2.456 |
| w32 | 1 | 0.041648 | 0.152 |

