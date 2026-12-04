# Backtest of 107-02_shadow-share-of-range-rise_1d

- Plan: `../../../../03_test_plan/loop20261203b_r06_run/plans/107-02_shadow-share-of-range-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, GRT, DOGE, TRX, ADA, XRP, ZEC, INJ, AAVE as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, ADAUSD, XRPUSD, ZECUSD, INJUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 14 | -0.045714 | 3.062 |
| w5 | 98 | 0.205456 | 93.866 |
| w6 | 40 | -0.121014 | -15.439 |
| w7 | 62 | 0.069527 | 16.841 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 34 | -0.060349 | 11.484 |
| w11 | 19 | -0.054832 | -4.57 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 40 | 0.018874 | 44.714 |
| w16 | 93 | -0.047304 | 34.564 |
| w17 | 15 | -0.010126 | -13.345 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.050209 | -0.911 |
| w24 | 0 | None | 0.0 |
| w25 | 23 | -0.020213 | -7.723 |
| w26 | 36 | 0.019395 | -6.599 |
| w27 | 20 | -0.165559 | -12.174 |
| w28 | 52 | -0.019951 | -2.018 |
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
| w24 | 3 | -0.060097 | -2.147 |
| w25 | 81 | -0.077542 | -29.09 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | -0.165386 | -9.808 |
| w28 | 43 | -0.117914 | -15.326 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 11 | 0.028563 | -0.44 |
| w15 | 40 | -0.118115 | 0.771 |
| w16 | 73 | 0.026159 | 67.446 |
| w17 | 24 | -0.273592 | -33.238 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 58 | -0.121041 | -10.928 |
| w27 | 11 | 0.026276 | 1.017 |
| w28 | 55 | -0.036923 | 0.733 |
| w29 | 54 | -0.015286 | -12.322 |
| w30 | 46 | 0.046313 | 16.733 |
| w31 | 27 | -0.173277 | -17.849 |
| w32 | 4 | -0.025277 | 7.079 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 21 | -0.151624 | -33.995 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.087328 | 3.507 |
| w28 | 25 | -0.18369 | -17.399 |
| w29 | 20 | -0.018564 | -1.447 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 16 | 0.060732 | 10.391 |
| w25 | 90 | 0.15692 | 25.915 |
| w26 | 28 | -0.007691 | -3.137 |
| w27 | 3 | -0.082892 | -1.664 |
| w28 | 17 | 0.036504 | -2.443 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 16 | -0.117474 | -7.498 |
| w22 | 6 | 0.072024 | 6.617 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 56 | -0.111966 | 1.534 |
| w26 | 42 | 0.029803 | -3.407 |
| w27 | 27 | -0.120315 | -3.061 |
| w28 | 34 | -0.071743 | -6.966 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 15 | -0.020752 | 0.551 |
| w23 | 15 | 0.026243 | 3.028 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.173509 | -6.583 |
| w26 | 9 | -0.066383 | -13.756 |
| w27 | 64 | 0.035114 | 81.827 |
| w28 | 97 | 0.014701 | 1.258 |
| w29 | 21 | 0.121668 | 14.217 |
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
| w25 | 77 | -0.028742 | -23.338 |
| w26 | 0 | None | 0.0 |
| w27 | 28 | -0.17471 | -11.861 |
| w28 | 48 | -0.089821 | -22.141 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 9 | -0.252082 | -18.347 |
| w16 | 55 | 0.003179 | 38.09 |
| w17 | 39 | -0.153811 | -20.237 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.060015 | -0.02 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.104827 | -2.654 |
| w26 | 4 | -0.05629 | -2.712 |
| w27 | 23 | -0.207804 | -12.602 |
| w28 | 80 | -0.103547 | -10.044 |
| w29 | 21 | 0.011584 | -2.211 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 26 | -0.070355 | -13.37 |
| w14 | 12 | -0.003527 | 3.931 |
| w15 | 9 | -0.138342 | -8.387 |
| w16 | 77 | 0.043487 | 55.319 |
| w17 | 18 | -0.105335 | -22.458 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.218274 | -15.072 |
| w26 | 24 | -0.03011 | -3.333 |
| w27 | 29 | -0.149771 | -15.339 |
| w28 | 21 | -0.091498 | -10.898 |
| w29 | 0 | None | 0.0 |
| w30 | 55 | -0.038277 | 11.961 |
| w31 | 25 | -0.119753 | -24.709 |
| w32 | 13 | -0.086897 | -7.822 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 20 | -0.065853 | -7.258 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 22 | -0.157668 | -23.784 |
| w26 | 0 | None | 0.0 |
| w27 | 88 | 0.066804 | 77.325 |
| w28 | 43 | 0.001669 | -9.396 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

21427 coin-days, 3345 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 356 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.4 % | 157 | 31.0 | 42.8 | 3296 | -0.004 % |
| choppy | 26.3 % | 216 | 22.0 | 26.0 | 49 | 0.825 % |
| falling | 42.4 % | 159 | 49.0 | 57.1 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 322 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 165 | 64.0 | 61.3 | 0 | - |
| agitated | 34.4 % | 141 | 40.0 | 52.2 | 3313 | 0.006 % |
| unknown | 18.4 % | 192 | 19.0 | 20.5 | 32 | 0.191 % |

**Regime**: false changes 69 of 605 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 87 | 19.0 | 24.7 | 0 | - |
| rising agitated | 15.7 % | 95 | 26.0 | 35.4 | 3264 | -0.006 % |
| choppy calm | 12.1 % | 123 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 8.8 % | 89 | 20.0 | 21.2 | 49 | 0.825 % |
| falling calm | 25.1 % | 121 | 31.0 | 44.4 | 0 | - |
| falling agitated | 9.9 % | 74 | 24.0 | 28.5 | 0 | - |
| unknown | 18.4 % | 192 | 19.0 | 20.5 | 32 | 0.191 % |
