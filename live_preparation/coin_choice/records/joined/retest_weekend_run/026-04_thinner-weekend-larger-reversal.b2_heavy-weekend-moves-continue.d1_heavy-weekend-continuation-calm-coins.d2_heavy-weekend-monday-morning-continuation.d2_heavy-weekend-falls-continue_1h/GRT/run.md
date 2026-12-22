# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.031517 | -1.955 |
| w18 | 4 | 0.056875 | 3.246 |
| w19 | 1 | 0.025889 | 2.357 |
| w20 | 3 | 0.049415 | 4.074 |
| w21 | 4 | -0.006001 | -0.294 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.018538 | -0.946 |
| w24 | 3 | 0.024341 | -2.841 |
| w25 | 2 | 0.026281 | -1.203 |
| w26 | 1 | 0.101153 | 13.739 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.051658 | -2.942 |
| w29 | 2 | 3.4e-05 | -3.999 |
| w30 | 2 | -0.003923 | -0.572 |
| w31 | 11 | 0.003579 | -2.152 |
| w32 | 0 | -0.007263 | 0.0 |

