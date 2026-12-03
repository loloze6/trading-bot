# Backtest of 096-02_close-below-high-decline_1d

- Plan: `../../../../03_test_plan/night20261203_r02_run/plans/096-02_close-below-high-decline_1d.md`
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
| w10 | 15 | -0.044312 | -9.756 |
| w11 | 0 | None | 0.0 |
| w12 | 26 | -0.028857 | 5.601 |
| w13 | 28 | 0.040594 | 2.688 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 46 | -0.134229 | -17.731 |
| w19 | 11 | 0.061725 | 7.361 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.007279 | -16.196 |
| w23 | 8 | 0.136552 | 13.427 |
| w24 | 25 | -0.096773 | -33.091 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 30 | 0.174746 | 26.703 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.370384 | -17.174 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 26 | 0.049859 | -24.8 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.162805 | -42.206 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.130188 | -6.648 |
| w31 | 38 | 0.14352 | 4.746 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 16 | 0.105076 | 17.016 |
| w13 | 21 | -0.041018 | -14.765 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 46 | 0.092115 | 18.352 |
| w19 | 24 | 0.205493 | 36.016 |
| w20 | 3 | -0.1268 | -2.657 |
| w21 | 14 | -0.014869 | -1.31 |
| w22 | 53 | -0.106537 | -34.944 |
| w23 | 81 | 0.069938 | 24.294 |
| w24 | 26 | -0.027044 | -15.463 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 46 | -0.127044 | -38.067 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.027034 | 1.196 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 24 | -0.147215 | -19.765 |
| w28 | 0 | None | 0.0 |
| w29 | 31 | 0.025484 | -8.676 |
| w30 | 12 | 0.083535 | 5.31 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | -0.146157 | -31.489 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 19 | -0.037083 | -23.221 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.116032 | -24.937 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | 0.061732 | 3.908 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.620212 | -50.499 |
| w22 | 35 | 0.002749 | -17.924 |
| w23 | 32 | 0.20022 | 26.52 |
| w24 | 25 | -0.008801 | -7.929 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.049064 | -16.498 |
| w28 | 0 | None | 0.0 |
| w29 | 29 | 0.004491 | -5.197 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.011697 | 8.91 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | 0.098468 | 15.703 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 57 | 0.013777 | -22.396 |
| w23 | 30 | 0.187453 | 50.93 |
| w24 | 16 | -0.054618 | -28.548 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.223139 | -30.292 |
| w28 | 0 | None | 0.0 |
| w29 | 35 | -0.068496 | -14.559 |
| w30 | 15 | -0.020658 | -1.637 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.001075 | 0.0 |
| w4 | 6 | 0.125448 | 12.326 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | -0.072645 | -8.203 |
| w8 | 22 | 0.06479 | 15.322 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 18 | 0.021425 | -1.991 |
| w14 | 15 | -0.11745 | -22.086 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 52 | -0.008336 | 12.076 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | 0.030692 | 1.188 |
| w22 | 18 | -0.131121 | -29.649 |
| w23 | 37 | -0.164183 | -38.274 |
| w24 | 20 | 0.051802 | 3.818 |
| w25 | 34 | -0.116677 | -27.455 |
| w26 | 0 | None | 0.0 |
| w27 | 24 | -0.057434 | -29.688 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.191459 | -25.87 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.078805 | 10.211 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 19 | -0.202543 | -36.392 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.12362 | -24.596 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 23 | 0.001062 | 22.547 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | 0.134794 | 15.504 |
| w22 | 11 | 0.142628 | 13.023 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.021323 | -20.261 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.20422 | -38.048 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.071281 | -14.207 |
| w30 | 26 | -0.050689 | 8.971 |
| w31 | 0 | None | 0.0 |
| w32 | 33 | 0.125097 | 33.652 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 17 | -0.041446 | 3.559 |
| w24 | 16 | 0.00693 | -14.11 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.038543 | -17.624 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.016657 | -2.156 |
| w30 | 29 | 0.005934 | 15.709 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 66 | -0.07556 | 1.759 |
| w20 | 0 | None | 0.0 |
| w21 | 49 | 0.038158 | 8.398 |
| w22 | 58 | -0.007017 | -11.469 |
| w23 | 19 | -0.063469 | -0.917 |
| w24 | 18 | -0.003834 | -13.134 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 36 | 0.028411 | -5.205 |
| w30 | 29 | -0.091996 | 21.007 |
| w31 | 0 | None | 0.0 |
| w32 | 29 | 0.11859 | 16.333 |


## The regime (common/regime.md, A regime's measures)

21913 coin-days, 2553 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 40 of 306 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 134 | 38.5 | 52.7 | 44 | -0.135 % |
| choppy | 21.9 % | 188 | 22.0 | 25.5 | 2466 | -0.214 % |
| falling | 45.8 % | 164 | 62.5 | 61.2 | 43 | 0.706 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 24 of 301 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 166 | 69.5 | 64.6 | 2526 | -0.196 % |
| agitated | 33.4 % | 140 | 40.5 | 52.3 | 0 | - |
| unknown | 17.6 % | 175 | 19.0 | 22.1 | 27 | -0.310 % |

**Regime**: false changes 52 of 555 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 78 | 20.5 | 30.3 | 44 | -0.135 % |
| rising agitated | 16.5 % | 83 | 27.0 | 43.5 | 0 | - |
| choppy calm | 11.5 % | 114 | 19.0 | 22.2 | 2439 | -0.213 % |
| choppy agitated | 6.5 % | 72 | 19.0 | 19.7 | 0 | - |
| falling calm | 26.6 % | 136 | 31.5 | 42.9 | 43 | 0.706 % |
| falling agitated | 10.4 % | 77 | 29.0 | 29.7 | 0 | - |
| unknown | 17.6 % | 175 | 19.0 | 22.1 | 27 | -0.310 % |
