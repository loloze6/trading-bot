# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.148586 | 14.618 |
| w25 | 30 | -0.046003 | -7.969 |
| w26 | 2 | 0.013849 | -0.705 |
| w27 | 13 | -0.096747 | -6.346 |
| w28 | 4 | 0.130058 | 3.303 |
| w29 | 0 | None | 0.0 |
| w30 | 24 | -0.001482 | -3.329 |
| w31 | 14 | -0.123491 | -6.981 |
| w32 | 8 | -0.133982 | -6.728 |

- CVXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.007216 | -0.23 |
| w25 | 32 | 0.024469 | -4.702 |
| w26 | 33 | 0.046718 | 3.592 |
| w27 | 17 | 0.003223 | 4.442 |
| w28 | 7 | -0.103386 | -6.746 |
| w29 | 4 | 0.039767 | 1.912 |
| w30 | 9 | 0.009508 | -1.022 |
| w31 | 6 | 0.053769 | 1.892 |
| w32 | 3 | -0.088081 | -1.371 |

- QNTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 4 | 6e-05 | -0.111 |
| w25 | 37 | 0.189684 | 13.785 |
| w26 | 0 | None | 0.0 |
| w27 | 25 | -0.016407 | 1.053 |
| w28 | 26 | -0.044043 | -9.468 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.026031 | -0.497 |
| w31 | 12 | 0.085961 | 3.113 |
| w32 | 0 | None | 0.0 |

- MANAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.016193 | 0.051 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.176287 | 9.33 |
| w21 | 10 | 0.190898 | 7.489 |
| w22 | 10 | 0.049766 | 3.691 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.066648 | -0.469 |
| w25 | 18 | -0.141476 | -20.204 |
| w26 | 1 | -0.07961 | -3.103 |
| w27 | 27 | -0.115788 | -9.709 |
| w28 | 12 | -0.021616 | -4.795 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.035426 | -4.176 |
| w31 | 20 | 0.017345 | -5.403 |
| w32 | 5 | -0.02815 | -1.94 |

