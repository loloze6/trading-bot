# Backtest of 133-01.b1_tested-low-breaks-when-falling_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-01.b1_tested-low-breaks-when-falling_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.069613 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 14 | -0.271011 | -51.053 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 1 | 0.16535 | 20.106 |
| w9 | 4 | 0.034004 | 17.732 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | -0.06464 | -3.753 |
| w13 | 3 | -0.051916 | -18.134 |
| w14 | 7 | -0.016906 | -9.467 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 10 | 0.050015 | 1.468 |
| w20 | 2 | -0.035155 | -1.084 |
| w21 | 11 | 0.026619 | -2.904 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | -0.051696 | -11.759 |
| w25 | 6 | -0.011765 | -3.763 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.018792 | -17.634 |
| w28 | 1 | 0.283519 | 9.793 |
| w29 | 4 | -0.089441 | -8.885 |
| w30 | 3 | -0.042108 | 3.943 |
| w31 | 13 | -0.074351 | -12.478 |
| w32 | 4 | 0.033431 | -5.918 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.082738 | 8.804 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.103824 | -32.585 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.045459 | -20.461 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.02685 | -26.025 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.037261 | -23.307 |
| w30 | 1 | 0.117534 | 9.8 |
| w31 | 8 | -0.179278 | -24.66 |
| w32 | 2 | 0.003186 | 0.648 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 2 | -0.023539 | 0.523 |
| w9 | 4 | 0.051 | 9.877 |
| w10 | 3 | -0.063665 | -6.572 |
| w11 | 0 | None | 0.0 |
| w12 | 6 | -0.060531 | -5.969 |
| w13 | 3 | -0.166445 | -30.775 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.031413 | 6.155 |
| w20 | 0 | None | 0.0 |
| w21 | 16 | -0.019955 | -10.316 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.072263 | -2.368 |
| w25 | 1 | 0.028514 | 5.669 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.048936 | -5.727 |
| w32 | 3 | 0.055427 | -1.812 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | 0.060744 | -3.153 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.000694 | -3.469 |
| w27 | 4 | 0.035521 | -1.279 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.10916 | 20.886 |
| w32 | 12 | 0.088296 | 23.311 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 8 | -0.011592 | 8.777 |
| w19 | 3 | 0.013797 | 21.608 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | 0.016761 | 34.434 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.027352 | 1.205 |
| w24 | 8 | 0.021341 | -48.266 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.015411 | -32.428 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.127369 | 8.827 |
| w30 | 9 | 0.09098 | 10.377 |
| w31 | 6 | -0.006878 | 14.763 |
| w32 | 9 | 0.025316 | -13.31 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.004883 | -7.478 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.024655 | 12.647 |
| w19 | 4 | -0.024023 | -7.048 |
| w20 | 3 | 0.065095 | 23.523 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 11 | 0.10095 | 8.962 |
| w24 | 7 | 0.058026 | 2.901 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.040439 | -2.231 |
| w27 | 6 | 0.075326 | -16.94 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.025488 | -6.742 |
| w30 | 1 | 0.059525 | 1.436 |
| w31 | 8 | -0.110245 | -18.383 |
| w32 | 11 | 0.089867 | 12.001 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.017918 | 0.631 |
| w11 | 0 | None | 0.0 |
| w12 | 11 | 0.138838 | 13.368 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | 0.031531 | 11.232 |
| w22 | 2 | -0.02418 | -4.986 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | 0.094152 | -1.139 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.005797 | 0.575 |
| w27 | 4 | -0.105313 | -34.665 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.011234 | 21.323 |
| w32 | 7 | 0.095915 | -40.234 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 2 | 0.072721 | 27.616 |
| w9 | 0 | None | 0.0 |
| w10 | 12 | 0.071664 | 2.05 |
| w11 | 6 | 0.02372 | 7.721 |
| w12 | 1 | 0.094939 | 13.662 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | 0.019612 | -7.004 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.055428 | -1.491 |
| w18 | 0 | None | 0.0 |
| w19 | 11 | 0.103656 | 12.343 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.017889 | -39.509 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.075204 | 13.294 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.095448 | -4.384 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.003027 | 11.365 |
| w32 | 12 | 0.104171 | 36.762 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 4 | 0.027067 | 2.564 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.097191 | 6.302 |
| w22 | 0 | None | 0.0 |
| w23 | 10 | 0.020343 | 16.832 |
| w24 | 3 | 0.080345 | 7.785 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.106163 | 4.152 |
| w27 | 1 | 0.038969 | 0.652 |
| w28 | 6 | -0.166824 | -8.613 |
| w29 | 13 | -0.054277 | -29.654 |
| w30 | 1 | 0.500668 | 17.694 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.068882 | 13.335 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.10078 | -9.694 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.067584 | 10.198 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.108406 | 13.157 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.081692 | -2.794 |
| w30 | 5 | -0.107804 | -15.682 |
| w31 | 5 | -0.014234 | 2.84 |
| w32 | 10 | 0.003586 | -13.086 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.012382 | 7.699 |
| w24 | 9 | -0.043919 | -38.325 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.023579 | -2.42 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.096093 | 4.266 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.051807 | 45.501 |
| w24 | 1 | 0.051067 | -0.323 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.115379 | 2.067 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.081875 | 3.223 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | None | -0.028 |
| w32 | 30 | -0.055986 | -34.949 |


## The regime (common/regime.md, A regime's measures)

29213 coin-days, 1728 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 442 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.9 % | 190 | 35.0 | 46.0 | 0 | - |
| choppy | 23.4 % | 267 | 22.0 | 25.7 | 11 | -1.606 % |
| falling | 46.7 % | 225 | 61.0 | 60.6 | 1717 | -0.081 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.9 % | 215 | 63.0 | 60.9 | 1198 | -0.117 % |
| agitated | 30.4 % | 172 | 41.5 | 51.6 | 230 | -0.070 % |
| unknown | 24.8 % | 243 | 19.0 | 29.8 | 300 | -0.004 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.0 % | 99 | 16.0 | 23.5 | 0 | - |
| rising agitated | 13.7 % | 104 | 28.0 | 38.4 | 0 | - |
| choppy calm | 11.0 % | 146 | 19.0 | 21.9 | 10 | -0.824 % |
| choppy agitated | 6.0 % | 88 | 19.0 | 20.0 | 0 | - |
| falling calm | 25.9 % | 170 | 31.0 | 44.5 | 1188 | -0.111 % |
| falling agitated | 10.7 % | 91 | 33.0 | 34.2 | 230 | -0.070 % |
| unknown | 24.8 % | 243 | 19.0 | 29.8 | 300 | -0.004 % |
