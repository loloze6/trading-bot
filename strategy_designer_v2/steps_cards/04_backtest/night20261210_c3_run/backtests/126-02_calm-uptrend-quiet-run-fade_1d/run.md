# Backtest of 126-02_calm-uptrend-quiet-run-fade_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/126-02_calm-uptrend-quiet-run-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | 0.001326 | -5.21 |
| w2 | 11 | -0.214481 | -42.105 |
| w3 | 28 | 0.024972 | -26.893 |
| w4 | 5 | 0.220817 | 8.662 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.095972 | -7.015 |
| w11 | 5 | -0.07385 | -9.011 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.065835 | 9.219 |
| w14 | 23 | -0.039121 | -15.767 |
| w15 | 20 | -0.010647 | -42.386 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | 0.09042 | 11.768 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.135633 | -3.36 |
| w23 | 40 | 0.106834 | 0.271 |
| w24 | 8 | -0.003803 | -8.565 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.098181 | 1.618 |
| w28 | 6 | -0.084986 | -6.923 |
| w29 | 24 | -0.007913 | -0.285 |
| w30 | 7 | -0.041655 | -6.786 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | 0.060525 | 20.666 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.068154 | 4.542 |
| w23 | 15 | 0.060157 | 10.898 |
| w24 | 1 | 0.01679 | -10.307 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.062434 | 4.182 |
| w30 | 10 | -0.120915 | -12.035 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 22 | 0.006801 | -1.425 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.04799 | 3.968 |
| w14 | 20 | -0.082294 | -25.849 |
| w15 | 7 | 0.018283 | -7.337 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.070871 | 1.799 |
| w20 | 1 | 0.098493 | 1.47 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | 0.118779 | 14.429 |
| w23 | 9 | 0.028827 | 5.049 |
| w24 | 13 | 0.031805 | -1.41 |
| w25 | 1 | 0.017154 | 12.233 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.074319 | 4.101 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.165047 | -26.905 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.097445 | 6.343 |
| w25 | 1 | 0.025209 | -1.31 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.048923 | 2.851 |
| w30 | 9 | 0.013153 | 5.979 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.093644 | -3.434 |
| w24 | 0 | None | 0.0 |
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
| w17 | 7 | 0.037818 | 4.753 |
| w18 | 2 | 0.006882 | 0.929 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.088914 | 10.62 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.048153 | -18.652 |
| w25 | 1 | 0.02157 | 11.946 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.034306 | 1.694 |
| w30 | 9 | -0.133776 | -13.413 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.169522 | 20.417 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.052141 | -6.727 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | 0.164177 | 11.674 |
| w23 | 31 | 0.003884 | -2.948 |
| w24 | 14 | 0.113064 | -15.958 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.245144 | 28.9 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.062908 | 5.226 |
| w30 | 11 | -0.035088 | 0.948 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.107856 | 12.697 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | 0.069003 | 4.672 |
| w11 | 20 | 0.002558 | -0.282 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.045526 | -9.046 |
| w14 | 7 | -0.025755 | -0.511 |
| w15 | 1 | 0.181294 | 28.704 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | 0.046568 | -3.413 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.030538 | -20.993 |
| w25 | 1 | 0.118775 | 5.138 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.084027 | 5.491 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | 0.015234 | -14.151 |
| w30 | 20 | 0.173304 | 29.812 |
| w31 | 3 | 0.154383 | 4.656 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 4 | 0.041477 | 1.411 |
| w5 | 0 | None | 0.0 |
| w6 | 22 | -0.164391 | -35.368 |
| w7 | 9 | -0.040326 | -12.647 |
| w8 | 1 | 0.097736 | 1.077 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.040676 | 0.763 |
| w11 | 34 | -0.000542 | -9.208 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.044511 | 2.249 |
| w14 | 15 | 0.062524 | -4.542 |
| w15 | 2 | -0.021126 | -3.797 |
| w16 | 2 | -0.074436 | -13.521 |
| w17 | 0 | None | 0.0 |
| w18 | 36 | 0.047853 | 5.763 |
| w19 | 2 | -0.00961 | -0.158 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 25 | 0.207387 | 16.347 |
| w23 | 41 | -0.037375 | -13.784 |
| w24 | 6 | -0.020467 | -10.406 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.056332 | -0.454 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 31 | 0.04419 | 8.515 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | 0.124987 | 10.461 |
| w23 | 22 | 0.072674 | 1.172 |
| w24 | 34 | 0.170642 | -7.263 |
| w25 | 16 | 0.22628 | 36.27 |
| w26 | 7 | 0.145541 | 14.604 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 34 | -0.011871 | -23.597 |
| w30 | 18 | 0.201794 | 23.306 |
| w31 | 6 | 0.054473 | -1.56 |
| w32 | 45 | -0.033016 | -3.955 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 9 | -0.05445 | -3.866 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 9 | 0.06259 | 7.077 |
| w15 | 8 | 0.038247 | 23.729 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.037708 | -2.325 |
| w18 | 17 | 0.116647 | 21.56 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.008347 | 0.0 |
| w22 | 0 | 0.056177 | 0.0 |
| w23 | 0 | -0.191987 | 0.0 |
| w24 | 14 | 0.019348 | 4.656 |
| w25 | 1 | 0.017001 | 5.533 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.039704 | -3.012 |
| w30 | 12 | -0.06943 | -4.433 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 1980 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 1973 | 0.007 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 7 | -0.201 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 1973 | 0.006 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 7 | -0.046 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 1966 | 0.007 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 7 | -0.201 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 7 | -0.046 % |
