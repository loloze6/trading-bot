# Backtest of 066-01_choppy-calm-low-close-continues_1d

- Plan: `../../../../03_test_plan/night20261203_r02_run/plans/066-01_choppy-calm-low-close-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM as BTCUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, ADAUSD, LTCUSD, GRTUSD, ALGOUSD, DOTUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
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
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 15 | -0.058029 | -9.803 |
| w11 | 0 | None | 0.0 |
| w12 | 26 | 0.007335 | 3.156 |
| w13 | 28 | 0.044382 | 1.188 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 49 | -0.112074 | -18.233 |
| w19 | 11 | 0.081456 | 8.108 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.032305 | -13.677 |
| w23 | 13 | 0.065416 | 3.43 |
| w24 | 32 | -0.079534 | -25.425 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 30 | 0.137615 | 25.505 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.397496 | -3.829 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 30 | 0.01447 | -9.569 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.129795 | -17.871 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | -0.123146 | -10.8 |
| w31 | 37 | 0.144338 | 6.575 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 21 | 0.06701 | 8.198 |
| w13 | 21 | -0.057259 | -14.827 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 51 | 0.057592 | 10.361 |
| w19 | 21 | 0.201745 | 32.89 |
| w20 | 2 | -0.136649 | -5.544 |
| w21 | 20 | -0.012948 | -2.515 |
| w22 | 57 | -0.109746 | -26.468 |
| w23 | 78 | 0.071596 | 4.877 |
| w24 | 29 | -0.032987 | -11.796 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 48 | -0.115477 | -33.799 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.046181 | -10.222 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 24 | -0.14614 | -21.764 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | -0.015434 | -8.506 |
| w30 | 13 | 0.072441 | 8.558 |
| w31 | 0 | None | 0.0 |
| w32 | 17 | -0.181717 | -24.561 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 17 | 0.016437 | -11.519 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.122448 | -21.722 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.011392 | 0.42 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | -0.620212 | -15.621 |
| w22 | 36 | 0.008295 | -9.918 |
| w23 | 38 | 0.152647 | 23.843 |
| w24 | 22 | 0.001256 | -8.382 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.037145 | -6.501 |
| w28 | 0 | None | 0.0 |
| w29 | 35 | -0.023642 | -11.2 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.021753 | 2.177 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | 0.073241 | 14.261 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 65 | 0.065952 | -13.616 |
| w23 | 30 | 0.122511 | 27.778 |
| w24 | 14 | -0.035873 | -13.501 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.217276 | -4.368 |
| w28 | 0 | None | 0.0 |
| w29 | 36 | -0.067326 | -17.109 |
| w30 | 14 | -0.03307 | 0.69 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.049104 | 0.0 |
| w4 | 4 | 0.127741 | 9.974 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 9 | -0.086457 | -6.537 |
| w8 | 21 | 0.0754 | 12.651 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 22 | 0.0395 | 0.068 |
| w14 | 17 | -0.107408 | -14.915 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 62 | -0.008051 | -2.274 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | 0.003365 | 1.032 |
| w22 | 17 | -0.083731 | -11.067 |
| w23 | 40 | -0.184712 | -28.839 |
| w24 | 19 | 0.065177 | 1.643 |
| w25 | 37 | -0.089217 | -27.258 |
| w26 | 0 | None | 0.0 |
| w27 | 24 | -0.059989 | -23.592 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.193429 | -27.246 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.083297 | 7.158 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 16 | -0.100477 | -23.478 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.169303 | -22.129 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 24 | 0.009592 | 9.796 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.05956 | 7.357 |
| w22 | 14 | 0.137027 | 13.762 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | 0.008576 | -11.304 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.233416 | -31.047 |
| w28 | 0 | None | 0.0 |
| w29 | 39 | -0.068902 | -15.114 |
| w30 | 28 | -0.071288 | -2.428 |
| w31 | 0 | None | 0.0 |
| w32 | 34 | 0.101914 | 11.294 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 16 | -0.039195 | -3.184 |
| w24 | 14 | 0.050035 | -3.04 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.070574 | -11.633 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.067471 | -11.074 |
| w30 | 34 | -0.003401 | 4.197 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 67 | -0.081738 | -3.17 |
| w20 | 0 | None | 0.0 |
| w21 | 57 | 0.045626 | 3.471 |
| w22 | 58 | 0.014088 | -14.261 |
| w23 | 16 | -0.065962 | -3.688 |
| w24 | 17 | -0.019692 | -9.576 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 42 | -0.041662 | -14.0 |
| w30 | 31 | -0.078029 | -4.616 |
| w31 | 0 | None | 0.0 |
| w32 | 31 | 0.091894 | 13.145 |


## The regime (common/regime.md, A regime's measures)

21913 coin-days, 2422 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 40 of 306 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 134 | 38.5 | 52.7 | 0 | - |
| choppy | 21.9 % | 188 | 22.0 | 25.5 | 2422 | -0.182 % |
| falling | 45.8 % | 164 | 62.5 | 61.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 24 of 301 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 166 | 69.5 | 64.6 | 2422 | -0.182 % |
| agitated | 33.4 % | 140 | 40.5 | 52.3 | 0 | - |
| unknown | 17.6 % | 175 | 19.0 | 22.1 | 0 | - |

**Regime**: false changes 52 of 555 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 78 | 20.5 | 30.3 | 0 | - |
| rising agitated | 16.5 % | 83 | 27.0 | 43.5 | 0 | - |
| choppy calm | 11.5 % | 114 | 19.0 | 22.2 | 2422 | -0.182 % |
| choppy agitated | 6.5 % | 72 | 19.0 | 19.7 | 0 | - |
| falling calm | 26.6 % | 136 | 31.5 | 42.9 | 0 | - |
| falling agitated | 10.4 % | 77 | 29.0 | 29.7 | 0 | - |
| unknown | 17.6 % | 175 | 19.0 | 22.1 | 0 | - |
