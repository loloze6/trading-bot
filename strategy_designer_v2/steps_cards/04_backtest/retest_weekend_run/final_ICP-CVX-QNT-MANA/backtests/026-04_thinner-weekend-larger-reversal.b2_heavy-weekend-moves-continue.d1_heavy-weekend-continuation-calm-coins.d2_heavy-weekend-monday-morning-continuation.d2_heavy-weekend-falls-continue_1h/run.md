# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | -0.008165 | 0.036 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.006972 | -0.739 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.01707 | -1.549 |
| w26 | 3 | 0.063417 | 7.156 |
| w27 | 2 | 0.009192 | -1.158 |
| w28 | 2 | 0.063877 | -2.229 |
| w29 | 4 | 0.006202 | 1.64 |
| w30 | 2 | -0.001479 | 2.789 |
| w31 | 7 | -0.005089 | -1.363 |
| w32 | 1 | 0.028754 | -0.318 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | 0.027155 | 7.368 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.031948 | 3.902 |
| w24 | 6 | 0.01785 | 1.152 |
| w25 | 2 | 0.037276 | -0.785 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.006302 | 0.593 |
| w28 | 5 | 0.058916 | 1.101 |
| w29 | 1 | 0.018627 | 0.637 |
| w30 | 2 | 0.00624 | -0.333 |
| w31 | 2 | -0.050078 | -4.69 |
| w32 | 0 | None | 0.0 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.011583 | 0.781 |
| w24 | 4 | -0.030679 | -1.17 |
| w25 | 2 | 0.039873 | -0.54 |
| w26 | 3 | 0.053718 | 8.852 |
| w27 | 4 | 0.005563 | -4.579 |
| w28 | 7 | 0.033992 | 0.624 |
| w29 | 2 | 0.026518 | -0.26 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.031977 | 0.111 |
| w32 | 7 | -0.013595 | -3.459 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | 0.005344 | 1.375 |
| w17 | 2 | 0.021557 | -1.079 |
| w18 | 1 | 0.047701 | 1.62 |
| w19 | 1 | 0.040507 | 2.604 |
| w20 | 4 | 0.016589 | 4.353 |
| w21 | 4 | -0.018966 | -0.882 |
| w22 | 2 | 0.001 | 0.039 |
| w23 | 2 | -0.000429 | -0.649 |
| w24 | 0 | -0.010082 | 0.0 |
| w25 | 2 | 0.033237 | -1.732 |
| w26 | 1 | 0.08992 | 7.558 |
| w27 | 2 | 0.007827 | 0.211 |
| w28 | 3 | 0.098196 | 0.736 |
| w29 | 2 | 0.000909 | -1.482 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.011064 | -0.7 |
| w32 | 6 | -0.017134 | 0.206 |

