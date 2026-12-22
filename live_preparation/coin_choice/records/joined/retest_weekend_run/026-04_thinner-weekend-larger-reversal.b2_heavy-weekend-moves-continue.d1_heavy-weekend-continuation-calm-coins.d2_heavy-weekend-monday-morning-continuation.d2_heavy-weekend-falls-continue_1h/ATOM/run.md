# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 4 | 0.011559 | 0.446 |
| w13 | 7 | 0.013439 | 5.73 |
| w14 | 4 | -0.001845 | 1.213 |
| w15 | 2 | -0.018011 | 1.102 |
| w16 | 2 | -0.023283 | 0.659 |
| w17 | 5 | 0.030764 | -2.397 |
| w18 | 1 | 0.050101 | 3.012 |
| w19 | 3 | 0.012294 | -0.232 |
| w20 | 4 | -0.012527 | 7.646 |
| w21 | 2 | -0.022592 | 0.254 |
| w22 | 2 | 0.004648 | 0.786 |
| w23 | 4 | -0.010213 | -3.259 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.028271 | -1.84 |
| w26 | 5 | 0.065246 | 11.593 |
| w27 | 2 | 0.020157 | -0.487 |
| w28 | 8 | 0.067343 | -1.452 |
| w29 | 4 | -0.020481 | -2.348 |
| w30 | 4 | 0.008744 | 2.025 |
| w31 | 2 | -0.037101 | -2.029 |
| w32 | 6 | -0.024481 | -0.335 |

