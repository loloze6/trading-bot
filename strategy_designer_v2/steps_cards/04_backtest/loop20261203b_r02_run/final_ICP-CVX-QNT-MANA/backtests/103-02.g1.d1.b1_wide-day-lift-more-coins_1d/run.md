# Backtest of 103-02.g1.d1.b1_wide-day-lift-more-coins_1d

- Plan: `../../../../../03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.b1_wide-day-lift-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.014306 | 14.675 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 19 | 0.050464 | 8.058 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.083054 | -12.049 |
| w30 | 2 | 0.052137 | 0.836 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | -0.13769 | -20.107 |

- CVXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | 0.00482 | -1.698 |
| w24 | 15 | 0.077466 | -8.027 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.129644 | 10.621 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.074309 | 8.01 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | 0.095175 | 25.468 |

- QNTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 22 | 0.062734 | 8.854 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.055998 | 1.493 |
| w30 | 13 | 0.154333 | 30.84 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | -0.04482 | -8.997 |

- MANAUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 17 | 0.070291 | -4.556 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.032673 | -0.603 |
| w24 | 9 | 0.036242 | 11.238 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.014797 | 2.838 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.074006 | 8.777 |
| w30 | 17 | 0.05629 | -3.206 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

