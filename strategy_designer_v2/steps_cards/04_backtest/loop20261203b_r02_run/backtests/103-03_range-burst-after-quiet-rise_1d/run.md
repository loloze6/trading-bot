# Backtest of 103-03_range-burst-after-quiet-rise_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/103-03_range-burst-after-quiet-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 7 | 0.072771 | 7.184 |
| w15 | 28 | 0.139222 | -0.29 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | -0.176553 | -45.681 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | 0.062518 | 38.463 |
| w23 | 12 | 0.176267 | 59.932 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.076311 | 10.46 |
| w27 | 8 | 0.085436 | 9.388 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.035115 | 5.257 |
| w30 | 20 | -0.0891 | 4.734 |
| w31 | 3 | 0.015893 | -19.807 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 25 | 0.147064 | -7.425 |
| w20 | 0 | None | 0.0 |
| w21 | 22 | 0.151416 | -21.412 |
| w22 | 21 | 0.051713 | 9.684 |
| w23 | 8 | 0.030794 | -1.854 |
| w24 | 6 | 0.022119 | 5.626 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.00474 | -21.695 |
| w30 | 18 | 0.084615 | -18.141 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | -0.232386 | -25.553 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.116083 | 0.002 |
| w16 | 5 | 0.014586 | 42.386 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | 0.001279 | 0.021 |
| w19 | 21 | -0.14818 | -39.122 |
| w20 | 1 | -0.024732 | -7.427 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | 0.209597 | -2.173 |
| w25 | 5 | 0.18706 | -7.55 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.009636 | -12.822 |
| w30 | 5 | -0.025264 | 9.804 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.003215 | 8.611 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.022923 | -5.966 |
| w30 | 8 | 0.058007 | 2.491 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.050561 | 21.394 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | -0.048764 | 27.047 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.079829 | 7.513 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | 0.003496 | -19.358 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.620212 | 55.497 |
| w22 | 21 | 0.101178 | 2.473 |
| w23 | 17 | -0.226585 | -32.033 |
| w24 | 13 | -0.099025 | -11.242 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.13711 | 15.661 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.140538 | -7.056 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.06014 | -6.722 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 16 | 0.078246 | -2.917 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.009726 | 0.135 |
| w11 | 6 | 0.000558 | 6.246 |
| w12 | 12 | -0.080338 | -18.057 |
| w13 | 9 | 0.074344 | 30.609 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 13 | -0.188017 | -26.665 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.068523 | -14.963 |
| w24 | 10 | -0.079839 | -6.938 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.094465 | 15.595 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 8 | -0.052028 | -7.499 |
| w24 | 7 | 0.078692 | 11.836 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.088385 | 8.941 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.043531 | -16.101 |
| w30 | 13 | 0.076731 | -13.591 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | 0.115705 | -2.606 |
| w14 | 8 | 0.187688 | 59.193 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.056843 | 1.834 |
| w18 | 29 | 0.039501 | 14.511 |
| w19 | 2 | 0.016407 | -4.398 |
| w21 | 0 | -0.201891 | 0.0 |
| w22 | 0 | -0.092648 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.034783 | 2.386 |
| w25 | 14 | 0.015738 | 1.628 |
| w26 | 7 | 0.047926 | -7.615 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.101157 | 32.607 |
| w30 | 12 | 0.000906 | -8.712 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.097085 | -2.585 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 9 | -0.063322 | -10.174 |
| w13 | 10 | -0.023428 | 8.317 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | -0.077097 | -12.471 |
| w19 | 11 | -0.119633 | -34.579 |
| w20 | 2 | 0.064869 | 0.479 |
| w21 | 10 | 0.009067 | 2.242 |
| w22 | 29 | 0.027104 | 16.263 |
| w23 | 29 | 0.017455 | -26.585 |
| w24 | 20 | 0.043945 | 18.503 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | 0.136374 | 48.284 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.094852 | -18.553 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.238227 | -36.878 |
| w22 | 6 | -0.152738 | -10.373 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.055335 | 21.057 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.0251 | 47.888 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.043182 | 0.212 |
| w30 | 16 | 0.004944 | -5.668 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | 0.074277 | -21.197 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 17 | 0.080245 | -29.999 |
| w24 | 19 | 0.033151 | 9.495 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.05977 | 52.456 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.239854 | 14.798 |
| w30 | 7 | -0.294709 | -9.369 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.264498 | 38.963 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 2530 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 97 | -0.068 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 2349 | 0.079 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 84 | -0.329 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 2462 | 0.067 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 68 | -0.215 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 94 | -0.077 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 2287 | 0.089 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 81 | -0.390 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 68 | -0.215 % |
