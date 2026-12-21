# Backtest of 134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound_1d

- Plan: `../../../../03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 16 | -0.08836 | -14.153 |
| w11 | 5 | -0.036779 | -36.556 |
| w12 | 24 | 0.14922 | 32.978 |
| w13 | 7 | -0.089323 | -26.487 |
| w14 | 4 | -0.008669 | -15.475 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 20 | 0.111511 | 22.454 |
| w21 | 0 | -0.178146 | 0.0 |
| w22 | 0 | -0.617569 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.057061 | -33.92 |
| w26 | 4 | -0.16348 | -52.214 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.166816 | -8.83 |
| w30 | 7 | -5.3e-05 | 9.853 |
| w31 | 1 | 0.0921 | 18.869 |
| w32 | 24 | 0.021923 | -66.646 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 20 | 0.118801 | 23.488 |
| w20 | 0 | None | 0.0 |
| w21 | 20 | 0.034147 | 17.254 |
| w22 | 5 | -0.100825 | -26.986 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.019974 | -5.154 |
| w31 | 3 | -0.11171 | -6.193 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 25 | -0.013801 | -6.73 |
| w9 | 17 | 0.017602 | 87.637 |
| w10 | 3 | -0.022339 | -12.054 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | 0.05031 | 11.437 |
| w13 | 4 | -0.024733 | -12.861 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.05591 | 5.9 |
| w19 | 15 | 0.121519 | -19.08 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.250405 | 6.081 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.090951 | -10.217 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | 0.147084 | 45.71 |
| w21 | 16 | 0.156112 | 2.748 |
| w22 | 0 | None | 0.0 |
| w23 | 13 | 0.017369 | 14.084 |
| w24 | 12 | -0.025038 | -23.44 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.032352 | -41.898 |
| w30 | 5 | 0.018544 | -1.145 |
| w31 | 23 | -0.056566 | 28.396 |
| w32 | 18 | 0.059477 | -24.576 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 3 | -0.019676 | 29.573 |
| w21 | 19 | 0.201868 | 34.93 |
| w22 | 3 | -0.046684 | -20.337 |
| w23 | 13 | -0.105759 | -12.767 |
| w24 | 12 | 0.006459 | -39.717 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.019771 | 6.827 |
| w27 | 15 | -0.021407 | -42.572 |
| w28 | 3 | -0.206198 | -7.128 |
| w29 | 12 | -0.068049 | -22.374 |
| w30 | 18 | 0.055348 | 59.19 |
| w31 | 12 | -0.043781 | 10.887 |
| w32 | 30 | 0.067882 | -13.84 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.206678 | -4.419 |
| w19 | 25 | 0.116601 | 25.066 |
| w20 | 4 | 0.175949 | 15.14 |
| w21 | 4 | -0.030856 | 0.253 |
| w22 | 3 | 0.046604 | -13.693 |
| w23 | 19 | -0.087985 | -23.943 |
| w24 | 12 | 0.022196 | -31.23 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.147553 | -8.891 |
| w30 | 10 | 0.046892 | 12.527 |
| w31 | 18 | -0.006661 | 24.002 |
| w32 | 23 | 0.024031 | 44.456 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | -0.018982 | 26.687 |
| w21 | 17 | 0.143691 | 23.965 |
| w22 | 2 | 0.049002 | -3.792 |
| w23 | 18 | 0.072603 | 26.188 |
| w24 | 18 | 0.026795 | -25.414 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.118426 | 4.524 |
| w27 | 17 | 0.039101 | -34.608 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.035853 | 7.073 |
| w30 | 7 | 0.060823 | 0.586 |
| w31 | 3 | -0.202862 | -5.784 |
| w32 | 12 | -0.112384 | 12.644 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 17 | 0.046569 | 40.408 |
| w24 | 12 | 0.093852 | -18.258 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.123187 | 0.337 |
| w27 | 22 | -0.006329 | -56.244 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 19 | -0.099775 | 10.809 |
| w32 | 28 | 0.10713 | 18.776 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 9 | 0.026466 | 32.897 |
| w20 | 8 | -0.033142 | 15.041 |
| w21 | 12 | -0.043463 | -35.388 |
| w22 | 4 | 0.01095 | 4.186 |
| w23 | 26 | 0.065918 | 48.743 |
| w24 | 13 | 0.026364 | -30.871 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.040729 | 1.666 |
| w27 | 18 | 0.062133 | -48.851 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.04109 | -3.155 |
| w30 | 9 | 0.126962 | 21.808 |
| w31 | 22 | 0.010279 | -12.182 |
| w32 | 13 | -0.06131 | -33.219 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.075534 | -1.784 |
| w27 | 18 | -0.004572 | -36.54 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | -0.071445 | -13.385 |
| w32 | 3 | 0.004469 | -11.674 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.012951 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | 0.01358 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 16 | -0.08761 | 35.891 |
| w9 | 20 | 0.039359 | 45.486 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | 0.254784 | 42.086 |
| w13 | 6 | -0.071862 | -24.456 |
| w14 | 4 | 0.033829 | -17.011 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.003672 | -12.334 |
| w19 | 25 | 0.142541 | 26.007 |
| w20 | 5 | 0.013508 | 30.178 |
| w21 | 13 | -0.0354 | -14.131 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.094941 | -29.147 |
| w25 | 3 | 0.014759 | -8.217 |
| w26 | 3 | 0.358111 | 7.716 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.149841 | -7.069 |
| w30 | 0 | None | 0.0 |
| w31 | 18 | -0.118212 | 8.227 |
| w32 | 22 | -0.062617 | -23.252 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.061735 | 2.425 |
| w19 | 21 | 0.134697 | 19.636 |
| w20 | 3 | 0.053345 | 19.35 |
| w21 | 24 | 0.078183 | 18.493 |
| w22 | 5 | -0.344519 | -15.95 |
| w23 | 9 | -0.077213 | -2.566 |
| w24 | 6 | 0.054618 | -8.446 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.149217 | 9.543 |
| w27 | 15 | -0.082886 | -59.74 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.134381 | -7.483 |
| w30 | 10 | 0.091916 | 15.862 |
| w31 | 12 | -0.053046 | 2.537 |
| w32 | 23 | 0.185864 | 12.259 |


## The regime (common/regime.md, A regime's measures)

24476 coin-days, 5908 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 367 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.9 % | 164 | 34.5 | 44.6 | 0 | - |
| choppy | 23.6 % | 222 | 22.0 | 26.0 | 159 | -0.489 % |
| falling | 46.5 % | 182 | 63.5 | 62.6 | 5749 | -0.015 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 23 of 345 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 50.3 % | 195 | 66.0 | 63.1 | 5708 | -0.030 % |
| agitated | 32.2 % | 152 | 41.0 | 51.8 | 0 | - |
| unknown | 17.6 % | 199 | 19.0 | 21.6 | 200 | 0.018 % |

**Regime**: false changes 59 of 642 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.3 % | 90 | 19.0 | 25.4 | 0 | - |
| rising agitated | 15.4 % | 98 | 29.0 | 38.4 | 0 | - |
| choppy calm | 12.1 % | 141 | 19.0 | 21.0 | 148 | -0.508 % |
| choppy agitated | 6.9 % | 86 | 19.0 | 19.6 | 0 | - |
| falling calm | 28.8 % | 154 | 31.5 | 45.8 | 5560 | -0.017 % |
| falling agitated | 9.9 % | 75 | 32.0 | 32.4 | 0 | - |
| unknown | 17.6 % | 199 | 19.0 | 21.6 | 200 | 0.018 % |
