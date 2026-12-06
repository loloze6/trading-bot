# Backtest of 103-02.d1.e1_wide-day-three-day-rise_1d

- Plan: `../../../../03_test_plan/loop20261203b_r03_run/plans/103-02.d1.e1_wide-day-three-day-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH as XRPUSD, TRXUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, CRVUSD, ADAUSD, AAVEUSD, FILUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 10 | -0.298012 | -15.899 |
| w16 | 53 | -0.015608 | 46.795 |
| w17 | 34 | -0.084827 | -11.986 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.11902 | -0.019 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.104073 | -1.734 |
| w26 | 4 | -0.026605 | -1.163 |
| w27 | 18 | -0.170667 | -11.908 |
| w28 | 64 | -0.064939 | -0.034 |
| w29 | 19 | 0.037942 | 6.994 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 12 | -0.023854 | 1.008 |
| w23 | 12 | 0.007021 | 1.953 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.176153 | -12.198 |
| w26 | 13 | -0.161701 | -12.739 |
| w27 | 60 | 0.08941 | 71.353 |
| w28 | 75 | -0.050404 | 1.869 |
| w29 | 12 | 0.090682 | 15.343 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | -0.008223 | 1.811 |
| w15 | 30 | -0.09012 | -3.375 |
| w16 | 66 | 0.110008 | 78.602 |
| w17 | 20 | -0.133501 | -11.417 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 53 | -0.053834 | 1.093 |
| w27 | 8 | 0.008553 | 0.395 |
| w28 | 48 | -0.056013 | 3.799 |
| w29 | 38 | -0.103926 | -18.38 |
| w30 | 33 | -0.044434 | 7.016 |
| w31 | 23 | -0.039784 | -3.105 |
| w32 | 3 | -0.028992 | 3.507 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 20 | -0.101364 | -7.104 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 17 | -0.027256 | 4.605 |
| w25 | 68 | 0.159765 | 39.141 |
| w26 | 28 | 0.029411 | -3.04 |
| w27 | 2 | -0.084221 | -1.546 |
| w28 | 13 | 0.02446 | 1.355 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | -0.078975 | -6.219 |
| w22 | 6 | 0.084542 | 6.193 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 34 | -0.065717 | -0.807 |
| w26 | 30 | 0.061795 | -3.224 |
| w27 | 20 | -0.19025 | -9.181 |
| w28 | 31 | -0.020444 | -10.564 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | -0.21364 | -17.91 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.028469 | 1.056 |
| w28 | 25 | -0.164977 | -16.195 |
| w29 | 17 | 0.006248 | 0.663 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 68 | 0.076743 | -6.565 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.094112 | 0.045 |
| w28 | 39 | -0.040977 | -9.192 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 18 | -0.323582 | -22.935 |
| w26 | 0 | None | 0.0 |
| w27 | 75 | 0.066617 | 58.505 |
| w28 | 33 | -0.00041 | -8.525 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 54 | 0.071065 | 11.86 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.05537 | -0.954 |
| w28 | 21 | -0.024497 | -1.477 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.050522 | -0.344 |
| w25 | 72 | 0.13193 | 8.65 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.182587 | -11.194 |
| w28 | 21 | -0.077465 | -0.13 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 30 | 0.034769 | 12.97 |
| w15 | 42 | 0.053032 | 34.099 |
| w16 | 63 | -0.149691 | 30.588 |
| w17 | 45 | -0.052304 | -3.353 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 79 | 0.077563 | 21.928 |
| w26 | 41 | -0.00105 | -5.009 |
| w27 | 2 | -0.045822 | -0.645 |
| w28 | 21 | -0.010957 | -8.179 |
| w29 | 8 | -0.097228 | -0.087 |
| w30 | 6 | -0.206574 | -11.655 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

19604 coin-days, 2839 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 45 of 301 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 132 | 35.5 | 47.9 | 2804 | 0.065 % |
| choppy | 23.7 % | 183 | 21.0 | 25.4 | 35 | 1.135 % |
| falling | 44.0 % | 147 | 61.0 | 58.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 282 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 147 | 67.0 | 65.0 | 0 | - |
| agitated | 32.8 % | 127 | 41.0 | 50.6 | 2822 | 0.074 % |
| unknown | 18.4 % | 169 | 19.0 | 21.4 | 17 | 0.720 % |

**Regime**: false changes 61 of 534 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.2 % | 80 | 22.0 | 30.0 | 0 | - |
| rising agitated | 14.5 % | 75 | 27.0 | 37.9 | 2787 | 0.060 % |
| choppy calm | 12.3 % | 109 | 19.0 | 22.1 | 0 | - |
| choppy agitated | 7.4 % | 73 | 19.0 | 19.8 | 35 | 1.135 % |
| falling calm | 24.2 % | 117 | 30.0 | 40.6 | 0 | - |
| falling agitated | 10.9 % | 72 | 22.5 | 29.7 | 0 | - |
| unknown | 18.4 % | 169 | 19.0 | 21.4 | 17 | 0.720 % |
