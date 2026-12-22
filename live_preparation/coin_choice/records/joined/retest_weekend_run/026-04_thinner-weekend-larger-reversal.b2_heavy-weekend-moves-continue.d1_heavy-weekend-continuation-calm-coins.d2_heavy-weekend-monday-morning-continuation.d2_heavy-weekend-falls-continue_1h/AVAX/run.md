# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.031258 | 10.205 |
| w21 | 2 | -0.003757 | -0.555 |
| w22 | 0 | -0.000818 | 0.0 |
| w23 | 1 | 0.006462 | 0.426 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.023054 | -0.285 |
| w26 | 1 | 0.003845 | 2.06 |
| w27 | 2 | -0.012021 | -1.551 |
| w28 | 3 | 0.063765 | 0.763 |
| w29 | 2 | -0.005062 | -0.961 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.006969 | -0.007 |
| w32 | 3 | 0.011588 | 0.065 |

