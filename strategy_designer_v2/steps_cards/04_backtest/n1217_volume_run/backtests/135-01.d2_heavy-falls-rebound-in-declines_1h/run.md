# Backtest of 135-01.d2_heavy-falls-rebound-in-declines_1h

- Plan: `../../../../03_test_plan/n1217_volume_run/plans/135-01.d2_heavy-falls-rebound-in-declines_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM as XRPUSD, ADAUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, GRTUSD, CRVUSD, INJUSD, AVAXUSD, ATOMUSD; 1h bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 13 | -0.00043 | -4.746 |
| w12 | 0 | None | 0.0 |
| w13 | 38 | 0.033901 | 9.836 |
| w14 | 25 | 0.007872 | -4.718 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 48 | -0.003027 | -7.056 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | 0.007959 | -0.062 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 71 | 0.008678 | 9.715 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.001778 | -0.181 |
| w25 | 0 | None | 0.0 |
| w26 | 52 | -0.000189 | -5.537 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.013917 | 1.231 |
| w29 | 8 | 0.008371 | 5.104 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.007744 | -2.156 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 18 | 0.008064 | 3.878 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 47 | 0.001003 | 17.561 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 64 | 0.008386 | -3.011 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.019832 | 0.407 |
| w25 | 28 | 0.00706 | 4.609 |
| w26 | 51 | 0.002143 | 28.515 |
| w27 | 0 | None | 0.0 |
| w28 | 52 | 0.036652 | 5.427 |
| w29 | 6 | 0.024774 | 9.327 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 109 | -0.001232 | 2.802 |
| w21 | 31 | 0.011434 | -5.622 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 27 | -0.000317 | 6.803 |
| w27 | 0 | None | 0.0 |
| w28 | 31 | 0.015345 | -6.778 |
| w29 | 11 | 0.033419 | 15.633 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 72 | 0.008084 | -1.222 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 41 | -0.010551 | -1.885 |
| w27 | 0 | None | 0.0 |
| w28 | 89 | 0.022566 | -3.791 |
| w29 | 7 | -0.014259 | -4.582 |
| w30 | 38 | 0.014751 | 79.453 |
| w31 | 45 | 0.001546 | -13.781 |
| w32 | 50 | 0.019362 | 4.35 |

- DOGEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked); w17 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 9315 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 25 | 0.014463 | -0.117 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | 0.01859 | 7.259 |
| w27 | 20 | -2.2e-05 | 1.476 |
| w28 | 4 | 0.015729 | 0.598 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 65 | -0.003498 | 11.371 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.030988 | 0.313 |
| w14 | 7 | 0.00864 | 3.405 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 50 | 0.01769 | 12.38 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 81 | -0.016285 | -36.323 |
| w21 | 67 | 0.012836 | 8.679 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.019015 | -3.823 |
| w28 | 26 | 0.015328 | 24.867 |
| w29 | 5 | -0.007117 | -1.091 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 63 | 0.012059 | -6.034 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 62 | 0.032415 | 3.03 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.007826 | -1.024 |
| w27 | 0 | None | 0.0 |
| w28 | 39 | -0.003374 | -11.83 |
| w29 | 0 | None | 0.0 |
| w30 | 36 | 0.000102 | -13.449 |
| w31 | 8 | 0.028588 | 2.84 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 31 | 0.005321 | 14.208 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | 0.006951 | 4.173 |
| w26 | 111 | 0.044019 | -3.848 |
| w27 | 42 | -0.00251 | 3.906 |
| w28 | 11 | 0.018539 | 5.601 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked); w22 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 10320 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 24 | 0.00911 | 4.225 |
| w27 | 15 | 0.021022 | 9.176 |
| w28 | 95 | 0.014812 | -14.726 |
| w29 | 5 | -0.006497 | -2.475 |
| w30 | 7 | -0.01292 | -5.22 |
| w31 | 11 | 0.011685 | 9.666 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 64 | 0.008188 | -10.915 |
| w29 | 10 | -0.000685 | 2.086 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked); w15 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 10880 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 51 | 0.019698 | 31.998 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 31 | 0.007981 | 13.719 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 74 | -0.011235 | -16.218 |
| w27 | 0 | None | 0.0 |
| w28 | 77 | 0.032489 | -1.607 |
| w29 | 10 | -0.012846 | -4.632 |
| w30 | 15 | -0.000971 | -2.35 |
| w31 | 18 | 0.018551 | 21.633 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23505 coin-days, 1953 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 395 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 24.4 % | 147 | 31.0 | 39.1 | 0 | - |
| choppy | 28.1 % | 244 | 22.5 | 27.1 | 15 | 0.806 % |
| falling | 47.4 % | 197 | 47.0 | 56.6 | 1938 | 0.091 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 323 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 52.9 % | 189 | 66.0 | 65.8 | 0 | - |
| agitated | 29.9 % | 140 | 41.5 | 50.2 | 1897 | 0.091 % |
| unknown | 17.2 % | 187 | 20.0 | 21.7 | 56 | 0.264 % |

**Regime**: false changes 68 of 647 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.2 % | 76 | 18.0 | 22.4 | 0 | - |
| rising agitated | 12.7 % | 84 | 26.0 | 35.4 | 0 | - |
| choppy calm | 15.2 % | 150 | 21.0 | 23.8 | 0 | - |
| choppy agitated | 7.9 % | 97 | 19.0 | 19.2 | 13 | 0.059 % |
| falling calm | 30.4 % | 167 | 29.0 | 42.9 | 0 | - |
| falling agitated | 9.3 % | 79 | 15.0 | 27.7 | 1884 | 0.092 % |
| unknown | 17.2 % | 187 | 20.0 | 21.7 | 56 | 0.264 % |
