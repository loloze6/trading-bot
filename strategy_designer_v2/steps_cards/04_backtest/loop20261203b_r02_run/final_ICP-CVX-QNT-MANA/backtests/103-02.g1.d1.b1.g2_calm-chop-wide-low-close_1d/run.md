# Backtest of 103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d

- Plan: `../../../../../03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 10 | 0.07424 | 27.039 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | 0.098184 | 16.565 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.06342 | -0.406 |
| w30 | 2 | 0.052137 | 4.137 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | -0.138889 | -19.445 |

- CVXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 6 | 0.009496 | -2.077 |
| w24 | 14 | 0.091749 | -3.076 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.032844 | 2.539 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.027562 | -3.22 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 25 | 0.059845 | 4.9 |

- QNTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 29 | 0.040394 | 11.695 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.056193 | 9.908 |
| w30 | 15 | 0.109285 | 25.343 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | -0.101981 | -21.004 |

- MANAUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 20 | 0.099184 | 0.214 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.022464 | -8.304 |
| w24 | 12 | 0.01665 | 11.295 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.02412 | -1.504 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | 0.027244 | 4.762 |
| w30 | 15 | 0.063742 | -2.491 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

