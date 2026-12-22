# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 2 | -0.007723 | 0.944 |
| w8 | 2 | 0.02037 | -0.816 |
| w9 | 2 | -0.003329 | -2.151 |
| w10 | 2 | -0.037149 | -3.161 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | 0.007284 | -0.028 |
| w13 | 4 | 0.011676 | 5.318 |
| w14 | 8 | -0.023874 | -1.343 |
| w15 | 0 | -0.006553 | 0.0 |
| w16 | 2 | -0.013396 | 0.18 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.057615 | 2.969 |
| w19 | 3 | 0.005443 | 5.529 |
| w20 | 4 | -0.032625 | 3.891 |
| w21 | 2 | -0.021537 | -0.986 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.026958 | -0.274 |
| w24 | 2 | 0.005476 | 0.199 |
| w25 | 2 | 0.010441 | -0.225 |
| w26 | 5 | 0.04056 | -1.918 |
| w27 | 2 | -0.00109 | 0.741 |
| w28 | 5 | 0.075033 | 7.407 |
| w29 | 4 | 0.014722 | -2.001 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.047499 | -7.686 |
| w32 | 1 | 0.005172 | 21.184 |

