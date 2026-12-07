# Backtest of 107-01.b1.b1_red-day-lower-shadow-rebound_1d

- Plan: `../../../../03_test_plan/loop20261206_r03_run/plans/107-01.b1.b1_red-day-lower-shadow-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 61 | 0.044017 | 61.707 |
| w17 | 11 | 0.237495 | -4.587 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 31 | -0.109593 | -6.534 |
| w24 | 16 | -0.011946 | 5.065 |
| w25 | 46 | -0.060104 | -9.913 |
| w26 | 20 | 0.016293 | 1.602 |
| w27 | 2 | 0.015338 | -0.228 |
| w28 | 15 | 0.021371 | 0.818 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.013842 | -0.955 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 47 | 0.027579 | 9.908 |
| w16 | 38 | -0.106136 | -11.907 |
| w17 | 1 | -0.043262 | 2.428 |
| w18 | 39 | -0.049372 | -10.41 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.050522 | -0.517 |
| w25 | 49 | 0.161788 | 7.749 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.096376 | -11.625 |
| w28 | 17 | 0.018955 | 1.359 |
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
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 23 | -0.011649 | -6.453 |
| w14 | 9 | 0.071285 | 2.801 |
| w15 | 7 | -0.141083 | -8.357 |
| w16 | 41 | -0.149958 | 15.056 |
| w17 | 9 | 0.117764 | -9.666 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.185255 | -11.862 |
| w26 | 15 | -0.098595 | -2.561 |
| w27 | 19 | -0.071058 | -9.112 |
| w28 | 13 | -0.114124 | -5.391 |
| w29 | 0 | None | 0.0 |
| w30 | 25 | -0.072553 | 2.896 |
| w31 | 24 | -0.090568 | -22.629 |
| w32 | 7 | -0.056733 | -5.313 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 26 | -0.022168 | -14.071 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.033522 | -0.587 |
| w28 | 27 | 0.060536 | -2.265 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.046124 | -0.273 |
| w23 | 4 | 0.00287 | -0.941 |
| w24 | 0 | None | 0.0 |
| w25 | 50 | -0.005552 | 19.797 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.002551 | 0.057 |
| w28 | 13 | 0.025708 | -0.676 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 42 | -0.0772 | -11.144 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | -0.041442 | -6.459 |
| w22 | 2 | 0.0902 | 9.434 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 40 | -0.077378 | 7.755 |
| w26 | 26 | 0.031236 | 4.379 |
| w27 | 20 | -0.086774 | -1.366 |
| w28 | 20 | -0.018345 | -6.607 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 61 | 0.121772 | 30.527 |
| w26 | 32 | 0.022662 | -5.485 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 30 | -0.051961 | 0.119 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.221262 | -29.899 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.129104 | 3.877 |
| w28 | 14 | -0.114881 | -5.453 |
| w29 | 11 | 0.036625 | 10.551 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 15 | 0.054406 | 9.993 |
| w5 | 53 | 0.022966 | 74.452 |
| w6 | 24 | -0.158714 | -10.112 |
| w7 | 9 | -0.03286 | -7.977 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 22 | 0.059421 | 13.116 |
| w15 | 28 | -0.00532 | 32.661 |
| w16 | 44 | -0.013453 | 22.917 |
| w17 | 34 | 0.221974 | -20.611 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 47 | -0.021562 | 17.796 |
| w26 | 34 | 0.043176 | 5.712 |
| w27 | 2 | -0.003714 | -0.127 |
| w28 | 17 | 0.005811 | 2.124 |
| w29 | 8 | -0.038112 | 5.143 |
| w30 | 4 | -0.075857 | -2.767 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 36 | -0.080947 | -5.384 |
| w23 | 5 | 0.010476 | -5.497 |
| w24 | 8 | -0.018571 | 9.148 |
| w25 | 67 | 0.130822 | 20.588 |
| w26 | 23 | 0.032252 | -6.786 |
| w27 | 1 | -0.052902 | -0.496 |
| w28 | 9 | 0.041366 | -0.361 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.081812 | 16.402 |
| w25 | 63 | 0.19522 | 14.65 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.002315 | -0.062 |
| w28 | 11 | -0.078353 | 4.602 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 25 | 0.000134 | -4.082 |
| w2 | 24 | 0.006429 | -2.441 |
| w3 | 4 | -0.01052 | 9.847 |
| w4 | 39 | -0.046154 | -7.883 |
| w5 | 66 | 0.129962 | 74.156 |
| w6 | 63 | -0.177275 | 47.2 |
| w7 | 25 | -0.155986 | -23.631 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 33 | -0.126549 | -11.965 |
| w12 | 14 | -0.10533 | -14.265 |
| w13 | 0 | None | 0.0 |
| w14 | 17 | 0.106256 | -1.807 |
| w15 | 0 | None | 0.0 |
| w16 | 59 | 0.020511 | -6.214 |
| w17 | 12 | -0.11593 | -34.435 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 53 | -0.041586 | 18.56 |
| w26 | 41 | -0.009 | -6.773 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.001429 | 4.598 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25450 coin-days, 3360 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 362 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 164 | 36.0 | 50.1 | 3308 | 0.048 % |
| choppy | 20.7 % | 217 | 21.0 | 24.3 | 52 | 1.166 % |
| falling | 47.0 % | 190 | 64.5 | 63.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 370 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.1 % | 197 | 53.0 | 59.5 | 0 | - |
| agitated | 35.1 % | 166 | 47.0 | 53.7 | 3334 | 0.065 % |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 26 | 0.128 % |

**Regime**: false changes 60 of 651 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.1 % | 91 | 16.0 | 28.4 | 0 | - |
| rising agitated | 16.5 % | 102 | 30.0 | 41.1 | 3282 | 0.048 % |
| choppy calm | 10.4 % | 123 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 6.2 % | 85 | 19.0 | 18.6 | 52 | 1.166 % |
| falling calm | 25.5 % | 151 | 29.0 | 43.0 | 0 | - |
| falling agitated | 12.4 % | 92 | 31.5 | 34.3 | 0 | - |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 26 | 0.128 % |
