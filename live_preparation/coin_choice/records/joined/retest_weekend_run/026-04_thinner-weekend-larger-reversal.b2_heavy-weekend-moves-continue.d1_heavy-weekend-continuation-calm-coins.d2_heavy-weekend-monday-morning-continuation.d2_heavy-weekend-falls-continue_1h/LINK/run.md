# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | -0.027273 | -0.381 |
| w14 | 2 | -0.017593 | 0.003 |
| w15 | 0 | None | 0.0 |
| w16 | 3 | -0.03562 | 0.21 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.053955 | 5.744 |
| w19 | 1 | 0.03917 | 2.724 |
| w20 | 3 | 0.042228 | 12.355 |
| w21 | 2 | -0.03077 | 0.547 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.011272 | 0.69 |
| w24 | 2 | 0.007842 | -0.004 |
| w25 | 4 | 0.020551 | -1.609 |
| w26 | 1 | 0.11343 | 21.973 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.063621 | 5.832 |
| w29 | 2 | 0.004555 | -1.596 |
| w30 | 2 | 0.00167 | 2.341 |
| w31 | 2 | -0.036375 | -1.63 |
| w32 | 6 | 0.016703 | -0.44 |

