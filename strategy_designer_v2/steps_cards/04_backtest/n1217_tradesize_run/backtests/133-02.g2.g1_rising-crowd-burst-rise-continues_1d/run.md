# Backtest of 133-02.g2.g1_rising-crowd-burst-rise-continues_1d

- Plan: `../../../../03_test_plan/n1217_tradesize_run/plans/133-02.g2.g1_rising-crowd-burst-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 5 | 0.037404 | -4.876 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.005158 | -0.333 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.104485 | 4.687 |
| w16 | 16 | 0.016736 | 19.304 |
| w17 | 2 | -0.094503 | -14.096 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.02518 | -9.589 |
| w23 | 3 | -0.078572 | -6.943 |
| w24 | 11 | -0.129785 | -13.187 |
| w25 | 11 | 0.068231 | 20.622 |
| w26 | 1 | -0.03687 | -7.705 |
| w27 | 4 | 0.149915 | 1.397 |
| w28 | 2 | 0.121846 | -1.163 |
| w29 | 7 | -0.072749 | 2.44 |
| w30 | 8 | -0.134162 | -13.089 |
| w31 | 1 | -0.104551 | -5.419 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | 0.167211 | -10.963 |
| w18 | 7 | 0.013986 | -1.05 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.228108 | -6.401 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.111218 | 6.098 |
| w25 | 13 | 0.053483 | 15.261 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.038482 | -4.084 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 5 | 0.194203 | 38.14 |
| w7 | 6 | 0.004068 | -8.953 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | -0.083691 | 8.786 |
| w15 | 0 | None | 0.0 |
| w16 | 12 | 0.113601 | 29.851 |
| w17 | 2 | 0.034516 | -3.043 |
| w18 | 2 | 0.003071 | -8.072 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.139897 | 2.225 |
| w27 | 5 | 0.068126 | 42.026 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | 0.055152 | 173.148 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.045932 | 26.187 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | -0.07364 | -1.4 |
| w23 | 3 | -0.079624 | -10.148 |
| w24 | 3 | 0.037476 | 6.027 |
| w25 | 12 | -0.06938 | -10.556 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.134627 | -5.637 |
| w28 | 2 | -0.151007 | -4.492 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.073385 | -5.08 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.021214 | -1.052 |
| w23 | 0 | -0.039796 | 0.0 |
| w24 | 4 | -0.121344 | -1.76 |
| w25 | 14 | 0.154138 | 36.091 |
| w26 | 3 | -0.076723 | -0.096 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | 0.01828 | 0.097 |
| w16 | 17 | 0.057249 | 194.833 |
| w17 | 7 | 0.103804 | 9.911 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.073728 | -3.581 |
| w22 | 4 | 0.099237 | 0.39 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.105913 | 6.376 |
| w25 | 10 | 0.101067 | 52.655 |
| w26 | 6 | -0.018235 | -0.111 |
| w27 | 5 | -0.09024 | 2.096 |
| w28 | 3 | 0.033253 | 0.413 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.013283 | -14.203 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 15 | 0.110208 | 83.788 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | 0.030444 | 4.336 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.057152 | -0.201 |
| w23 | 16 | 0.05373 | 8.234 |
| w24 | 17 | -0.052879 | 26.05 |
| w25 | 10 | 0.144821 | 30.839 |
| w26 | 5 | -0.238729 | -19.079 |
| w27 | 16 | 0.341447 | 133.151 |
| w28 | 10 | -0.131994 | -0.672 |
| w29 | 19 | -0.041617 | 31.27 |
| w30 | 5 | -0.078136 | -10.782 |
| w31 | 7 | -0.044702 | 3.712 |
| w32 | 10 | 0.109886 | 19.561 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.027624 | -2.914 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.145409 | 32.029 |
| w25 | 6 | 0.030409 | 17.425 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.072042 | 0.082 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.064323 | 0.902 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 6 | -0.139222 | -10.801 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.012697 | -7.176 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | 0.024113 | -0.815 |
| w15 | 12 | 0.094291 | 79.304 |
| w16 | 8 | -0.017475 | 79.411 |
| w17 | 0 | 0.060277 | 0.0 |
| w18 | 2 | -0.103808 | 2.359 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.049479 | 0.0 |
| w22 | 2 | -0.025011 | -2.761 |
| w23 | 11 | -0.076565 | -5.834 |
| w24 | 4 | -0.192031 | -7.072 |
| w25 | 1 | -0.231377 | -1.091 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.086526 | 14.454 |
| w28 | 5 | -0.139936 | -11.148 |
| w29 | 1 | -0.027111 | -1.601 |
| w30 | 6 | -0.063835 | -16.09 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.444745 | -9.087 |
| w18 | 6 | -0.134492 | -13.007 |
| w19 | 2 | 0.117407 | -2.098 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.128889 | 1.39 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.017409 | -6.47 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.058389 | 0.732 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.120389 | -5.003 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.022967 | 0.811 |
| w25 | 19 | -0.057565 | 36.534 |
| w26 | 6 | -0.001736 | 1.14 |
| w27 | 5 | 0.055396 | -3.305 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.05966 | -7.976 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.010972 | 0.444 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.041189 | 7.441 |
| w25 | 7 | -0.275083 | -14.812 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25201 coin-days, 3032 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 61 of 393 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 27.4 % | 174 | 28.5 | 39.7 | 2954 | 0.285 % |
| choppy | 23.6 % | 232 | 22.0 | 25.6 | 78 | 0.185 % |
| falling | 49.0 % | 194 | 63.0 | 63.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 24 of 339 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.0 % | 188 | 54.5 | 60.3 | 901 | 0.193 % |
| agitated | 28.8 % | 145 | 41.0 | 50.0 | 1154 | 0.372 % |
| unknown | 26.2 % | 213 | 19.0 | 31.0 | 977 | 0.260 % |

**Regime**: false changes 56 of 610 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.9 % | 82 | 18.0 | 24.4 | 874 | 0.187 % |
| rising agitated | 11.8 % | 90 | 26.0 | 33.0 | 1143 | 0.377 % |
| choppy calm | 10.3 % | 121 | 19.0 | 21.5 | 27 | 0.414 % |
| choppy agitated | 6.5 % | 86 | 19.0 | 19.0 | 11 | -0.127 % |
| falling calm | 26.8 % | 146 | 31.0 | 46.2 | 0 | - |
| falling agitated | 10.5 % | 79 | 31.0 | 33.5 | 0 | - |
| unknown | 26.2 % | 213 | 19.0 | 31.0 | 977 | 0.260 % |
