# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 3 | -0.053142 | 10.486 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.042064 | 24.502 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.10602 | -3.928 |
| w30 | 7 | -0.027145 | -2.369 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | -0.144176 | -27.041 |

- CVXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 7 | -0.041672 | 2.251 |
| w24 | 14 | -0.032655 | -3.101 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.191718 | 54.551 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.105539 | 20.655 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | 0.090225 | 31.488 |

- QNTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 24 | -0.140326 | -12.992 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.174892 | -4.118 |
| w30 | 19 | -0.110179 | -14.492 |
| w31 | 0 | None | 0.0 |
| w32 | 24 | -0.202428 | -26.518 |

- MANAUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 18 | -0.099883 | 1.977 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.040954 | 8.832 |
| w24 | 1 | -0.099762 | -9.193 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.094166 | 17.369 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | -0.120232 | -14.803 |
| w30 | 14 | -0.03908 | -14.379 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

