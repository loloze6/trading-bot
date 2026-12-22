# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | -0.008174 | 0.723 |
| w17 | 1 | 0.034458 | 1.583 |
| w18 | 1 | 0.06345 | 4.669 |
| w19 | 1 | 0.044387 | 2.829 |
| w20 | 3 | 0.014319 | 8.489 |
| w21 | 5 | -0.003411 | -0.274 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.007247 | -0.473 |
| w24 | 2 | 0.000583 | 2.693 |
| w25 | 2 | 0.030136 | -0.955 |
| w26 | 2 | -0.001346 | 0.051 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.089964 | 1.175 |
| w29 | 2 | 0.003645 | -1.482 |
| w30 | 0 | -0.004883 | 0.0 |
| w31 | 2 | -0.037824 | -1.358 |
| w32 | 8 | -0.022438 | 0.282 |

