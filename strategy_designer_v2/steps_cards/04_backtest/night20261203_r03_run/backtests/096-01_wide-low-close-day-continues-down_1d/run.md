# Backtest of 096-01_wide-low-close-day-continues-down_1d

- Plan: `../../../../03_test_plan/night20261203_r03_run/plans/096-01_wide-low-close-day-continues-down_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM as BTCUSD, TRXUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AAVEUSD, INJUSD, ADAUSD, ETHUSD, ZECUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 36 | -0.058817 | -47.264 |
| w4 | 1 | 0.178125 | 14.773 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.085466 | 1.567 |
| w11 | 4 | -0.040834 | -16.384 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.069179 | 16.003 |
| w14 | 26 | -0.101924 | -27.088 |
| w15 | 41 | 0.134971 | -47.88 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | 0.04467 | 24.445 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 34 | -0.001393 | -23.444 |
| w23 | 40 | -0.060718 | 2.975 |
| w24 | 12 | -0.208631 | -12.098 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.034305 | -4.941 |
| w28 | 9 | 0.113729 | 8.795 |
| w29 | 25 | -0.073319 | 1.34 |
| w30 | 23 | 0.073351 | 8.292 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | -0.04893 | -4.189 |
| w23 | 25 | 0.060143 | -4.568 |
| w24 | 45 | -0.056 | -51.542 |
| w25 | 16 | 0.090883 | 33.772 |
| w26 | 11 | 0.070682 | 6.37 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | 0.063358 | -6.713 |
| w30 | 27 | 0.066143 | 12.524 |
| w31 | 7 | 0.01541 | 2.128 |
| w32 | 38 | 0.22942 | 13.811 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.08758 | 26.836 |
| w14 | 26 | -0.233126 | -45.787 |
| w15 | 14 | -0.104995 | -8.699 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.029809 | 4.664 |
| w20 | 2 | 0.098493 | -0.855 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.13571 | -5.586 |
| w23 | 9 | -0.121332 | -4.923 |
| w24 | 16 | -0.03121 | -9.654 |
| w25 | 1 | 0.144092 | 25.037 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.055837 | 17.101 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.031204 | -6.308 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 4 | -0.026916 | 10.88 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.052316 | 2.639 |
| w30 | 12 | 0.082077 | 3.173 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.056308 | -9.467 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | -0.024851 | -14.855 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.027476 | -0.725 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.117189 | 1.026 |
| w25 | 1 | 0.158269 | 2.561 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.013441 | -0.003 |
| w30 | 11 | -0.025637 | 31.424 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 11 | 0.002505 | -10.68 |
| w25 | 7 | -0.264743 | -29.16 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | 0.063129 | -10.613 |
| w30 | 17 | -0.004421 | 11.329 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.112646 | 6.283 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.022937 | 1.69 |
| w30 | 8 | -0.029695 | 6.331 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.099902 | 9.853 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 27 | -0.078904 | -12.475 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.065299 | 9.678 |
| w23 | 17 | -0.073761 | 47.995 |
| w24 | 10 | -0.093913 | -21.884 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.074777 | 1.248 |
| w30 | 12 | -0.086029 | 26.947 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | -0.016129 | -0.421 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.017697 | -2.576 |
| w11 | 41 | -0.106096 | -32.349 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.093167 | 8.976 |
| w14 | 26 | -0.079557 | -48.388 |
| w15 | 6 | 0.052194 | -2.245 |
| w16 | 2 | -0.074436 | -7.238 |
| w17 | 0 | None | 0.0 |
| w18 | 39 | -0.093679 | -18.946 |
| w19 | 1 | 0.083107 | 13.076 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.117624 | -22.872 |
| w23 | 42 | -0.097804 | 0.913 |
| w24 | 9 | -0.204761 | -11.081 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.124295 | 5.222 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 25 | 0.051638 | -20.405 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.077364 | -11.069 |
| w19 | 5 | -0.062969 | 3.841 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.053362 | -1.949 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | -0.034088 | -53.653 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.022014 | -4.198 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 4 | -0.042422 | 11.563 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.163149 | -7.79 |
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


## The regime (common/regime.md, A regime's measures)

22404 coin-days, 2539 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 346 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.0 % | 154 | 36.5 | 51.0 | 2439 | -0.104 % |
| choppy | 23.2 % | 214 | 21.0 | 24.3 | 100 | -0.176 % |
| falling | 41.7 % | 162 | 56.0 | 57.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 325 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.5 % | 165 | 64.0 | 63.1 | 2473 | -0.116 % |
| agitated | 34.8 % | 145 | 45.0 | 53.8 | 0 | - |
| unknown | 18.8 % | 199 | 19.0 | 21.1 | 66 | 0.234 % |

**Regime**: false changes 71 of 604 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.2 % | 88 | 22.5 | 33.6 | 2383 | -0.111 % |
| rising agitated | 15.8 % | 90 | 27.0 | 39.4 | 0 | - |
| choppy calm | 11.1 % | 114 | 19.0 | 21.8 | 90 | -0.243 % |
| choppy agitated | 7.9 % | 92 | 19.0 | 19.3 | 0 | - |
| falling calm | 22.2 % | 120 | 28.5 | 41.4 | 0 | - |
| falling agitated | 11.0 % | 85 | 22.0 | 29.1 | 0 | - |
| unknown | 18.8 % | 199 | 19.0 | 21.1 | 66 | 0.234 % |
