# Backtest of 104-02.d1_stretch-with-close-near-low_1d

- Plan: `../../../../03_test_plan/loop20261203b_r03_run/plans/104-02.d1_stretch-with-close-near-low_1d.md`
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
| w15 | 6 | -0.37065 | -14.46 |
| w16 | 22 | -0.054926 | 35.09 |
| w17 | 21 | 0.048664 | -6.948 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.097212 | -0.016 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.080342 | -1.125 |
| w26 | 3 | -0.033156 | -1.064 |
| w27 | 13 | -0.119015 | -10.938 |
| w28 | 41 | 0.010127 | 1.187 |
| w29 | 11 | 0.128268 | 2.991 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 10 | 6.2e-05 | 3.401 |
| w23 | 4 | 0.054578 | 2.822 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.244459 | -9.447 |
| w26 | 9 | -0.091578 | -9.379 |
| w27 | 30 | -0.01716 | 13.599 |
| w28 | 55 | 0.098131 | 13.468 |
| w29 | 8 | -0.014155 | 3.355 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | 0.0844 | -0.044 |
| w15 | 22 | 0.084211 | -0.636 |
| w16 | 38 | 0.077731 | 53.654 |
| w17 | 14 | -0.197063 | -20.333 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 27 | -0.166967 | -12.332 |
| w27 | 6 | 0.028883 | -0.02 |
| w28 | 37 | 0.112853 | 16.66 |
| w29 | 31 | -0.028074 | -16.786 |
| w30 | 19 | -0.051823 | 13.818 |
| w31 | 17 | -0.084945 | -7.927 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.067212 | -1.766 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | -0.014171 | 0.476 |
| w25 | 42 | 0.065465 | 32.19 |
| w26 | 15 | 0.00447 | -1.352 |
| w27 | 2 | -0.052919 | -0.524 |
| w28 | 8 | -0.00835 | -8.743 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | -0.096894 | -8.643 |
| w22 | 3 | 0.185752 | 4.441 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 30 | -0.030531 | -2.586 |
| w26 | 22 | 0.100263 | -4.662 |
| w27 | 13 | -0.085597 | -3.035 |
| w28 | 17 | -0.004027 | -12.994 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.22673 | -19.943 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.053236 | 5.704 |
| w28 | 15 | -0.16027 | -15.593 |
| w29 | 13 | -0.0291 | 1.098 |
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
| w25 | 40 | -0.163425 | -25.197 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.019514 | -7.089 |
| w28 | 27 | -0.025068 | -0.82 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.29056 | -15.706 |
| w26 | 0 | None | 0.0 |
| w27 | 46 | -0.108298 | 8.927 |
| w28 | 27 | 0.013789 | -13.092 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 36 | -0.125476 | -8.899 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.010439 | -0.054 |
| w28 | 12 | -0.009952 | -6.59 |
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
| w24 | 1 | -0.050522 | -0.596 |
| w25 | 38 | 0.011448 | -8.092 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.076077 | -3.436 |
| w28 | 12 | 0.034551 | -1.731 |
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
| w14 | 14 | 0.153471 | 13.611 |
| w15 | 22 | 0.023524 | 16.769 |
| w16 | 29 | 0.035908 | 33.056 |
| w17 | 26 | 0.079361 | -16.139 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 38 | -0.081658 | -7.617 |
| w26 | 31 | 0.017463 | -6.233 |
| w27 | 1 | -0.049813 | -0.613 |
| w28 | 13 | -0.004255 | -11.933 |
| w29 | 5 | -0.009694 | -0.212 |
| w30 | 3 | -0.119841 | -10.747 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

19604 coin-days, 2372 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 45 of 301 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 132 | 35.5 | 47.9 | 2279 | -0.031 % |
| choppy | 23.7 % | 183 | 21.0 | 25.4 | 93 | 0.255 % |
| falling | 44.0 % | 147 | 61.0 | 58.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 282 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 147 | 67.0 | 65.0 | 0 | - |
| agitated | 32.8 % | 127 | 41.0 | 50.6 | 2343 | -0.021 % |
| unknown | 18.4 % | 169 | 19.0 | 21.4 | 29 | 0.064 % |

**Regime**: false changes 61 of 534 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.2 % | 80 | 22.0 | 30.0 | 0 | - |
| rising agitated | 14.5 % | 75 | 27.0 | 37.9 | 2250 | -0.032 % |
| choppy calm | 12.3 % | 109 | 19.0 | 22.1 | 0 | - |
| choppy agitated | 7.4 % | 73 | 19.0 | 19.8 | 93 | 0.255 % |
| falling calm | 24.2 % | 117 | 30.0 | 40.6 | 0 | - |
| falling agitated | 10.9 % | 72 | 22.5 | 29.7 | 0 | - |
| unknown | 18.4 % | 169 | 19.0 | 21.4 | 29 | 0.064 % |
