# Backtest of 122-02.d1_concentrated-fall-of-real-size_1d

- Plan: `../../../../../03_test_plan/night20261210_c2b_run/plans/122-02.d1_concentrated-fall-of-real-size_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.037595 | -2.159 |
| w28 | 15 | 0.03577 | -4.236 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | 0.061343 | 26.307 |
| w31 | 39 | 0.106993 | 16.032 |
| w32 | 0 | None | 0.0 |

- CVXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.03615 | 0.777 |
| w26 | 22 | 0.174025 | 40.054 |
| w27 | 27 | -0.061564 | -10.706 |
| w28 | 29 | 0.073336 | 8.978 |
| w29 | 0 | None | 0.0 |
| w30 | 28 | 0.038164 | -0.029 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- QNTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 32 | 0.114657 | -9.81 |
| w27 | 4 | -0.073641 | -7.679 |
| w28 | 14 | 0.028238 | -2.75 |
| w29 | 2 | 0.101008 | 4.2 |
| w30 | 3 | 0.016435 | -2.734 |
| w31 | 9 | 0.10047 | 12.682 |
| w32 | 0 | None | 0.0 |

- MANAUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 24 | 0.088555 | 12.833 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 37 | -0.066364 | -23.575 |
| w27 | 0 | None | 0.0 |
| w28 | 27 | 0.119243 | 9.005 |
| w29 | 0 | None | 0.0 |
| w30 | 36 | -0.031591 | -15.252 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

