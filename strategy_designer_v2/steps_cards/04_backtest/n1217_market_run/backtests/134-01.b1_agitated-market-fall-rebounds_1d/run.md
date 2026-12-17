# Backtest of 134-01.b1_agitated-market-fall-rebounds_1d

- Plan: `../../../../03_test_plan/n1217_market_run/plans/134-01.b1_agitated-market-fall-rebounds_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA as BCHUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, LTCUSD, DOTUSD, TRXUSD, LDOUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 29 | 0.030715 | 6.982 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 15 | 0.156225 | 10.001 |
| w14 | 18 | 0.10138 | 6.632 |
| w15 | 0 | None | 0.0 |
| w16 | 34 | -0.093475 | -5.287 |
| w17 | 40 | 0.317312 | 56.227 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 36 | 0.013998 | -14.014 |
| w21 | 22 | 0.103127 | 3.482 |
| w22 | 0 | None | 0.0 |
| w23 | 20 | -0.195003 | -17.483 |
| w24 | 9 | 0.086079 | 4.093 |
| w25 | 33 | -0.039398 | -2.556 |
| w26 | 21 | 0.088951 | 1.63 |
| w27 | 16 | -0.055525 | -5.806 |
| w28 | 33 | -0.038029 | -13.607 |
| w29 | 11 | -0.029092 | -1.05 |
| w30 | 0 | None | 0.0 |
| w31 | 26 | 0.105282 | 3.746 |
| w32 | 27 | 0.058368 | -2.068 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 30 | 0.066732 | 1.171 |
| w16 | 26 | -0.030842 | 1.575 |
| w17 | 25 | 0.094176 | 14.896 |
| w18 | 21 | -0.084726 | -14.803 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.0656 | 1.191 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.050522 | -0.033 |
| w25 | 47 | 0.05407 | -2.939 |
| w26 | 22 | -0.009662 | -12.249 |
| w27 | 12 | -0.177537 | -12.329 |
| w28 | 48 | -0.045581 | -15.534 |
| w29 | 9 | -0.082593 | -7.001 |
| w30 | 19 | 0.033565 | -3.879 |
| w31 | 1 | 0.034568 | 0.968 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.029981 | -0.277 |
| w11 | 4 | -0.089124 | -4.697 |
| w12 | 0 | None | 0.0 |
| w13 | 33 | -0.102505 | -12.554 |
| w14 | 21 | 0.097074 | 12.911 |
| w15 | 24 | 0.077939 | 7.679 |
| w16 | 27 | -0.115168 | -6.405 |
| w17 | 41 | 0.276293 | 50.302 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 13 | 0.022062 | -0.87 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 32 | 0.040779 | -1.9 |
| w26 | 36 | -0.042333 | -1.057 |
| w27 | 35 | -0.030455 | 3.961 |
| w28 | 48 | -0.068302 | -15.95 |
| w29 | 14 | -0.008076 | -1.129 |
| w30 | 34 | -0.070438 | 8.09 |
| w31 | 52 | -0.03756 | -10.348 |
| w32 | 15 | 0.013384 | 3.753 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 23 | 0.111969 | 10.47 |
| w21 | 1 | 0.181097 | 5.946 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 32 | -0.139229 | -23.244 |
| w26 | 51 | 0.099297 | 3.495 |
| w27 | 29 | -0.088608 | -3.26 |
| w28 | 48 | 0.086376 | 10.286 |
| w29 | 9 | -0.052691 | -3.971 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 22 | 0.00771 | -5.899 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | 0.008859 | 1.114 |
| w23 | 7 | 0.011427 | -1.932 |
| w24 | 0 | None | 0.0 |
| w25 | 45 | -0.01857 | -9.73 |
| w26 | 30 | 0.001675 | -14.362 |
| w27 | 2 | -0.021477 | -0.367 |
| w28 | 48 | -0.016701 | -14.216 |
| w29 | 0 | None | 0.0 |
| w30 | 31 | -0.048187 | -7.104 |
| w31 | 18 | -0.106337 | -18.292 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 36 | 0.287808 | 26.567 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 25 | -0.009337 | -9.575 |
| w21 | 17 | -0.003944 | 0.195 |
| w22 | 8 | 0.208584 | 19.07 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 30 | -0.024342 | 0.213 |
| w26 | 51 | -0.081505 | -22.776 |
| w27 | 21 | -0.195159 | -10.381 |
| w28 | 32 | -0.076408 | -16.729 |
| w29 | 2 | -0.117496 | -5.219 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 11 | -0.003017 | 2.236 |
| w25 | 47 | 0.056698 | 1.3 |
| w26 | 21 | 0.090408 | 5.383 |
| w27 | 2 | -0.005474 | 0.028 |
| w28 | 48 | -0.061123 | -17.335 |
| w29 | 11 | -0.113715 | -8.795 |
| w30 | 26 | -0.033805 | -10.346 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 28 | -0.02898 | -0.974 |
| w5 | 38 | -0.024206 | 11.511 |
| w6 | 23 | -0.010333 | 0.578 |
| w7 | 35 | 0.025891 | 5.926 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 44 | 0.070896 | 18.072 |
| w11 | 16 | -0.039148 | -4.613 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.087265 | 3.611 |
| w14 | 18 | 0.085876 | 9.703 |
| w15 | 32 | 0.129443 | 34.051 |
| w16 | 34 | -0.128771 | -11.804 |
| w17 | 41 | 0.226261 | 43.555 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 23 | 0.05199 | -1.826 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 16 | -0.232826 | -25.806 |
| w24 | 8 | 0.026518 | 1.106 |
| w25 | 14 | -0.127913 | -8.737 |
| w26 | 29 | 0.046576 | -5.515 |
| w27 | 25 | -0.166887 | -16.099 |
| w28 | 48 | -0.064953 | -12.283 |
| w29 | 11 | -0.067022 | -5.271 |
| w30 | 19 | 0.066154 | 2.111 |
| w31 | 1 | -0.00635 | -0.652 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 13 | 0.042816 | 0.697 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.034502 | -0.519 |
| w25 | 47 | 0.040768 | -9.026 |
| w26 | 23 | 0.040377 | -5.01 |
| w27 | 9 | -0.114773 | -6.456 |
| w28 | 47 | -0.059807 | -18.219 |
| w29 | 0 | None | 0.0 |
| w30 | 31 | -0.043516 | -13.534 |
| w31 | 19 | -0.036982 | -8.418 |
| w32 | 0 | 0.056864 | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 24 | -0.174901 | -16.519 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | 0.020001 | 1.46 |
| w23 | 7 | 0.060675 | 3.599 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.079063 | -6.385 |
| w26 | 21 | -0.000593 | 1.063 |
| w27 | 35 | -0.033956 | 8.314 |
| w28 | 49 | -0.054099 | -4.724 |
| w29 | 8 | 0.005932 | 1.642 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 21 | 0.026057 | -2.187 |
| w26 | 51 | 0.115228 | 5.981 |
| w27 | 15 | 0.070566 | 6.413 |
| w28 | 48 | 0.02555 | -7.542 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.037463 | -0.312 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 37 | 0.209365 | 42.123 |
| w15 | 9 | 0.066761 | 7.331 |
| w16 | 31 | 0.026225 | 16.363 |
| w17 | 40 | 0.221054 | 57.11 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 26 | 0.052809 | 1.891 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 47 | -0.004554 | -13.537 |
| w26 | 21 | 0.069661 | 1.655 |
| w27 | 12 | -0.053645 | -1.219 |
| w28 | 48 | -0.017757 | -9.938 |
| w29 | 11 | -0.102306 | -8.152 |
| w30 | 3 | -0.014563 | -0.417 |
| w31 | 1 | -0.031668 | -1.362 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25206 coin-days, 3448 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 54 of 379 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.4 % | 166 | 32.0 | 43.1 | 1523 | -0.018 % |
| choppy | 23.0 % | 227 | 22.0 | 25.6 | 737 | 0.072 % |
| falling | 48.6 % | 193 | 64.0 | 63.5 | 1188 | 0.027 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 358 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 196 | 64.0 | 63.0 | 0 | - |
| agitated | 32.7 % | 158 | 44.5 | 52.1 | 3448 | 0.017 % |
| unknown | 18.3 % | 211 | 19.0 | 21.9 | 0 | - |

**Regime**: false changes 58 of 653 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.4 % | 86 | 17.5 | 24.6 | 0 | - |
| rising agitated | 14.5 % | 100 | 27.5 | 36.5 | 1523 | -0.018 % |
| choppy calm | 11.9 % | 138 | 19.0 | 21.7 | 0 | - |
| choppy agitated | 6.8 % | 83 | 19.0 | 20.6 | 737 | 0.072 % |
| falling calm | 28.7 % | 156 | 31.0 | 46.4 | 0 | - |
| falling agitated | 11.4 % | 86 | 31.5 | 33.5 | 1188 | 0.027 % |
| unknown | 18.3 % | 211 | 19.0 | 21.9 | 0 | - |
