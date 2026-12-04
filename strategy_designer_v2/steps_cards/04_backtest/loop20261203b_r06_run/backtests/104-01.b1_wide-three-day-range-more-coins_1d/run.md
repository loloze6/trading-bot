# Backtest of 104-01.b1_wide-three-day-range-more-coins_1d

- Plan: `../../../../03_test_plan/loop20261203b_r06_run/plans/104-01.b1_wide-three-day-range-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, GRT, DOGE, TRX, ADA, XRP, ZEC, INJ, AAVE as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, ADAUSD, XRPUSD, ZECUSD, INJUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 7 | 0.027075 | 3.498 |
| w5 | 56 | 0.028121 | 51.083 |
| w6 | 19 | -0.105227 | -7.45 |
| w7 | 30 | 0.033773 | -1.419 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 16 | -0.002702 | 7.905 |
| w11 | 9 | -0.128639 | -10.809 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 25 | 0.118979 | 40.699 |
| w16 | 50 | -0.15426 | 12.749 |
| w17 | 12 | -0.076865 | -10.739 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.022185 | -0.221 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | -0.103017 | -6.139 |
| w26 | 15 | -0.0156 | -6.662 |
| w27 | 10 | -0.093163 | -7.739 |
| w28 | 32 | 0.007987 | -4.392 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.067188 | -0.693 |
| w25 | 48 | 0.043614 | 2.757 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.147509 | -3.528 |
| w28 | 23 | -0.060284 | -10.822 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.01802 | 0.581 |
| w15 | 20 | -0.103151 | -6.162 |
| w16 | 46 | 0.064899 | 64.627 |
| w17 | 13 | -0.190587 | -21.194 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 27 | -0.131277 | -4.263 |
| w27 | 4 | 0.007801 | -1.455 |
| w28 | 27 | -0.049626 | 2.184 |
| w29 | 25 | -0.123185 | -20.104 |
| w30 | 28 | -0.065799 | 6.324 |
| w31 | 13 | 0.039241 | 6.475 |
| w32 | 3 | -0.028777 | 9.504 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.22682 | -20.529 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.0391 | 1.131 |
| w28 | 18 | -0.192861 | -14.774 |
| w29 | 12 | 0.011905 | 0.977 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | -0.001572 | 4.022 |
| w25 | 45 | 0.173596 | 46.594 |
| w26 | 18 | 0.036383 | -1.817 |
| w27 | 1 | -0.088047 | -0.871 |
| w28 | 16 | 0.035824 | -2.745 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | -0.104476 | -4.271 |
| w22 | 4 | 0.045312 | 3.223 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 28 | -0.071706 | 4.077 |
| w26 | 21 | 0.02524 | -5.881 |
| w27 | 10 | -0.150203 | -3.208 |
| w28 | 25 | -0.010332 | -10.663 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | 0.001573 | 2.731 |
| w23 | 6 | 0.030187 | 3.029 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.259849 | -13.358 |
| w26 | 7 | -0.171759 | -10.092 |
| w27 | 36 | -0.038938 | 36.241 |
| w28 | 51 | 0.05685 | 4.804 |
| w29 | 10 | 0.086209 | 14.185 |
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
| w25 | 49 | -0.004808 | -9.407 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.079911 | -0.404 |
| w28 | 29 | -0.059378 | -2.448 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | -0.251323 | -13.752 |
| w16 | 34 | -0.011782 | 49.647 |
| w17 | 16 | -0.190765 | -13.371 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.078567 | -0.013 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.096214 | -0.788 |
| w26 | 3 | -0.045107 | -1.258 |
| w27 | 6 | -0.186588 | -10.764 |
| w28 | 40 | -0.133317 | -8.384 |
| w29 | 11 | -0.001074 | 0.943 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 12 | -0.10252 | -14.828 |
| w14 | 9 | -0.078273 | -0.322 |
| w15 | 5 | -0.065821 | -4.958 |
| w16 | 36 | -0.033462 | 31.432 |
| w17 | 11 | -0.072692 | -11.651 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.225622 | -9.588 |
| w26 | 17 | 0.035045 | 8.673 |
| w27 | 13 | -0.10192 | -13.174 |
| w28 | 16 | -0.051337 | -7.402 |
| w29 | 0 | None | 0.0 |
| w30 | 29 | -0.124529 | 10.169 |
| w31 | 19 | -0.180477 | -22.227 |
| w32 | 6 | -0.123908 | -2.691 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.097065 | -5.133 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.271988 | -20.753 |
| w26 | 0 | None | 0.0 |
| w27 | 52 | 0.057422 | 56.883 |
| w28 | 24 | -0.062151 | -10.849 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21427 coin-days, 3423 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 356 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.4 % | 157 | 31.0 | 42.8 | 3322 | 0.017 % |
| choppy | 26.3 % | 216 | 22.0 | 26.0 | 101 | 0.262 % |
| falling | 42.4 % | 159 | 49.0 | 57.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 322 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 165 | 64.0 | 61.3 | 0 | - |
| agitated | 34.4 % | 141 | 40.0 | 52.2 | 3395 | 0.020 % |
| unknown | 18.4 % | 192 | 19.0 | 20.5 | 28 | 0.456 % |

**Regime**: false changes 69 of 605 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 87 | 19.0 | 24.7 | 0 | - |
| rising agitated | 15.7 % | 95 | 26.0 | 35.4 | 3294 | 0.013 % |
| choppy calm | 12.1 % | 123 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.8 % | 89 | 20.0 | 21.2 | 101 | 0.262 % |
| falling calm | 25.1 % | 121 | 31.0 | 44.4 | 0 | - |
| falling agitated | 9.9 % | 74 | 24.0 | 28.5 | 0 | - |
| unknown | 18.4 % | 192 | 19.0 | 20.5 | 28 | 0.456 % |
