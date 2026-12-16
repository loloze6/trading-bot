# Backtest of 107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 750 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.025728 | 0.095 |
| w15 | 9 | 0.012234 | 24.563 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.046599 | -0.009 |
| w18 | 9 | -0.177453 | -13.553 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.0169 | 0.0 |
| w22 | 0 | -0.096428 | 0.0 |
| w23 | 0 | 0.175173 | 0.0 |
| w24 | 8 | -0.052143 | -0.44 |
| w25 | 3 | -0.097986 | -9.674 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.048219 | -3.096 |
| w30 | 3 | -0.017001 | -8.887 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | 0.235124 | 4.354 |
| w19 | 3 | -0.081005 | -3.802 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.092676 | -6.544 |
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

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.226415 | -4.223 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | 0.165918 | 25.981 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.385423 | 1.746 |
| w19 | 5 | -0.115564 | -8.502 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.142207 | -4.184 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.040201 | 18.164 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.174503 | 35.195 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | -0.128788 | -2.183 |
| w23 | 1 | -0.001647 | -3.691 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.041951 | -4.208 |
| w30 | 5 | -1.7e-05 | -2.31 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | 0.273332 | 0.0 |

- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.124917 | 14.166 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.085567 | -10.254 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.052575 | 3.367 |
| w25 | 1 | -0.137901 | -3.129 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.02693 | -0.249 |
| w30 | 6 | 0.034186 | -5.12 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 6 | 0.102846 | 32.229 |
| w7 | 6 | 0.045348 | 3.718 |
| w8 | 2 | -0.065162 | -4.58 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.042488 | -2.609 |
| w11 | 16 | 0.020864 | 31.308 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.041367 | -14.071 |
| w14 | 6 | 0.113075 | 35.901 |
| w15 | 3 | -0.08029 | 0.791 |
| w16 | 2 | 0.322277 | 7.567 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | 0.126626 | 8.58 |
| w19 | 1 | -0.099744 | -24.672 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.008897 | 13.496 |
| w23 | 17 | 0.055847 | -9.342 |
| w24 | 3 | 0.173221 | 4.207 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.031617 | -1.795 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | 0.043515 | 12.655 |
| w2 | 9 | 0.066479 | 30.487 |
| w3 | 17 | 0.073878 | 59.5 |
| w4 | 1 | 0.181814 | 1.826 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.02943 | -0.48 |
| w11 | 3 | 0.149016 | 24.053 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.067368 | -18.714 |
| w14 | 8 | 0.05642 | 24.05 |
| w15 | 17 | -0.14867 | 56.499 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.139474 | -20.814 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.002882 | 32.155 |
| w23 | 18 | -0.058686 | -18.205 |
| w24 | 4 | 0.102977 | 7.658 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.106818 | -1.712 |
| w28 | 5 | 0.008758 | -15.754 |
| w29 | 18 | 0.010114 | 11.779 |
| w30 | 11 | 0.117527 | 6.589 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.05996 | -1.589 |
| w14 | 4 | -0.073947 | -4.59 |
| w15 | 1 | -0.385446 | -13.766 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.139216 | -5.315 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.111884 | 13.841 |
| w25 | 0 | -0.120905 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.010144 | -2.012 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.011995 | 8.075 |
| w30 | 13 | -0.058197 | -0.495 |
| w31 | 2 | -0.141617 | -5.96 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.034856 | -0.574 |
| w30 | 6 | -0.112471 | -14.075 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.040979 | -0.389 |
| w30 | 7 | 0.003647 | -4.233 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 750 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | 0.009437 | 107.372 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.248754 | -8.415 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.056065 | -1.577 |
| w30 | 6 | 0.006067 | -7.831 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.036563 | -2.242 |


## The regime (common/regime.md, A regime's measures)

23739 coin-days, 3280 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 363 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.5 % | 166 | 34.0 | 46.5 | 2754 | 0.117 % |
| choppy | 23.1 % | 220 | 21.0 | 24.9 | 526 | -0.016 % |
| falling | 44.4 % | 172 | 62.0 | 61.3 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 355 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.4 % | 178 | 60.5 | 61.8 | 2917 | 0.100 % |
| agitated | 34.4 % | 161 | 42.0 | 50.8 | 0 | - |
| unknown | 19.2 % | 211 | 19.0 | 21.6 | 363 | 0.066 % |

**Regime**: false changes 64 of 637 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.1 % | 95 | 22.0 | 30.3 | 2506 | 0.137 % |
| rising agitated | 14.7 % | 96 | 27.5 | 36.3 | 0 | - |
| choppy calm | 11.2 % | 123 | 19.0 | 21.5 | 411 | -0.126 % |
| choppy agitated | 7.3 % | 88 | 19.0 | 19.8 | 0 | - |
| falling calm | 23.1 % | 128 | 28.0 | 42.8 | 0 | - |
| falling agitated | 12.4 % | 91 | 31.0 | 32.5 | 0 | - |
| unknown | 19.2 % | 211 | 19.0 | 21.6 | 363 | 0.066 % |
