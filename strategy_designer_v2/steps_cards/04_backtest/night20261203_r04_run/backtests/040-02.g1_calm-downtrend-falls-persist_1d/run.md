# Backtest of 040-02.g1_calm-downtrend-falls-persist_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/040-02.g1_calm-downtrend-falls-persist_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 42 | -0.001709 | -1.872 |
| w9 | 42 | 0.099837 | 49.795 |
| w10 | 6 | -0.027807 | -2.79 |
| w11 | 0 | None | 0.0 |
| w12 | 18 | -0.378521 | -39.366 |
| w13 | 11 | -0.046481 | -5.045 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 39 | 0.002855 | -1.009 |
| w20 | 5 | 0.149082 | 16.747 |
| w21 | 25 | 0.071964 | 13.911 |
| w22 | 0 | 0.006236 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.110839 | 3.806 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.236367 | -15.424 |
| w31 | 11 | 0.108405 | 17.964 |
| w32 | 18 | -0.168049 | -5.697 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.140551 | 0.164 |
| w19 | 56 | 0.133818 | 30.777 |
| w20 | 2 | 0.158208 | 5.663 |
| w21 | 59 | -0.0415 | 7.211 |
| w22 | 13 | -0.32696 | -24.729 |
| w23 | 20 | -0.05498 | -7.277 |
| w24 | 13 | 0.074169 | -4.064 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.035107 | 9.233 |
| w27 | 13 | 0.004039 | -21.93 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.104792 | -9.583 |
| w30 | 19 | 0.014278 | 8.321 |
| w31 | 21 | -0.098437 | -6.862 |
| w32 | 47 | 0.180574 | 48.669 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 37 | -0.028924 | 2.502 |
| w13 | 4 | -0.093459 | -6.018 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.077571 | -5.503 |
| w19 | 19 | 0.126496 | 11.761 |
| w20 | 0 | None | 0.0 |
| w21 | 24 | -0.033162 | -7.714 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.098817 | -11.233 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 10 | 0.03173 | -3.933 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 22 | -0.004048 | 0.465 |
| w31 | 29 | -0.018062 | 2.773 |
| w32 | 34 | 0.054447 | -11.938 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 26 | 0.03915 | -19.739 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.063413 | 9.202 |
| w27 | 25 | 0.027125 | -8.535 |
| w28 | 0 | None | 0.0 |
| w29 | 47 | -0.155334 | -28.864 |
| w30 | 12 | 0.078356 | 19.772 |
| w31 | 6 | -0.194162 | -7.381 |
| w32 | 42 | -0.04076 | -25.037 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | -0.01613 | -1.593 |
| w22 | 4 | 0.017198 | -0.863 |
| w23 | 29 | -0.105978 | -11.889 |
| w24 | 21 | 0.052387 | -5.229 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.105736 | -8.141 |
| w30 | 17 | -0.069126 | -1.627 |
| w31 | 44 | -0.084908 | -8.937 |
| w32 | 55 | 0.035291 | 9.33 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 23 | 0.046804 | -14.229 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.093273 | 13.173 |
| w27 | 26 | 0.010462 | -9.009 |
| w28 | 4 | -0.135016 | -4.543 |
| w29 | 27 | -0.105741 | -23.174 |
| w30 | 47 | -0.001493 | 6.582 |
| w31 | 43 | -0.113944 | -0.732 |
| w32 | 65 | 0.131128 | 22.104 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 11 | -0.076097 | -9.215 |
| w14 | 5 | 0.002683 | -0.629 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 48 | 0.004841 | 16.672 |
| w21 | 0 | -0.131555 | 0.0 |
| w22 | 0 | -0.289955 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.050343 | -7.064 |
| w26 | 6 | 0.041509 | -5.162 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.083294 | -7.732 |
| w30 | 20 | -0.035392 | 1.833 |
| w31 | 5 | 0.26555 | 29.418 |
| w32 | 47 | 0.052726 | 5.71 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 22 | -0.043049 | -10.808 |
| w22 | 21 | 0.024276 | 3.706 |
| w23 | 49 | 0.071144 | 32.723 |
| w24 | 26 | 0.069095 | -13.854 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.065551 | 8.596 |
| w27 | 26 | 0.073205 | -7.637 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.107238 | -8.887 |
| w30 | 30 | -0.004201 | 6.434 |
| w31 | 45 | -0.048218 | -7.612 |
| w32 | 15 | -0.022777 | 2.571 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 9 | 0.067633 | 3.321 |
| w27 | 20 | -0.014531 | -6.195 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.11863 | -3.024 |
| w30 | 0 | None | 0.0 |
| w31 | 42 | -0.060793 | -7.083 |
| w32 | 2 | -0.059003 | -2.413 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.071036 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 47 | -0.041343 | 10.665 |
| w9 | 47 | 0.065847 | 26.046 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 45 | 0.073414 | 17.003 |
| w13 | 13 | -0.072617 | -13.034 |
| w14 | 9 | 0.047231 | 2.361 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.001586 | -1.638 |
| w19 | 55 | 0.082922 | 20.283 |
| w20 | 8 | 0.068287 | 20.568 |
| w21 | 34 | -0.068324 | -18.507 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.193739 | -14.209 |
| w25 | 10 | 0.003418 | -2.082 |
| w26 | 9 | 0.264287 | 26.1 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.124382 | -8.104 |
| w30 | 0 | None | 0.0 |
| w31 | 41 | -0.192798 | -14.25 |
| w32 | 44 | 0.044856 | 19.033 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 7 | 0.043025 | 6.102 |
| w20 | 38 | 0.079795 | 5.233 |
| w21 | 20 | -0.059299 | -13.338 |
| w22 | 3 | -0.024799 | -2.171 |
| w23 | 50 | -0.007816 | 7.681 |
| w24 | 24 | 0.052162 | -12.075 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.08371 | 21.214 |
| w27 | 11 | 0.039405 | -0.06 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.157728 | -12.178 |
| w30 | 1 | 0.500668 | 12.523 |
| w31 | 35 | 0.083165 | 4.887 |
| w32 | 40 | -0.158542 | -26.23 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 3463 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 6 | -0.612 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 3457 | 0.023 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 3434 | 0.023 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 29 | -0.047 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 6 | -0.612 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 3428 | 0.024 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 29 | -0.047 % |
