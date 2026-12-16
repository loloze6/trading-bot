# Backtest of 107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.062009 | -9.104 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 1 | -0.157437 | -7.753 |
| w15 | 17 | 0.202936 | 133.255 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.148982 | -6.505 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.0866 | 0.0 |
| w22 | 0 | -0.139205 | 0.0 |
| w23 | 0 | -0.007946 | 0.0 |
| w24 | 9 | -0.145991 | -12.752 |
| w25 | 0 | -0.136734 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.09445 | -5.065 |
| w30 | 11 | -0.016074 | -24.974 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | -0.026521 | 11.948 |
| w16 | 6 | -0.037338 | 2.762 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.069437 | 24.286 |
| w19 | 3 | -0.086282 | -3.878 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.192125 | -3.022 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 10 | 0.023191 | 9.545 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 15 | 0.098891 | 44.472 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.152519 | -4.277 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.11772 | 139.515 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.10391 | 29.324 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.027733 | 1.252 |
| w23 | 1 | -0.129059 | -2.431 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.07582 | -2.547 |
| w30 | 3 | -0.027748 | -5.712 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.008856 | 5.172 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.161424 | 14.823 |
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
| w17 | 3 | -0.030078 | -2.8 |
| w18 | 1 | -0.117872 | -8.946 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.095776 | -1.953 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.086201 | 17.94 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.018229 | 0.0 |
| w30 | 10 | 0.039615 | -10.484 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 10 | 0.082933 | 86.258 |
| w5 | 0 | None | 0.0 |
| w6 | 19 | 0.076099 | 63.623 |
| w7 | 10 | 0.091224 | 15.537 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.043511 | -2.605 |
| w11 | 27 | 0.128386 | 41.552 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.098504 | -11.535 |
| w14 | 16 | 0.121582 | 56.057 |
| w15 | 3 | -0.157203 | -4.652 |
| w16 | 4 | 0.371535 | 39.395 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | 0.010188 | -1.696 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.114703 | 1.886 |
| w23 | 25 | -0.128408 | -19.111 |
| w24 | 9 | -0.012233 | 7.594 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.047683 | -10.828 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | 0.023923 | 12.425 |
| w2 | 13 | 0.157879 | 61.455 |
| w3 | 35 | 0.025696 | 96.968 |
| w4 | 4 | -0.050363 | -40.744 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.0575 | -1.936 |
| w11 | 6 | 0.14654 | 51.701 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.106022 | -2.531 |
| w14 | 17 | 0.110323 | 30.625 |
| w15 | 34 | -0.042487 | 107.179 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.120149 | -13.697 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.145193 | -8.373 |
| w23 | 20 | 0.065684 | -10.252 |
| w24 | 14 | -0.013436 | 21.825 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.096037 | 6.78 |
| w28 | 10 | -0.030846 | -2.126 |
| w29 | 18 | -0.002539 | -0.142 |
| w30 | 15 | 0.027572 | -7.405 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.059177 | -1.053 |
| w11 | 12 | 0.083723 | 16.571 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.028495 | 3.444 |
| w14 | 1 | -0.121209 | -6.749 |
| w15 | 1 | -0.181294 | -2.798 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.13214 | -25.117 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.094121 | 3.431 |
| w25 | 1 | -0.119783 | 1.873 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.017692 | 5.656 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.134236 | 6.487 |
| w30 | 16 | -0.104219 | -21.813 |
| w31 | 0 | -0.034074 | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 2 | -0.053533 | -2.9 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.004879 | 3.762 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.076875 | -1.006 |
| w30 | 10 | 0.10464 | 2.246 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | -0.122484 | -3.52 |
| w25 | 4 | 0.179131 | 9.424 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.06139 | -15.775 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | -0.116318 | -2.209 |
| w23 | 21 | 0.014513 | -7.446 |
| w24 | 22 | 0.208825 | 269.026 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.042988 | -3.452 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.027834 | 0.0 |
| w30 | 7 | 0.027752 | -8.916 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.161725 | -16.087 |


## The regime (common/regime.md, A regime's measures)

26908 coin-days, 2661 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 398 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 185 | 35.0 | 48.2 | 2570 | 0.307 % |
| choppy | 21.8 % | 240 | 20.0 | 24.5 | 91 | 0.258 % |
| falling | 45.0 % | 194 | 63.0 | 62.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 399 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.6 % | 206 | 57.0 | 60.9 | 2488 | 0.277 % |
| agitated | 34.3 % | 179 | 45.0 | 51.6 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 173 | 0.722 % |

**Regime**: false changes 66 of 705 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.9 % | 109 | 20.0 | 29.4 | 2413 | 0.278 % |
| rising agitated | 15.2 % | 107 | 28.0 | 38.3 | 0 | - |
| choppy calm | 10.7 % | 136 | 19.0 | 21.2 | 75 | 0.244 % |
| choppy agitated | 6.7 % | 92 | 19.0 | 19.5 | 0 | - |
| falling calm | 24.0 % | 149 | 28.0 | 43.3 | 0 | - |
| falling agitated | 12.4 % | 98 | 31.0 | 34.2 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 173 | 0.722 % |
