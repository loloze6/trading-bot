# Backtest of 107-02.e2.e2.e1_quiet-recent-swing-short-rise_1d

- Plan: `../../../../03_test_plan/loop20261206_r02_run/plans/107-02.e2.e2.e1_quiet-recent-swing-short-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | 0.040305 | 15.011 |
| w2 | 6 | 0.046742 | 16.131 |
| w3 | 13 | 0.083018 | 92.264 |
| w4 | 2 | 0.179195 | -5.993 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.058747 | -1.509 |
| w11 | 2 | 0.152877 | 27.596 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.068964 | -7.871 |
| w14 | 9 | 0.069794 | 34.911 |
| w15 | 14 | -0.086268 | 47.749 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.146497 | -17.513 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.101014 | 23.887 |
| w23 | 23 | -0.101824 | -22.788 |
| w24 | 3 | -0.048919 | 1.38 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.143815 | -2.43 |
| w28 | 7 | -0.014666 | -5.359 |
| w29 | 11 | 0.013233 | 12.075 |
| w30 | 10 | 0.073212 | 5.398 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 771 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.102211 | -1.565 |
| w30 | 7 | -0.006169 | -9.755 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 771 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.160951 | -5.362 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.174335 | 41.165 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.115864 | -4.959 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.179373 | -0.393 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.058224 | 1.961 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.245571 | 47.186 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 771 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | -0.126013 | -8.167 |
| w23 | 2 | 0.00291 | -7.509 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.038254 | -4.417 |
| w30 | 8 | -0.031913 | -8.896 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 771 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.129737 | 6.177 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 771 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.099062 | -10.855 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.136316 | 0.12 |
| w25 | 1 | -0.133826 | -1.999 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.010391 | -7.871 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 771 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | 0.030577 | 9.176 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.052748 | -5.492 |
| w14 | 3 | -0.007021 | -0.087 |
| w15 | 1 | -0.229451 | -2.714 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.203294 | -2.217 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.04835 | 4.998 |
| w22 | 19 | -0.108056 | -7.13 |
| w23 | 2 | -0.177933 | -16.449 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.083285 | -3.264 |
| w30 | 7 | 0.007489 | -9.937 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 771 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.031842 | -9.037 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 771 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 4 | -0.026497 | -6.427 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.293832 | -9.202 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 771 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | 0.007652 | -0.66 |
| w14 | 2 | -0.084512 | -4.699 |
| w15 | 1 | -0.35685 | -12.939 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.158129 | -12.247 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.087244 | 15.337 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.017381 | -0.558 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | 0.008009 | 9.811 |
| w30 | 13 | -0.077597 | -9.962 |
| w31 | 2 | -0.139309 | -15.883 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 771 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.03317 | -0.027 |
| w15 | 10 | 0.052474 | 43.084 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.020303 | -0.008 |
| w18 | 7 | -0.197533 | -12.959 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.006993 | 0.0 |
| w22 | 0 | -0.106882 | 0.0 |
| w23 | 0 | 0.17992 | 0.0 |
| w24 | 4 | -0.104182 | -4.571 |
| w25 | 1 | -0.109709 | -2.988 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.088359 | -2.269 |
| w30 | 5 | -0.034513 | -13.684 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 771 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | 0.227741 | 10.088 |
| w8 | 2 | -0.062682 | -6.346 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.061111 | -3.899 |
| w11 | 20 | 0.051075 | 21.867 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 8 | 0.142449 | 52.906 |
| w15 | 2 | 0.0035 | 2.539 |
| w16 | 2 | 0.322664 | 13.032 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | 0.036047 | 3.714 |
| w19 | 3 | -0.103524 | -13.691 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.055408 | 12.522 |
| w23 | 17 | -0.011529 | -16.38 |
| w24 | 0 | 0.16539 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.038589 | 1.142 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

26173 coin-days, 2448 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 399 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.6 % | 184 | 35.0 | 46.4 | 2299 | 0.086 % |
| choppy | 22.7 % | 237 | 21.0 | 25.1 | 149 | 0.068 % |
| falling | 44.7 % | 193 | 59.0 | 60.6 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 389 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 198 | 61.0 | 60.7 | 2344 | 0.073 % |
| agitated | 35.5 % | 177 | 44.0 | 52.5 | 0 | - |
| unknown | 18.6 % | 229 | 19.0 | 21.2 | 104 | 0.341 % |

**Regime**: false changes 66 of 698 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.7 % | 102 | 18.0 | 27.5 | 2218 | 0.085 % |
| rising agitated | 16.2 % | 113 | 27.0 | 37.5 | 0 | - |
| choppy calm | 10.5 % | 133 | 19.0 | 20.7 | 126 | -0.123 % |
| choppy agitated | 7.6 % | 96 | 19.5 | 20.8 | 0 | - |
| falling calm | 24.7 % | 145 | 30.0 | 44.6 | 0 | - |
| falling agitated | 11.7 % | 95 | 31.0 | 32.1 | 0 | - |
| unknown | 18.6 % | 229 | 19.0 | 21.2 | 104 | 0.341 % |
