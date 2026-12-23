# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.041937 | 7.414 |
| w21 | 2 | -0.000172 | 0.102 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.009932 | 2.895 |
| w24 | 4 | -0.00733 | -0.183 |
| w25 | 2 | 0.025814 | -0.957 |
| w26 | 1 | 0.000302 | 0.155 |
| w27 | 0 | 0.034427 | 0.0 |
| w28 | 7 | 0.060409 | -9.127 |
| w29 | 4 | 0.000944 | -0.887 |
| w30 | 2 | -0.000403 | 2.503 |
| w31 | 7 | -0.039088 | -2.845 |
| w32 | 5 | 0.003679 | -0.16 |

