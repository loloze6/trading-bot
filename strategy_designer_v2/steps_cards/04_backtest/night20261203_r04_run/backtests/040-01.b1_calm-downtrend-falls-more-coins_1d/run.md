# Backtest of 040-01.b1_calm-downtrend-falls-more-coins_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/040-01.b1_calm-downtrend-falls-more-coins_1d.md`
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
| w8 | 45 | -0.008193 | -2.527 |
| w9 | 45 | 0.076232 | 42.881 |
| w10 | 8 | -0.047521 | -4.769 |
| w11 | 0 | None | 0.0 |
| w12 | 19 | -0.336872 | -40.346 |
| w13 | 11 | -0.044294 | -5.337 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 44 | 0.005758 | 0.097 |
| w20 | 5 | 0.144343 | 16.243 |
| w21 | 29 | 0.079926 | 13.304 |
| w22 | 0 | 0.006236 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.109462 | 3.946 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.23482 | -13.555 |
| w31 | 10 | 0.118334 | 20.824 |
| w32 | 22 | -0.159889 | -10.237 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.173332 | -1.437 |
| w19 | 51 | 0.143387 | 34.125 |
| w20 | 2 | 0.143601 | 4.804 |
| w21 | 49 | -0.012312 | 13.939 |
| w22 | 12 | -0.321089 | -27.011 |
| w23 | 16 | 0.003622 | -0.551 |
| w24 | 15 | 0.075966 | -5.437 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.035266 | 7.014 |
| w27 | 13 | 0.008858 | -21.032 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.085004 | -9.56 |
| w30 | 20 | 0.010198 | 7.163 |
| w31 | 22 | -0.101988 | -7.606 |
| w32 | 49 | 0.197616 | 55.884 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 37 | -0.049414 | -0.46 |
| w13 | 4 | -0.089373 | -6.541 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.072109 | -4.922 |
| w19 | 20 | 0.122578 | 11.084 |
| w20 | 0 | None | 0.0 |
| w21 | 31 | 0.004562 | -4.236 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.087831 | -8.898 |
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
| w24 | 9 | 0.040057 | -2.936 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 22 | -0.013891 | 1.791 |
| w31 | 30 | -0.024702 | 0.474 |
| w32 | 37 | 0.072714 | -9.465 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 25 | 0.044491 | -19.595 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.059186 | 10.457 |
| w27 | 25 | 0.026759 | -10.274 |
| w28 | 0 | None | 0.0 |
| w29 | 42 | -0.139906 | -25.56 |
| w30 | 11 | 0.07973 | 22.781 |
| w31 | 6 | -0.195626 | -6.357 |
| w32 | 40 | -0.081067 | -28.284 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | -0.017977 | -2.321 |
| w22 | 4 | 0.017064 | -0.769 |
| w23 | 35 | -0.088478 | -14.916 |
| w24 | 25 | 0.05069 | -7.789 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.093908 | -9.061 |
| w30 | 18 | -0.069282 | -3.275 |
| w31 | 48 | -0.085885 | -9.691 |
| w32 | 53 | 0.011485 | 5.71 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 24 | 0.043718 | -14.542 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.097597 | 12.911 |
| w27 | 26 | 0.011498 | -10.04 |
| w28 | 2 | -0.127132 | -2.325 |
| w29 | 27 | -0.100963 | -25.332 |
| w30 | 44 | 0.018496 | 2.777 |
| w31 | 46 | -0.112733 | -3.935 |
| w32 | 65 | 0.115343 | 19.306 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 11 | -0.074204 | -7.291 |
| w14 | 5 | -0.000287 | -1.07 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 48 | 0.059 | 29.044 |
| w21 | 0 | -0.136164 | 0.0 |
| w22 | 0 | -0.297485 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.046092 | -6.62 |
| w26 | 6 | 0.047071 | -2.523 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.067279 | -8.373 |
| w30 | 20 | -0.028193 | 1.634 |
| w31 | 7 | 0.287777 | 27.428 |
| w32 | 45 | 0.047858 | 5.427 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 24 | -0.053422 | -12.782 |
| w22 | 20 | 0.027076 | 3.909 |
| w23 | 54 | 0.077652 | 28.129 |
| w24 | 27 | 0.070298 | -14.302 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.060846 | 7.298 |
| w27 | 26 | 0.075064 | -8.273 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.118989 | -9.458 |
| w30 | 32 | -0.003283 | 6.137 |
| w31 | 46 | -0.052081 | -8.038 |
| w32 | 16 | -0.009858 | 3.888 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 9 | 0.072132 | 4.446 |
| w27 | 19 | 0.001142 | -4.627 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.122518 | -3.259 |
| w30 | 0 | None | 0.0 |
| w31 | 42 | -0.076903 | -9.536 |
| w32 | 2 | -0.059003 | -2.318 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.065875 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 50 | -0.031562 | 13.109 |
| w9 | 49 | 0.079596 | 31.448 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 46 | 0.080579 | 19.155 |
| w13 | 12 | -0.0738 | -12.478 |
| w14 | 8 | 0.051228 | 3.359 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.002397 | -1.753 |
| w19 | 50 | 0.08992 | 23.37 |
| w20 | 8 | 0.05799 | 19.652 |
| w21 | 35 | -0.094273 | -23.777 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.203926 | -16.193 |
| w25 | 10 | 0.000895 | -2.128 |
| w26 | 9 | 0.271605 | 24.378 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.125956 | -10.922 |
| w30 | 0 | None | 0.0 |
| w31 | 39 | -0.179215 | -13.622 |
| w32 | 45 | 0.036449 | 18.361 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | 0.056499 | 7.06 |
| w20 | 36 | 0.071061 | 4.618 |
| w21 | 19 | -0.048525 | -14.865 |
| w22 | 3 | -0.025645 | -2.397 |
| w23 | 48 | -0.000528 | 8.46 |
| w24 | 22 | 0.044708 | -13.056 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.083677 | 19.52 |
| w27 | 11 | 0.039223 | -0.133 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.167224 | -14.767 |
| w30 | 1 | 0.500668 | 15.741 |
| w31 | 39 | 0.07273 | 2.815 |
| w32 | 39 | -0.105975 | -25.561 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 3492 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 5 | -0.638 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 3487 | 0.021 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 3463 | 0.022 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 29 | -0.232 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 5 | -0.638 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 3458 | 0.023 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 29 | -0.232 % |
