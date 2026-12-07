# Backtest of 103-02.d1.b1.e1_agitated-uptrend-strong-close-continues_1d

- Plan: `../../../../03_test_plan/loop20261206_r03_run/plans/103-02.d1.b1.e1_agitated-uptrend-strong-close-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 55 | 0.100702 | 41.309 |
| w17 | 7 | -0.214412 | -5.989 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 16 | -0.125967 | -8.333 |
| w24 | 13 | 0.118093 | 12.345 |
| w25 | 32 | 0.167763 | 66.362 |
| w26 | 18 | 0.061082 | 4.266 |
| w27 | 2 | -0.087519 | -1.173 |
| w28 | 19 | -0.104556 | -24.658 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.061237 | -3.077 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 35 | 0.035531 | -1.023 |
| w16 | 29 | -0.126866 | 6.615 |
| w17 | 3 | 0.013548 | 8.023 |
| w18 | 19 | -0.047058 | -7.847 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 47 | -0.038316 | -7.935 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.026201 | -4.279 |
| w28 | 10 | -0.038005 | -4.832 |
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
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 15 | -0.078111 | -15.017 |
| w14 | 8 | -0.151815 | -10.386 |
| w15 | 3 | 0.007506 | -0.31 |
| w16 | 54 | 0.016724 | 38.263 |
| w17 | 9 | -0.2523 | -21.402 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.065447 | -5.355 |
| w26 | 11 | 0.15537 | 17.035 |
| w27 | 8 | -0.083441 | 0.868 |
| w28 | 10 | 0.017413 | -1.931 |
| w29 | 0 | None | 0.0 |
| w30 | 38 | 0.00523 | 23.758 |
| w31 | 11 | -0.049151 | -7.198 |
| w32 | 3 | -0.108095 | -3.668 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 20 | 0.029167 | -13.101 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.071507 | -1.763 |
| w28 | 27 | 0.088803 | 5.13 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.075705 | -4.92 |
| w23 | 1 | -0.038888 | -1.247 |
| w24 | 0 | None | 0.0 |
| w25 | 46 | 0.036702 | 32.542 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.098953 | -1.565 |
| w28 | 13 | 0.072744 | -3.051 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 25 | 0.062733 | -1.657 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | -0.045002 | -6.24 |
| w22 | 6 | -0.043698 | -0.424 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 32 | -0.046835 | -1.532 |
| w26 | 21 | -0.011876 | -10.275 |
| w27 | 16 | -0.1363 | -5.165 |
| w28 | 18 | 0.048826 | -5.662 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 55 | -0.14874 | 14.705 |
| w26 | 14 | -0.14811 | -20.257 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | -0.087119 | 2.161 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.047897 | -10.493 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.008575 | -3.221 |
| w28 | 12 | -0.020648 | -15.463 |
| w29 | 9 | -0.026303 | 0.609 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 13 | 0.047875 | 15.159 |
| w5 | 61 | 0.081056 | 99.487 |
| w6 | 17 | -0.064795 | -0.5 |
| w7 | 7 | -0.094973 | -8.691 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 18 | -0.077142 | 11.125 |
| w15 | 31 | 0.036224 | 24.884 |
| w16 | 51 | -0.058208 | 53.167 |
| w17 | 29 | -0.239114 | -11.24 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 54 | -0.00786 | 15.918 |
| w26 | 25 | -0.058809 | 11.733 |
| w27 | 1 | -0.050817 | -0.766 |
| w28 | 16 | 0.014056 | -12.218 |
| w29 | 9 | -0.043015 | 5.701 |
| w30 | 1 | -0.109469 | -1.895 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | -0.030431 | -10.381 |
| w23 | 3 | -0.095717 | -3.91 |
| w24 | 12 | -0.020854 | 0.02 |
| w25 | 48 | -0.023298 | 23.097 |
| w26 | 14 | -0.010163 | -5.986 |
| w27 | 1 | -0.078961 | -2.086 |
| w28 | 9 | 0.027586 | -3.024 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 17 | 0.113481 | 38.972 |
| w25 | 56 | -0.035214 | -7.638 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.103733 | -1.02 |
| w28 | 17 | 0.098847 | -8.257 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 18 | -0.066701 | -8.428 |
| w2 | 15 | -0.039156 | -0.849 |
| w3 | 8 | 0.090539 | 7.17 |
| w4 | 49 | 0.009425 | 19.262 |
| w5 | 59 | -0.032707 | 95.115 |
| w6 | 62 | 0.114848 | 92.852 |
| w7 | 17 | -0.140067 | -20.625 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 41 | -0.052259 | -14.061 |
| w12 | 11 | 0.063125 | -6.774 |
| w13 | 0 | None | 0.0 |
| w14 | 12 | -0.180492 | 2.594 |
| w15 | 0 | None | 0.0 |
| w16 | 50 | -0.087882 | 5.118 |
| w17 | 8 | -0.109156 | -2.996 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 61 | -0.001711 | 23.776 |
| w26 | 33 | -0.075844 | -7.702 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.026446 | 0.783 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25450 coin-days, 3326 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 362 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 164 | 36.0 | 50.1 | 3315 | 0.116 % |
| choppy | 20.7 % | 217 | 21.0 | 24.3 | 11 | 1.979 % |
| falling | 47.0 % | 190 | 64.5 | 63.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 370 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.1 % | 197 | 53.0 | 59.5 | 0 | - |
| agitated | 35.1 % | 166 | 47.0 | 53.7 | 3301 | 0.123 % |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 25 | 0.058 % |

**Regime**: false changes 60 of 651 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.1 % | 91 | 16.0 | 28.4 | 0 | - |
| rising agitated | 16.5 % | 102 | 30.0 | 41.1 | 3290 | 0.117 % |
| choppy calm | 10.4 % | 123 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 6.2 % | 85 | 19.0 | 18.6 | 11 | 1.979 % |
| falling calm | 25.5 % | 151 | 29.0 | 43.0 | 0 | - |
| falling agitated | 12.4 % | 92 | 31.5 | 34.3 | 0 | - |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 25 | 0.058 % |
