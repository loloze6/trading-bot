# Backtest of 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d

- Plan: `../../../../03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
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
| w10 | 8 | 0.048753 | 7.419 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | 0.076178 | 0.311 |
| w13 | 15 | -0.020837 | -9.999 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | 0.05711 | 9.103 |
| w19 | 7 | -0.048368 | -5.198 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.035213 | 9.526 |
| w23 | 5 | -0.1144 | -6.81 |
| w24 | 12 | 0.108908 | 25.926 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | -0.138758 | -18.132 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.247591 | 5.005 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 13 | -0.046925 | 11.943 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.088891 | 14.914 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.15116 | 7.268 |
| w31 | 22 | -0.068737 | -1.697 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | 0.126864 | -4.796 |
| w16 | 5 | -0.008159 | 8.935 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | 0.028692 | 3.372 |
| w19 | 37 | 0.011451 | -12.639 |
| w20 | 5 | 0.020244 | -7.937 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 26 | 0.250344 | 14.069 |
| w25 | 5 | 0.026607 | 0.509 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 29 | 0.063221 | 8.117 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 19 | 0.101409 | -9.122 |
| w24 | 17 | 0.193846 | 32.125 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.03507 | 13.264 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.038432 | 2.77 |
| w30 | 8 | -0.119394 | -3.983 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.089987 | 52.161 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 10 | 0.056867 | 12.629 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.089422 | 14.075 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.081778 | -6.278 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.620212 | 41.84 |
| w22 | 21 | 0.039122 | 5.487 |
| w23 | 11 | -0.179466 | -22.316 |
| w24 | 15 | 0.027396 | -1.433 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.02908 | 12.457 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.020817 | -1.563 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.042615 | -2.436 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.115432 | 9.515 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.041585 | 0.609 |
| w30 | 8 | 0.013075 | -3.285 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | 0.096419 | 2.859 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.011891 | 0.0 |
| w4 | 5 | -0.127814 | -8.089 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.090769 | 2.823 |
| w8 | 11 | -0.05263 | -12.528 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.045465 | -5.378 |
| w14 | 9 | 0.131662 | 17.986 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | -0.007253 | 15.742 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.095736 | -15.017 |
| w22 | 12 | 0.180081 | 27.111 |
| w23 | 14 | 0.123375 | 51.174 |
| w24 | 12 | -0.013276 | -6.604 |
| w25 | 25 | 0.045152 | -4.147 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.012284 | 18.934 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.19515 | 27.34 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.042928 | -6.215 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.075375 | -4.999 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 32 | 0.086868 | 20.322 |
| w23 | 18 | -0.135848 | -28.604 |
| w24 | 7 | 0.003797 | 18.135 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.184519 | 10.135 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.101698 | 7.231 |
| w30 | 3 | -0.009899 | 4.458 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.187532 | 24.442 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.082303 | 16.769 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.020002 | -13.722 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 19 | -0.001325 | 15.25 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.117425 | -11.683 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.07193 | 14.513 |
| w30 | 8 | 0.022143 | 5.093 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 37 | 0.091185 | -3.56 |
| w20 | 0 | None | 0.0 |
| w21 | 23 | 0.068701 | -4.464 |
| w22 | 39 | 0.045737 | -7.582 |
| w23 | 9 | 0.028974 | 2.361 |
| w24 | 12 | -0.029835 | 8.458 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.024974 | 4.113 |
| w30 | 17 | 0.081304 | -1.803 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | -0.093612 | -7.167 |


## The regime (common/regime.md, A regime's measures)

21548 coin-days, 1255 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 48 of 320 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 142 | 36.0 | 49.1 | 11 | -0.328 % |
| choppy | 22.2 % | 194 | 22.0 | 24.7 | 1237 | 0.347 % |
| falling | 45.4 % | 161 | 61.0 | 60.8 | 7 | 0.539 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 315 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.0 % | 166 | 64.0 | 62.4 | 1249 | 0.339 % |
| agitated | 33.5 % | 137 | 40.0 | 52.6 | 0 | - |
| unknown | 18.5 % | 189 | 19.0 | 21.1 | 6 | 0.929 % |

**Regime**: false changes 63 of 572 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 77 | 22.0 | 30.5 | 11 | -0.328 % |
| rising agitated | 16.1 % | 88 | 26.5 | 39.3 | 0 | - |
| choppy calm | 10.8 % | 109 | 19.0 | 21.4 | 1231 | 0.344 % |
| choppy agitated | 7.2 % | 76 | 19.5 | 20.6 | 0 | - |
| falling calm | 26.3 % | 133 | 28.0 | 42.6 | 7 | 0.539 % |
| falling agitated | 10.2 % | 77 | 23.0 | 28.5 | 0 | - |
| unknown | 18.5 % | 189 | 19.0 | 21.1 | 6 | 0.929 % |
