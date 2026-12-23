# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 2 | 0.114881 | 7.639 |
| w20 | 2 | -0.024078 | 2.848 |
| w21 | 2 | 0.005304 | 1.216 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.002648 | 0.896 |
| w24 | 0 | -0.038363 | 0.0 |
| w25 | 2 | 0.029041 | 0.011 |
| w26 | 1 | 0.099994 | 10.148 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.01732 | 3.724 |
| w29 | 2 | -0.01281 | -1.535 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.040448 | -2.523 |
| w32 | 0 | None | 0.0 |

