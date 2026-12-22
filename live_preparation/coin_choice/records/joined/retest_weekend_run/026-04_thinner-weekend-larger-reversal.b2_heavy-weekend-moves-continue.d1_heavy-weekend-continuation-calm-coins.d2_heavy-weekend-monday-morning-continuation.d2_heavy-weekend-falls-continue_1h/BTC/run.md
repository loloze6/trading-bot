# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | -0.025452 | -1.547 |
| w2 | 2 | 0.002754 | 0.054 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | 0.024254 | 0.0 |
| w5 | 2 | -0.023459 | -3.117 |
| w6 | 3 | -0.009025 | -4.46 |
| w7 | 0 | -0.01408 | 0.0 |
| w8 | 2 | 0.020831 | -0.458 |
| w9 | 2 | -0.035047 | 0.004 |
| w10 | 2 | -0.029281 | -1.592 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.010568 | 4.139 |
| w14 | 2 | -0.019501 | -1.085 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | -0.018782 | -1.591 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.033751 | 1.817 |
| w19 | 0 | 0.031536 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.008718 | -0.136 |
| w26 | 1 | 0.114146 | 12.006 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | 0.048453 | -4.92 |
| w29 | 2 | 0.001895 | -0.641 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.033896 | -2.015 |
| w32 | 0 | None | 0.0 |

