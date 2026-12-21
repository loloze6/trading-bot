# Backtest of 045-01_rising-market-late-week-gain_1d

- Plan: `../../../../../03_test_plan/replay_night7_panic_run/plans/045-01_rising-market-late-week-gain_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.101851 | -1.987 |
| w24 | 7 | 0.421808 | 103.148 |
| w25 | 18 | -0.079188 | -7.922 |
| w26 | 1 | 0.018855 | 0.08 |
| w27 | 4 | -0.072233 | -4.35 |
| w28 | 4 | 0.196157 | 6.818 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CVXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.109713 | -8.209 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.002548 | -0.27 |
| w25 | 6 | -0.166001 | -17.472 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.02649 | -0.636 |
| w28 | 3 | 0.015822 | 0.025 |
| w29 | 8 | -0.009642 | -1.087 |
| w30 | 1 | 0.011486 | -0.09 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- QNTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | -0.063258 | -3.723 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.171604 | 12.12 |
| w25 | 14 | -0.177816 | -23.908 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.09298 | 11.339 |
| w28 | 3 | 0.076014 | 2.026 |
| w29 | 9 | -0.089243 | -7.561 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- MANAUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.071057 | -1.006 |
| w18 | 8 | -0.026567 | 4.214 |
| w19 | 0 | -0.165418 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.058362 | -3.174 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.117713 | 14.592 |
| w25 | 12 | -0.090309 | -18.292 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.048579 | -2.227 |
| w28 | 4 | 0.104871 | 2.141 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

