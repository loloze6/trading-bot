# Backtest of 133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce_1d

- Plan: `../../../../03_test_plan/n1218_strongweak_run/plans/133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP as LTCUSD, ADAUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, TRXUSD, LDOUSD, ATOMUSD, DOTUSD, FILUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 3 | 0.019423 | 2.096 |
| w5 | 9 | -0.022624 | 1.592 |
| w6 | 4 | 0.129384 | 8.401 |
| w7 | 3 | -0.070622 | -0.46 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.043084 | 2.388 |
| w11 | 1 | 0.017811 | 0.299 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.015645 | 0.338 |
| w14 | 1 | -0.039698 | -0.724 |
| w15 | 5 | -0.048644 | -1.669 |
| w16 | 6 | -0.128039 | -5.62 |
| w17 | 5 | 0.288203 | 15.482 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.168241 | -4.403 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.027812 | -1.236 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | -0.21469 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.185799 | -6.383 |
| w28 | 6 | -0.087554 | -4.121 |
| w29 | 1 | 0.038238 | 0.34 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 3 | 0.100716 | 2.275 |
| w15 | 0 | None | 0.0 |
| w16 | 3 | 0.160803 | 6.976 |
| w17 | 6 | 0.030804 | 2.818 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.011366 | -1.694 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.112864 | 7.111 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.020106 | 0.0 |
| w28 | 9 | 0.062148 | 1.967 |
| w29 | 1 | -0.00502 | -0.057 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.003795 | 0.05 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.112998 | 1.443 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.17242 | 3.382 |
| w16 | 5 | -0.038789 | -0.777 |
| w17 | 10 | 0.368083 | 28.407 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.192225 | -7.182 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | None | -0.095 |
| w26 | 1 | 0.038746 | 0.501 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | -0.206652 | 0.0 |
| w29 | 1 | -0.047883 | -2.037 |
| w30 | 0 | -0.058354 | 0.0 |
| w31 | 2 | 0.179874 | 9.073 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | 0.038112 | 1.217 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | -0.043141 | 0.0 |
| w26 | 1 | -0.091338 | -2.042 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.141414 | -18.309 |
| w29 | 2 | 0.006919 | 0.039 |
| w30 | 5 | 0.034224 | -1.435 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | -0.096344 | -6.334 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.020735 | -1.15 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.001393 | 0.183 |
| w25 | 7 | 0.159667 | 9.372 |
| w26 | 3 | -0.086787 | -4.827 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | -0.144041 | -8.389 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.182368 | 6.531 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.009844 | -1.582 |
| w21 | 1 | -0.038287 | -0.862 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.027861 | 1.106 |
| w26 | 4 | 0.058829 | 3.274 |
| w27 | 1 | -0.014741 | 0.258 |
| w28 | 5 | 0.042731 | 0.891 |
| w29 | 1 | -0.013794 | -0.381 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.246247 | -8.029 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.01681 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.087324 | -3.738 |
| w26 | 5 | 0.035034 | 0.528 |
| w27 | 1 | 0.087703 | 0.795 |
| w28 | 10 | -0.076763 | -9.863 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.026221 | 0.252 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | 0.03093 | 0.53 |
| w16 | 5 | -0.10006 | -4.365 |
| w17 | 10 | 0.084448 | 5.911 |
| w18 | 6 | -0.046029 | -3.797 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.028465 | -0.783 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.109752 | -1.988 |
| w28 | 2 | -0.010675 | -1.15 |
| w29 | 1 | -0.04448 | -0.707 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 1 | 0.012882 | 0.062 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.088822 | 4.104 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.035108 | -0.522 |
| w28 | 6 | -0.057306 | -4.778 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.028988 | -0.677 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.072161 | -3.925 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.03764 | 1.676 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.005717 | -0.695 |
| w26 | 2 | -0.007846 | -2.399 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.243061 | -15.104 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.021304 | -2.654 |
| w31 | 2 | -0.027996 | -2.002 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.105513 | 4.399 |
| w14 | 0 | -0.072575 | 0.0 |
| w15 | 1 | 0.319003 | 10.95 |
| w16 | 6 | 0.075199 | 8.824 |
| w17 | 5 | 0.127037 | 2.87 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.005544 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.130684 | 1.548 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.07646 | -0.243 |
| w28 | 2 | 0.048523 | 1.745 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25203 coin-days, 316 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 54 of 371 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.5 % | 165 | 35.0 | 46.6 | 167 | 0.197 % |
| choppy | 23.4 % | 228 | 22.0 | 25.9 | 60 | 0.490 % |
| falling | 46.0 % | 185 | 63.0 | 62.7 | 89 | -0.443 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 368 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.9 % | 201 | 67.0 | 62.6 | 0 | - |
| agitated | 31.6 % | 160 | 40.0 | 49.8 | 316 | 0.072 % |
| unknown | 18.5 % | 214 | 19.0 | 21.8 | 0 | - |

**Regime**: false changes 65 of 667 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.8 % | 93 | 20.0 | 26.7 | 0 | - |
| rising agitated | 15.0 % | 100 | 27.0 | 37.9 | 167 | 0.197 % |
| choppy calm | 12.6 % | 146 | 19.0 | 21.7 | 0 | - |
| choppy agitated | 6.4 % | 81 | 19.0 | 19.9 | 60 | 0.490 % |
| falling calm | 27.5 % | 160 | 29.5 | 43.3 | 0 | - |
| falling agitated | 10.1 % | 80 | 30.0 | 31.9 | 89 | -0.443 % |
| unknown | 18.5 % | 214 | 19.0 | 21.8 | 0 | - |
