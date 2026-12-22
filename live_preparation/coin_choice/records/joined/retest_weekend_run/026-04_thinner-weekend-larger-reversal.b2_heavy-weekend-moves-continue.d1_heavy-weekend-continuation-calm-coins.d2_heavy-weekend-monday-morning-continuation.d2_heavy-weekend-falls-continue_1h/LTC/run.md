# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 4 | 0.004748 | 1.013 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | -0.013669 | -0.209 |
| w6 | 1 | 0.019515 | 2.578 |
| w7 | 2 | -0.008631 | -0.841 |
| w8 | 4 | 0.031824 | -1.813 |
| w9 | 0 | -0.027296 | 0.0 |
| w10 | 2 | -0.023581 | -0.413 |
| w11 | 2 | 0.034562 | 1.444 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.008094 | 7.173 |
| w14 | 6 | -0.011295 | 0.081 |
| w15 | 2 | -0.008079 | -0.226 |
| w16 | 2 | -0.021527 | 0.124 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.043864 | 3.733 |
| w19 | 1 | 0.037334 | 1.139 |
| w20 | 3 | 0.037991 | 9.389 |
| w21 | 0 | 0.006716 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.002523 | -0.087 |
| w24 | 2 | 0.008509 | 1.31 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | -0.029143 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.063306 | 1.068 |
| w29 | 0 | -0.026538 | 0.0 |
| w30 | 4 | -0.010355 | 0.534 |
| w31 | 2 | -0.034584 | -1.47 |
| w32 | 4 | -0.003902 | -0.53 |

