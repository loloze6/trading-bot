# Backtest of 133-02.e2.e3_heavy-down-day-absorbed_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/133-02.e2.e3_heavy-down-day-absorbed_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 16 | -0.130147 | -0.855 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 9 | -0.00053 | -1.463 |
| w15 | 29 | 0.028324 | 82.094 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.037555 | 0.394 |
| w18 | 19 | 0.038692 | -12.522 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.192617 | 0.0 |
| w22 | 0 | -0.037902 | 0.0 |
| w23 | 0 | 0.098891 | 0.0 |
| w24 | 26 | 0.157434 | -1.681 |
| w25 | 3 | -0.057795 | -7.469 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | -0.071584 | -3.393 |
| w30 | 23 | -0.065379 | -7.484 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | -0.170097 | -0.247 |
| w16 | 5 | -0.076754 | 4.062 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | 0.190378 | 24.514 |
| w19 | 8 | -0.017577 | -3.038 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | 0.136714 | -1.037 |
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

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 27 | -0.013747 | -6.033 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 34 | 0.007495 | 21.797 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.077364 | 24.129 |
| w19 | 5 | 0.043151 | -3.548 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.170386 | -0.396 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.031445 | 38.939 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | 0.034812 | 11.629 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | -0.015991 | -6.526 |
| w23 | 5 | 0.05769 | -2.519 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.050393 | -1.791 |
| w30 | 13 | -0.032467 | -9.061 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.170256 | 0.948 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | 0.159863 | 6.669 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.041705 | -1.219 |
| w18 | 4 | -0.083549 | -6.45 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.079904 | -5.273 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | 0.100582 | 5.949 |
| w25 | 1 | -0.158269 | -6.32 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.013441 | -0.031 |
| w30 | 21 | -0.073118 | -7.328 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 8 | -0.215119 | 13.003 |
| w5 | 0 | None | 0.0 |
| w6 | 36 | 0.129225 | 81.886 |
| w7 | 14 | -0.141417 | -13.865 |
| w8 | 2 | 0.016129 | -0.403 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | -0.044859 | -1.598 |
| w11 | 52 | -0.008211 | 34.869 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.052263 | -1.079 |
| w14 | 31 | 0.061444 | 50.76 |
| w15 | 5 | -0.098638 | -21.877 |
| w16 | 2 | 0.074436 | 7.531 |
| w17 | 0 | None | 0.0 |
| w18 | 64 | 0.134609 | 25.447 |
| w19 | 3 | -0.069069 | -13.885 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 41 | 0.096419 | 16.708 |
| w23 | 67 | 0.048666 | -16.084 |
| w24 | 18 | 0.144542 | 13.111 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.05759 | 0.14 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 13 | 0.039952 | 10.242 |
| w2 | 19 | -0.096405 | 11.365 |
| w3 | 41 | -0.008553 | 64.617 |
| w4 | 4 | -0.176255 | -16.314 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | -0.075261 | -2.429 |
| w11 | 8 | 0.106187 | 29.993 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.038982 | -5.726 |
| w14 | 36 | 0.135052 | 54.456 |
| w15 | 49 | -0.11251 | 26.13 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | -0.056332 | -12.779 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 59 | -0.046805 | 11.565 |
| w23 | 67 | 0.123228 | -9.9 |
| w24 | 19 | 0.183345 | 21.513 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | 0.077325 | 8.213 |
| w28 | 12 | -0.060862 | -10.992 |
| w29 | 42 | 0.06173 | 7.76 |
| w30 | 20 | -0.015976 | -4.925 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 7 | -0.036737 | -0.555 |
| w11 | 32 | 0.06246 | 8.435 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.11132 | 2.496 |
| w14 | 8 | -0.004522 | -5.441 |
| w15 | 1 | -0.348555 | -10.184 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 36 | -0.113098 | -25.058 |
| w23 | 0 | None | 0.0 |
| w24 | 22 | 0.15674 | 18.29 |
| w25 | 1 | -0.118775 | -3.752 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.020134 | 1.245 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | 0.024377 | -0.81 |
| w30 | 28 | 0.023217 | 6.161 |
| w31 | 1 | -0.162102 | -4.865 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | 0.071068 | -2.813 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.113543 | 4.093 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.018055 | -0.214 |
| w30 | 18 | -0.01678 | -6.782 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 15 | 0.218466 | 3.989 |
| w25 | 2 | 0.113366 | 9.241 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.009574 | -0.434 |
| w30 | 19 | 0.05281 | -0.253 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.091556 | -1.143 |
| w23 | 56 | 0.011854 | 1.907 |
| w24 | 41 | 0.117934 | 51.442 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.067984 | -2.172 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.021347 | -3.085 |
| w30 | 16 | 0.053483 | -2.492 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.180828 | -10.375 |


## The regime (common/regime.md, A regime's measures)

26908 coin-days, 2573 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 398 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 185 | 35.0 | 48.2 | 2520 | 0.184 % |
| choppy | 21.8 % | 240 | 20.0 | 24.5 | 53 | 0.270 % |
| falling | 45.0 % | 194 | 63.0 | 62.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 399 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.6 % | 206 | 57.0 | 60.9 | 2538 | 0.177 % |
| agitated | 34.3 % | 179 | 45.0 | 51.6 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 35 | 0.868 % |

**Regime**: false changes 66 of 705 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.9 % | 109 | 20.0 | 29.4 | 2492 | 0.180 % |
| rising agitated | 15.2 % | 107 | 28.0 | 38.3 | 0 | - |
| choppy calm | 10.7 % | 136 | 19.0 | 21.2 | 46 | 0.009 % |
| choppy agitated | 6.7 % | 92 | 19.0 | 19.5 | 0 | - |
| falling calm | 24.0 % | 149 | 28.0 | 43.3 | 0 | - |
| falling agitated | 12.4 % | 98 | 31.0 | 34.2 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 35 | 0.868 % |
