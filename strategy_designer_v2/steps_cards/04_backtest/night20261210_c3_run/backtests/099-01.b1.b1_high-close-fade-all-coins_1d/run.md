# Backtest of 099-01.b1.b1_high-close-fade-all-coins_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/099-01.b1.b1_high-close-fade-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 33 | -0.034164 | -11.419 |
| w2 | 49 | -0.228046 | -53.935 |
| w3 | 78 | 0.010875 | -45.887 |
| w4 | 9 | 0.149303 | 7.109 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.01534 | -2.588 |
| w11 | 14 | -0.121919 | -23.052 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.07062 | 5.614 |
| w14 | 54 | 0.02965 | -14.107 |
| w15 | 80 | 0.055584 | -48.243 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 39 | 0.133209 | 21.846 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 76 | 0.034572 | -22.039 |
| w23 | 89 | -0.029625 | -6.08 |
| w24 | 29 | 0.011836 | -17.166 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 37 | 0.110529 | -0.337 |
| w28 | 23 | -0.026074 | -5.886 |
| w29 | 61 | 0.070056 | -7.61 |
| w30 | 35 | -0.083032 | -5.911 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 57 | -0.066578 | 6.177 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | 0.14835 | 9.516 |
| w23 | 34 | 0.068535 | 16.006 |
| w24 | 21 | -0.214848 | -34.455 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.087381 | 2.657 |
| w30 | 32 | -0.021386 | 6.799 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 50 | 0.087251 | 6.635 |
| w12 | 0 | None | 0.0 |
| w13 | 15 | 0.181567 | 17.902 |
| w14 | 52 | 0.047398 | -21.804 |
| w15 | 30 | 0.18251 | 14.864 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.05163 | 1.746 |
| w20 | 1 | 0.098493 | 0.322 |
| w21 | 0 | None | 0.0 |
| w22 | 47 | 0.227898 | 25.877 |
| w23 | 23 | 0.061289 | 4.671 |
| w24 | 44 | 0.156498 | 2.444 |
| w25 | 1 | 0.02796 | 17.971 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.170701 | 22.838 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.258514 | -29.387 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 32 | 0.187259 | 7.816 |
| w25 | 3 | -0.065822 | -10.112 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.064207 | 1.624 |
| w30 | 30 | 0.036612 | 11.318 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 12 | -0.023448 | -1.608 |
| w24 | 1 | 0.196789 | -1.314 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.301367 | 8.199 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 12 | 0.060099 | 6.496 |
| w18 | 8 | 0.076437 | 7.061 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.065732 | 3.56 |
| w23 | 0 | None | 0.0 |
| w24 | 29 | 0.082052 | -1.785 |
| w25 | 1 | 0.047093 | 9.977 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.051366 | 1.168 |
| w30 | 35 | -0.091139 | -2.993 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | 0.173687 | 13.229 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | 0.049346 | 6.396 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 22 | 0.095647 | -3.331 |
| w23 | 79 | -0.110758 | -15.327 |
| w24 | 78 | -0.05653 | -67.263 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.126063 | 10.549 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.13438 | 7.957 |
| w30 | 22 | -0.032306 | 1.19 |
| w31 | 0 | None | 0.0 |
| w32 | 24 | 0.044829 | 0.194 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | 0.060467 | 2.295 |
| w11 | 40 | 0.005373 | -7.406 |
| w12 | 0 | None | 0.0 |
| w13 | 12 | -0.000488 | -2.048 |
| w14 | 15 | 0.118307 | 6.928 |
| w15 | 1 | 0.30636 | 20.232 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 50 | 0.171481 | 16.513 |
| w23 | 0 | None | 0.0 |
| w24 | 30 | 0.000893 | -16.181 |
| w25 | 1 | 0.078221 | 11.217 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.014955 | 1.538 |
| w28 | 0 | None | 0.0 |
| w29 | 54 | 0.107853 | -5.611 |
| w30 | 37 | 0.036785 | -1.045 |
| w31 | 1 | 0.056303 | 8.52 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 18 | -0.233384 | -59.552 |
| w5 | 0 | None | 0.0 |
| w6 | 53 | -0.226858 | -50.946 |
| w7 | 28 | -0.066108 | -8.599 |
| w8 | 3 | 0.090941 | 1.389 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | 0.048033 | 1.601 |
| w11 | 89 | 0.01999 | -17.035 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | 0.091247 | 7.113 |
| w14 | 46 | -0.082218 | -36.511 |
| w15 | 12 | 0.126751 | 9.556 |
| w16 | 3 | -0.385792 | -17.921 |
| w17 | 0 | None | 0.0 |
| w18 | 94 | -0.07283 | -13.843 |
| w19 | 4 | 0.046476 | 3.809 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 70 | 0.005319 | -21.185 |
| w23 | 82 | 0.073582 | 10.27 |
| w24 | 27 | 0.028433 | -6.356 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.006078 | 6.436 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 59 | -0.010216 | 0.634 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | 0.09964 | 4.827 |
| w23 | 57 | 0.067383 | -1.551 |
| w24 | 105 | 0.056547 | -41.92 |
| w25 | 33 | 0.179934 | 31.797 |
| w26 | 21 | 0.043202 | 0.28 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 64 | -0.039882 | -34.548 |
| w30 | 47 | 0.03093 | 12.486 |
| w31 | 21 | 0.010169 | -4.752 |
| w32 | 104 | -0.069256 | -24.502 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 21 | 0.017621 | 4.096 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 18 | 0.034033 | -1.499 |
| w15 | 39 | -0.122122 | -68.835 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.026217 | -0.577 |
| w18 | 32 | 0.178858 | 23.525 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.066495 | 0.0 |
| w22 | 0 | 0.094491 | 0.0 |
| w23 | 0 | -0.090261 | 0.0 |
| w24 | 42 | 0.142706 | 5.892 |
| w25 | 2 | 0.04047 | 9.16 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | 0.143193 | 2.632 |
| w30 | 35 | -0.019676 | 8.386 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 3841 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 3825 | -0.132 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 16 | -0.535 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 3823 | -0.135 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 18 | 0.116 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 3807 | -0.133 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 16 | -0.535 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 18 | 0.116 % |
