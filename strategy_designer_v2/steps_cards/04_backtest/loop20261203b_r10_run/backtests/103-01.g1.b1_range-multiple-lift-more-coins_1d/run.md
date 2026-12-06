# Backtest of 103-01.g1.b1_range-multiple-lift-more-coins_1d

- Plan: `../../../../03_test_plan/loop20261203b_r10_run/plans/103-01.g1.b1_range-multiple-lift-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, ZEC, CRV, FIL, DOGE, INJ, LTC, ADA, GRT, AAVE, ATOM as BTCUSD, TRXUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, INJUSD, LTCUSD, ADAUSD, GRTUSD, AAVEUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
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
| w10 | 6 | 0.020775 | 5.619 |
| w11 | 0 | None | 0.0 |
| w12 | 11 | -0.054235 | -8.151 |
| w13 | 17 | -0.145202 | -16.473 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | 0.155698 | 11.625 |
| w19 | 5 | -0.049317 | -3.985 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.062893 | 18.105 |
| w23 | 8 | -0.054588 | -4.49 |
| w24 | 12 | 0.09226 | 31.412 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.161044 | -15.883 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.415209 | 21.454 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 13 | 0.080723 | 10.832 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.365545 | 50.654 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.037721 | -0.245 |
| w31 | 23 | -0.176631 | -13.06 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | 0.027086 | -1.847 |
| w16 | 6 | 0.081524 | 14.736 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | -0.020351 | 3.28 |
| w19 | 27 | -0.10767 | -16.46 |
| w20 | 4 | -0.124783 | -5.232 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 24 | 0.056657 | 1.223 |
| w25 | 6 | -0.002476 | -5.335 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.024222 | -0.331 |
| w30 | 4 | 0.012166 | 6.54 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 19 | 0.012293 | -11.615 |
| w24 | 16 | -0.064948 | -3.796 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.169869 | 41.257 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.14761 | 22.713 |
| w30 | 5 | -0.154688 | -8.674 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.155917 | 24.477 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | -0.015644 | 14.518 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.109089 | 23.494 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.063905 | -4.372 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.620212 | 36.524 |
| w22 | 18 | -0.019289 | -3.126 |
| w23 | 12 | -0.181958 | -16.565 |
| w24 | 17 | -0.019757 | 5.06 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.125025 | 9.731 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.066191 | -8.327 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.046563 | -6.407 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.082995 | 8.702 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.03293 | 2.591 |
| w30 | 6 | -0.01952 | -3.952 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.125042 | 17.53 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 1 | -0.11208 | -0.037 |
| w4 | 5 | -0.109426 | -3.895 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | -0.02018 | -1.716 |
| w8 | 7 | -0.042423 | -7.549 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.021359 | -1.691 |
| w14 | 11 | 0.058429 | 11.87 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | 0.05907 | 4.281 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | 0.063356 | 1.117 |
| w22 | 5 | 0.188643 | 17.393 |
| w23 | 22 | 0.248326 | 22.533 |
| w24 | 8 | -0.094607 | -8.753 |
| w25 | 20 | 0.080259 | 16.055 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.045249 | 16.28 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.150528 | 18.454 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.095564 | -7.682 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | -0.143744 | -21.653 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | -0.107644 | -1.205 |
| w23 | 5 | -0.14231 | -21.938 |
| w24 | 11 | 0.071804 | 29.072 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.37 | 32.087 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.070302 | 12.863 |
| w30 | 2 | 0.058997 | -0.161 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.074765 | 16.914 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.095225 | 11.422 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.004379 | -9.11 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 14 | 0.107166 | 29.883 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.064506 | -3.451 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.076091 | 7.986 |
| w30 | 3 | 0.077165 | 1.243 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.397555 | 12.28 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 20 | 0.077126 | -6.757 |
| w20 | 0 | None | 0.0 |
| w21 | 18 | -0.005341 | -14.153 |
| w22 | 33 | 0.020448 | 9.953 |
| w23 | 3 | 0.026086 | -1.998 |
| w24 | 12 | -0.002287 | 4.317 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.030536 | -2.427 |
| w30 | 13 | 0.072766 | -6.96 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.17209 | -17.981 |


## The regime (common/regime.md, A regime's measures)

21548 coin-days, 2418 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 48 of 320 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 142 | 36.0 | 49.1 | 63 | -0.134 % |
| choppy | 22.2 % | 194 | 22.0 | 24.7 | 2323 | 0.159 % |
| falling | 45.4 % | 161 | 61.0 | 60.8 | 32 | -0.033 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 315 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.0 % | 166 | 64.0 | 62.4 | 2359 | 0.150 % |
| agitated | 33.5 % | 137 | 40.0 | 52.6 | 0 | - |
| unknown | 18.5 % | 189 | 19.0 | 21.1 | 59 | 0.108 % |

**Regime**: false changes 63 of 572 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 77 | 22.0 | 30.5 | 60 | -0.129 % |
| rising agitated | 16.1 % | 88 | 26.5 | 39.3 | 0 | - |
| choppy calm | 10.8 % | 109 | 19.0 | 21.4 | 2270 | 0.161 % |
| choppy agitated | 7.2 % | 76 | 19.5 | 20.6 | 0 | - |
| falling calm | 26.3 % | 133 | 28.0 | 42.6 | 29 | -0.109 % |
| falling agitated | 10.2 % | 77 | 23.0 | 28.5 | 0 | - |
| unknown | 18.5 % | 189 | 19.0 | 21.1 | 59 | 0.108 % |
