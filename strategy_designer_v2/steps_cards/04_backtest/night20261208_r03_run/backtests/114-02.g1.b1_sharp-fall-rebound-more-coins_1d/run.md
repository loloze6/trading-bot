# Backtest of 114-02.g1.b1_sharp-fall-rebound-more-coins_1d

- Plan: `../../../../03_test_plan/night20261208_r03_run/plans/114-02.g1.b1_sharp-fall-rebound-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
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
| w16 | 42 | 0.016944 | 14.487 |
| w17 | 11 | 0.287209 | 23.362 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 23 | -0.036042 | 3.764 |
| w24 | 12 | 0.037798 | 1.616 |
| w25 | 31 | 0.06651 | 10.158 |
| w26 | 16 | 0.101135 | 3.182 |
| w27 | 2 | 0.015338 | 0.121 |
| w28 | 14 | -0.060886 | -10.357 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.020212 | -0.042 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 34 | 0.107295 | 11.284 |
| w16 | 34 | -0.051797 | 0.921 |
| w17 | 3 | 0.177844 | 7.352 |
| w18 | 26 | -0.025823 | -4.318 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.050522 | -0.327 |
| w25 | 44 | 0.089939 | 0.923 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.159456 | -10.449 |
| w28 | 10 | -0.126586 | -9.477 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | 0.081524 | 3.657 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.118956 | 5.472 |
| w15 | 21 | 0.048549 | 10.278 |
| w16 | 34 | 0.084429 | 26.301 |
| w17 | 10 | 0.049133 | 6.931 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 30 | 0.076405 | 11.221 |
| w27 | 3 | 0.00987 | 0.207 |
| w28 | 26 | 0.053239 | 7.351 |
| w29 | 29 | 0.009925 | -7.621 |
| w30 | 20 | -0.135396 | -9.98 |
| w31 | 14 | -0.035102 | -4.308 |
| w32 | 1 | -0.01748 | -0.15 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.158787 | -15.725 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.021726 | 0.154 |
| w28 | 14 | -0.160263 | -15.496 |
| w29 | 11 | -0.016166 | -1.597 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.061169 | -4.593 |
| w23 | 3 | 0.012108 | -0.279 |
| w24 | 0 | None | 0.0 |
| w25 | 40 | -0.052079 | -11.357 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.021264 | -0.356 |
| w28 | 10 | -0.095712 | -9.875 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 39 | 0.097283 | 2.304 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | -0.052888 | -2.668 |
| w22 | 3 | 0.111525 | 5.082 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 29 | -0.018535 | 3.201 |
| w26 | 25 | 0.023884 | -2.841 |
| w27 | 14 | -0.159941 | -7.869 |
| w28 | 21 | -0.045575 | -9.552 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.070865 | -0.702 |
| w25 | 53 | 0.122554 | 13.246 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.002315 | 0.052 |
| w28 | 13 | -0.187818 | -19.631 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 7 | 0.049128 | 4.746 |
| w5 | 43 | -0.04237 | 7.461 |
| w6 | 16 | -0.016074 | -0.35 |
| w7 | 9 | -0.036041 | -3.282 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 13 | 0.164886 | 15.944 |
| w15 | 20 | 0.058953 | 10.651 |
| w16 | 30 | 0.010308 | 16.928 |
| w17 | 30 | 0.082666 | 15.438 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 40 | 0.000962 | 1.882 |
| w26 | 28 | 0.040229 | 1.893 |
| w27 | 2 | -0.003714 | 0.012 |
| w28 | 14 | -0.002103 | -6.583 |
| w29 | 6 | -0.097072 | -5.439 |
| w30 | 3 | -0.196876 | -10.485 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 36 | 0.197459 | 36.965 |
| w15 | 4 | 0.043687 | 2.891 |
| w16 | 35 | 0.039535 | 21.88 |
| w17 | 38 | 0.159015 | 32.292 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 47 | 0.111676 | 6.148 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.055117 | -1.438 |
| w28 | 22 | -0.054439 | -10.532 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.031238 | -1.31 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.000479 | 0.49 |
| w23 | 4 | 0.020438 | 1.683 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.163353 | -8.395 |
| w26 | 9 | -0.131821 | -8.312 |
| w27 | 27 | -0.039516 | -1.157 |
| w28 | 53 | 0.019596 | 4.716 |
| w29 | 9 | 0.055056 | 2.767 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 35 | -0.09947 | -8.044 |
| w23 | 4 | 0.010076 | -0.843 |
| w24 | 10 | -0.04083 | -1.125 |
| w25 | 58 | 0.017535 | 4.532 |
| w26 | 17 | 0.106592 | 3.708 |
| w27 | 2 | -0.051979 | -0.805 |
| w28 | 8 | -0.053104 | -7.065 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 26 | -0.074818 | -18.912 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.078839 | 2.332 |
| w28 | 24 | -0.033877 | -8.567 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

24721 coin-days, 1775 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 47 of 356 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.7 % | 163 | 36.0 | 49.7 | 1775 | 0.092 % |
| choppy | 21.3 % | 213 | 21.0 | 24.8 | 0 | - |
| falling | 45.9 % | 183 | 64.0 | 62.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 25 of 353 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.0 % | 191 | 61.0 | 62.1 | 0 | - |
| agitated | 33.4 % | 157 | 46.0 | 52.5 | 1775 | 0.092 % |
| unknown | 18.6 % | 208 | 19.0 | 22.2 | 0 | - |

**Regime**: false changes 55 of 640 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.7 % | 94 | 19.0 | 28.2 | 0 | - |
| rising agitated | 15.7 % | 98 | 31.0 | 39.6 | 1775 | 0.092 % |
| choppy calm | 11.4 % | 131 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 6.0 % | 81 | 19.0 | 18.2 | 0 | - |
| falling calm | 25.9 % | 149 | 30.0 | 43.0 | 0 | - |
| falling agitated | 11.7 % | 82 | 34.0 | 35.2 | 0 | - |
| unknown | 18.6 % | 208 | 19.0 | 22.2 | 0 | - |
