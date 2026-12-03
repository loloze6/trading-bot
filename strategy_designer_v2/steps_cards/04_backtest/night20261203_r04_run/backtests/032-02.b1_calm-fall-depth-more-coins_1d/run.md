# Backtest of 032-02.b1_calm-fall-depth-more-coins_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/032-02.b1_calm-fall-depth-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 34 | -0.055054 | -1.503 |
| w9 | 26 | 0.04349 | 65.989 |
| w10 | 3 | -0.016377 | -2.668 |
| w11 | 0 | None | 0.0 |
| w12 | 12 | -0.112075 | -17.749 |
| w13 | 10 | -0.074653 | -5.671 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 39 | -0.070903 | -3.686 |
| w20 | 6 | 0.116282 | 24.667 |
| w21 | 17 | -0.011711 | 5.874 |
| w22 | 2 | -0.010156 | -2.411 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.008486 | -5.265 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.183766 | -17.041 |
| w31 | 6 | 0.152282 | 22.093 |
| w32 | 12 | -0.165344 | -9.267 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 9 | -0.137182 | -13.773 |
| w19 | 28 | 0.023804 | 17.823 |
| w20 | 3 | 0.075847 | 6.424 |
| w21 | 39 | -0.284631 | -2.768 |
| w22 | 14 | -0.228476 | -26.635 |
| w23 | 10 | -0.055704 | -2.721 |
| w24 | 13 | 0.036468 | -13.006 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.010648 | 0.632 |
| w27 | 13 | 0.025246 | -11.877 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.052286 | -11.004 |
| w30 | 11 | 0.041975 | 26.012 |
| w31 | 15 | 0.02541 | 3.768 |
| w32 | 33 | 0.135204 | 49.267 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 22 | -0.016407 | 7.302 |
| w13 | 4 | -0.139436 | -10.419 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.068316 | -7.546 |
| w19 | 13 | -0.069392 | -10.541 |
| w20 | 0 | None | 0.0 |
| w21 | 25 | -0.066562 | -10.809 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.248006 | -16.931 |
| w24 | 15 | -0.070757 | -11.673 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | 0.022245 | -6.558 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.074654 | 1.927 |
| w31 | 20 | 0.003718 | 3.542 |
| w32 | 31 | 0.009834 | -14.281 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 17 | 0.052338 | -18.422 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.043124 | -2.123 |
| w27 | 26 | -0.0342 | -21.265 |
| w28 | 0 | None | 0.0 |
| w29 | 43 | -0.034046 | -6.892 |
| w30 | 20 | 0.00813 | 1.854 |
| w31 | 6 | -0.184331 | -8.143 |
| w32 | 20 | 0.104983 | 9.773 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.03928 | -5.188 |
| w22 | 4 | -0.057943 | -3.266 |
| w23 | 22 | -0.129261 | -10.172 |
| w24 | 11 | 0.072865 | -4.502 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.040162 | -6.119 |
| w30 | 6 | 0.012946 | 7.09 |
| w31 | 29 | -0.01356 | -0.5 |
| w32 | 29 | 0.148315 | 60.699 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 19 | 0.054131 | -16.997 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.015356 | 2.211 |
| w27 | 27 | -0.062176 | -19.293 |
| w28 | 2 | -0.129606 | -1.075 |
| w29 | 26 | -0.079174 | -15.29 |
| w30 | 23 | -0.067788 | 16.248 |
| w31 | 28 | -0.069586 | -4.197 |
| w32 | 39 | 0.066086 | 25.052 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | -0.126376 | -12.653 |
| w14 | 12 | -0.147839 | -17.381 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 41 | 0.008796 | 9.042 |
| w21 | 0 | -0.151936 | 0.0 |
| w22 | 0 | -0.190773 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.089186 | -11.814 |
| w26 | 8 | -0.061262 | -10.491 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.030573 | -6.389 |
| w30 | 13 | -0.017685 | 3.334 |
| w31 | 5 | 0.345898 | 58.925 |
| w32 | 28 | 0.073644 | 11.085 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 25 | -0.092729 | -13.628 |
| w22 | 12 | -0.044928 | -9.483 |
| w23 | 33 | -0.147361 | 16.146 |
| w24 | 21 | 0.076949 | -16.684 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.037039 | -1.525 |
| w27 | 24 | 0.087516 | -18.278 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.082471 | -13.836 |
| w30 | 16 | -0.018473 | 13.206 |
| w31 | 27 | 0.021871 | -0.955 |
| w32 | 12 | -0.053542 | -7.663 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 7 | 0.01184 | -1.59 |
| w27 | 16 | -0.082986 | -22.595 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.065374 | -11.501 |
| w30 | 0 | None | 0.0 |
| w31 | 25 | 0.054616 | 6.709 |
| w32 | 4 | -0.125193 | -2.767 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.164563 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.080036 | -0.137 |
| w8 | 25 | -0.116648 | 13.524 |
| w9 | 28 | 0.020334 | 26.366 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 26 | 0.058601 | 22.21 |
| w13 | 10 | -0.116192 | -8.116 |
| w14 | 12 | -0.079503 | -11.766 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.06796 | -9.236 |
| w19 | 34 | -0.09604 | 5.305 |
| w20 | 7 | 0.058771 | 17.771 |
| w21 | 27 | -0.008355 | -11.404 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 26 | -0.113307 | -18.331 |
| w25 | 12 | -0.006428 | -4.594 |
| w26 | 12 | 0.025737 | 1.744 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.053216 | -8.73 |
| w30 | 0 | None | 0.0 |
| w31 | 24 | 0.02455 | 15.478 |
| w32 | 33 | 0.128627 | 36.551 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 5 | 0.094621 | 18.224 |
| w20 | 17 | 0.10371 | 35.783 |
| w21 | 19 | -0.01446 | -11.223 |
| w22 | 4 | -0.089559 | -5.734 |
| w23 | 35 | -0.071903 | 22.819 |
| w24 | 21 | -0.000986 | -23.901 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.008006 | 11.248 |
| w27 | 8 | -0.007254 | -7.511 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.061697 | -8.496 |
| w30 | 1 | 0.500668 | 14.249 |
| w31 | 29 | -0.012971 | -6.152 |
| w32 | 24 | -0.111537 | -10.255 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 5379 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 16 | -0.388 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 5363 | 0.014 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 5354 | 0.013 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 25 | -0.099 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 16 | -0.388 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 5338 | 0.014 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 25 | -0.099 % |
