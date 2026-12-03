# Backtest of 036-02.g1_falling-agitated-rally-fades_1d

- Plan: `../../../../03_test_plan/b23_proof_run/plans/036-02.g1_falling-agitated-rally-fades_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ADA, ZEC, INJ, FIL, DOGE, CRV, AAVE, GRT, ETH, TRX, LTC as BCHUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, CRVUSD, AAVEUSD, GRTUSD, ETHUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | 0.147754 | 0.223 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.019986 | -4.864 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 9 | -0.039093 | 4.189 |
| w21 | 3 | 0.150882 | 0.416 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.039842 | -2.114 |
| w28 | 3 | -0.043784 | -8.349 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.009434 | -0.14 |
| w32 | 3 | -0.377585 | -52.984 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | -0.07035 | 2.647 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.004628 | 2.781 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.029401 | -1.097 |
| w29 | 2 | -0.019789 | -4.212 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.122173 | -8.353 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.050352 | -3.181 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.015702 | -4.072 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | 0.013271 | -2.156 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.038273 | 0.453 |
| w26 | 3 | 0.011708 | -2.216 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.08358 | 0.245 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.000418 | -0.332 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 1 | 0.030988 | 5.259 |
| w27 | 1 | 0.035617 | 2.433 |
| w28 | 4 | 0.001751 | -6.225 |
| w29 | 4 | 0.042239 | -12.947 |
| w30 | 4 | 0.00453 | -0.955 |
| w31 | 2 | -0.139867 | -6.838 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.082017 | 4.531 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.192358 | 0.882 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.593868 | -38.826 |
| w31 | 4 | -0.045555 | 2.002 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.000646 | 6.042 |
| w27 | 1 | 0.034161 | 0.641 |
| w28 | 3 | 0.046445 | -4.025 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.023571 | -2.65 |
| w26 | 17 | -0.048937 | -4.634 |
| w27 | 2 | 0.081381 | 5.506 |
| w28 | 2 | -0.028223 | -0.846 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.029493 | -1.444 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.070539 | -1.641 |
| w29 | 2 | -0.037573 | -5.215 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.13706 | 1.029 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 2 | 0.004158 | -0.094 |
| w10 | 8 | 0.085485 | 1.71 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.061936 | 0.25 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | -0.011504 | -10.681 |
| w21 | 1 | 0.003875 | -0.085 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.03197 | 1.259 |
| w28 | 3 | 0.104355 | 0.045 |
| w29 | 4 | -0.074948 | -9.989 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | 0.092863 | 11.159 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.05256 | -0.038 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.063905 | 1.658 |
| w14 | 2 | 0.175379 | 1.171 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.010804 | -1.401 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | 0.046432 | 2.004 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.034792 | 5.122 |
| w24 | 1 | 0.035514 | -0.049 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.043374 | 4.252 |
| w28 | 4 | 0.04735 | -5.184 |
| w29 | 2 | -0.028525 | -10.091 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21552 coin-days, 390 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 43 of 327 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.4 % | 148 | 35.5 | 47.2 | 0 | - |
| choppy | 22.4 % | 194 | 21.5 | 24.9 | 10 | 2.451 % |
| falling | 45.2 % | 162 | 59.5 | 60.1 | 380 | -0.417 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 35 of 334 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.9 % | 163 | 60.0 | 60.7 | 0 | - |
| agitated | 34.7 % | 145 | 41.0 | 51.6 | 389 | -0.346 % |
| unknown | 19.4 % | 203 | 19.0 | 20.6 | 1 | 0.618 % |

**Regime**: false changes 60 of 592 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.7 % | 83 | 19.0 | 27.8 | 0 | - |
| rising agitated | 15.4 % | 91 | 27.0 | 36.5 | 0 | - |
| choppy calm | 10.4 % | 111 | 19.0 | 20.1 | 0 | - |
| choppy agitated | 7.6 % | 75 | 21.0 | 21.7 | 10 | 2.451 % |
| falling calm | 24.8 % | 122 | 29.0 | 43.9 | 0 | - |
| falling agitated | 11.7 % | 84 | 26.5 | 30.1 | 379 | -0.420 % |
| unknown | 19.4 % | 203 | 19.0 | 20.6 | 1 | 0.618 % |
