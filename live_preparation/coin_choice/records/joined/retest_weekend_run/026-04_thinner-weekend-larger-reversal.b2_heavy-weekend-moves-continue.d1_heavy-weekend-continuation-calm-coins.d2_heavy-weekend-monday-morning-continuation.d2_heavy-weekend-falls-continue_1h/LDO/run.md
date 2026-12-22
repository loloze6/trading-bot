# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.036194 | -0.313 |
| w22 | 5 | 0.011965 | -0.048 |
| w23 | 2 | 0.008319 | 0.091 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | 0.03281 | 0.0 |
| w26 | 3 | 0.05373 | 13.22 |
| w27 | 2 | 0.000355 | -1.156 |
| w28 | 3 | 0.05825 | -3.127 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.003246 | 2.563 |
| w31 | 4 | -0.041796 | -2.649 |
| w32 | 0 | None | 0.0 |

