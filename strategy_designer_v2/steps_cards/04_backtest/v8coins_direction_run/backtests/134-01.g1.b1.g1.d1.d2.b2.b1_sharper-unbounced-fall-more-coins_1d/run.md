# Backtest of 134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins_1d

- Plan: `../../../../03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | 0.08094 | 20.254 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.010651 | -1.94 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | 0.056046 | -4.016 |
| w19 | 5 | 0.019759 | -21.585 |
| w21 | 0 | -0.170972 | 0.0 |
| w22 | 0 | -0.113142 | 0.0 |
| w23 | 0 | -0.008092 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.0043 | 0.972 |
| w26 | 6 | -0.145607 | -53.981 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.012844 | 2.035 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.078135 | 16.602 |
| w32 | 3 | 0.182313 | 11.071 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.070876 | 6.327 |
| w19 | 9 | 0.091343 | -7.163 |
| w20 | 2 | -0.06387 | -6.454 |
| w21 | 1 | 0.12055 | 8.904 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.025809 | -4.229 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.082186 | -36.571 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.012251 | -12.451 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.116829 | 12.316 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | 0.042518 | -3.018 |
| w9 | 6 | -0.001869 | 74.527 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | -0.028087 | 14.681 |
| w12 | 3 | 0.271562 | 10.363 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.069668 | -3.139 |
| w15 | 3 | -0.066694 | -17.756 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.123943 | 5.495 |
| w19 | 3 | 0.026242 | -14.149 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.114512 | -7.668 |
| w22 | 6 | -0.199381 | -23.397 |
| w23 | 3 | -0.073958 | -3.15 |
| w24 | 4 | 0.016768 | -13.076 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.169892 | -47.468 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.139986 | 14.524 |
| w21 | 2 | 0.035914 | 0.934 |
| w22 | 2 | -0.026496 | 0.549 |
| w23 | 7 | 0.010566 | 10.371 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.022036 | 8.675 |
| w30 | 2 | 0.143957 | 11.473 |
| w31 | 1 | 0.096525 | 19.697 |
| w32 | 6 | 0.04345 | 0.521 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.036999 | 34.671 |
| w21 | 6 | 0.272244 | 14.057 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.107221 | 1.963 |
| w24 | 4 | -0.055383 | -18.71 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.268028 | -16.955 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.235834 | -27.191 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.005468 | 36.244 |
| w31 | 2 | 0.042634 | 9.52 |
| w32 | 3 | 0.141767 | 38.978 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.067966 | 7.545 |
| w19 | 3 | 0.004499 | 8.504 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.094448 | -18.96 |
| w24 | 6 | 0.022972 | -33.798 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.014597 | 4.569 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.256608 | 22.685 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.09864 | -1.471 |
| w21 | 7 | 0.126199 | 11.28 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.050555 | 9.383 |
| w24 | 4 | -0.007205 | -29.536 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.001753 | -8.747 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.112216 | 6.139 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 6 | -0.055178 | -8.335 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.045738 | 9.571 |
| w32 | 1 | 0.373397 | 25.173 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.140203 | 4.672 |
| w20 | 6 | -0.068823 | 16.133 |
| w21 | 5 | -0.026019 | -22.156 |
| w22 | 5 | -0.032249 | -15.135 |
| w23 | 6 | 0.06853 | 23.907 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.091187 | -25.016 |
| w27 | 2 | -0.027697 | 0.173 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.102159 | 2.707 |
| w31 | 2 | 0.074336 | 13.307 |
| w32 | 3 | -0.057605 | -3.707 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.049673 | 17.734 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | -0.155628 | 0.0 |
| w3 | 0 | 0.015869 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 5 | 0.123141 | 23.928 |
| w9 | 5 | 0.126781 | 38.204 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | 0.268878 | 20.993 |
| w13 | 2 | 0.048005 | 25.31 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.00083 | 2.606 |
| w19 | 8 | 0.010587 | -2.792 |
| w20 | 3 | 0.034586 | 29.399 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.209951 | -31.649 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.315517 | -9.152 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.067613 | 0.777 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.043063 | 0.507 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.045227 | 14.907 |
| w20 | 1 | 0.032982 | 32.529 |
| w21 | 2 | 0.014158 | -6.224 |
| w22 | 2 | -0.081549 | -4.124 |
| w23 | 3 | 0.077536 | 13.647 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.249592 | -16.052 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.005846 | -14.362 |
| w30 | 4 | 0.112576 | 32.841 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.098569 | 17.583 |


## The regime (common/regime.md, A regime's measures)

24476 coin-days, 2524 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 53 of 367 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.9 % | 164 | 34.5 | 44.6 | 291 | 0.236 % |
| choppy | 23.6 % | 222 | 22.0 | 26.0 | 447 | -0.173 % |
| falling | 46.5 % | 182 | 63.5 | 62.6 | 1786 | 0.166 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 23 of 345 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 50.3 % | 195 | 66.0 | 63.1 | 2340 | 0.128 % |
| agitated | 32.2 % | 152 | 41.0 | 51.8 | 0 | - |
| unknown | 17.6 % | 199 | 19.0 | 21.6 | 184 | -0.062 % |

**Regime**: false changes 59 of 642 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.3 % | 90 | 19.0 | 25.4 | 281 | 0.315 % |
| rising agitated | 15.4 % | 98 | 29.0 | 38.4 | 0 | - |
| choppy calm | 12.1 % | 141 | 19.0 | 21.0 | 428 | -0.214 % |
| choppy agitated | 6.9 % | 86 | 19.0 | 19.6 | 0 | - |
| falling calm | 28.8 % | 154 | 31.5 | 45.8 | 1631 | 0.185 % |
| falling agitated | 9.9 % | 75 | 32.0 | 32.4 | 0 | - |
| unknown | 17.6 % | 199 | 19.0 | 21.6 | 184 | -0.062 % |
