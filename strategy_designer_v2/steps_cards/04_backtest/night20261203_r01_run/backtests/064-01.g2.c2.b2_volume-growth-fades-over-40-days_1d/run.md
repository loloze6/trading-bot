# Backtest of 064-01.g2.c2.b2_volume-growth-fades-over-40-days_1d

- Plan: `../../../../03_test_plan/night20261203_r01_run/plans/064-01.g2.c2.b2_volume-growth-fades-over-40-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.150615 | 28.786 |
| w16 | 11 | -0.020129 | 67.069 |
| w17 | 7 | -0.115527 | 3.087 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.058396 | -0.009 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.089648 | 17.314 |
| w26 | 1 | 0.05474 | -0.009 |
| w27 | 5 | 0.06658 | 5.647 |
| w28 | 10 | -0.069478 | 3.797 |
| w29 | 4 | 0.085121 | 2.274 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | -0.035078 | 5.859 |
| w15 | 12 | 0.014871 | -1.163 |
| w16 | 24 | -0.096579 | 17.889 |
| w17 | 15 | 0.029251 | 21.859 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 16 | 0.139113 | 96.162 |
| w26 | 13 | 0.117856 | 0.194 |
| w27 | 1 | -0.043462 | -0.083 |
| w28 | 6 | 0.014458 | -14.382 |
| w29 | 9 | 0.070697 | -22.155 |
| w30 | 2 | 0.142787 | 5.24 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.101637 | 31.099 |
| w14 | 5 | -0.053245 | 12.603 |
| w15 | 4 | -0.102183 | 9.209 |
| w16 | 25 | 0.105705 | -41.585 |
| w17 | 5 | 0.133925 | 20.148 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.221991 | 31.893 |
| w26 | 4 | -0.118918 | -9.703 |
| w27 | 8 | 0.08219 | 70.263 |
| w28 | 8 | -0.107902 | -12.148 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | -0.050435 | -22.117 |
| w31 | 3 | -0.130623 | -27.702 |
| w32 | 3 | -0.059231 | -10.608 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.039132 | 44.739 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.003577 | -1.7 |
| w28 | 6 | -0.189826 | -12.033 |
| w29 | 5 | 0.000282 | -2.209 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 3 | 0.018357 | 3.467 |
| w25 | 15 | -0.050446 | 94.3 |
| w26 | 4 | 0.082996 | -4.538 |
| w27 | 0 | -0.04549 | 0.0 |
| w28 | 5 | -0.011804 | -12.37 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.154303 | 4.223 |
| w22 | 4 | -0.052961 | 11.14 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.090212 | 29.384 |
| w26 | 13 | -0.050432 | -18.123 |
| w27 | 4 | -0.036538 | 10.568 |
| w28 | 5 | 0.054757 | -3.559 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | 0.018354 | 3.717 |
| w23 | 4 | 0.024267 | 3.936 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.250627 | -6.144 |
| w26 | 5 | -0.126375 | -5.24 |
| w27 | 16 | -0.036844 | -56.978 |
| w28 | 17 | -0.11211 | -1.568 |
| w29 | 10 | -0.00082 | -6.24 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | -0.006576 | 0.095 |
| w15 | 16 | 0.104984 | -10.12 |
| w16 | 21 | 0.044745 | 0.283 |
| w17 | 6 | 0.039668 | 23.311 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.016399 | -3.358 |
| w27 | 6 | 0.00175 | 5.681 |
| w28 | 12 | 0.005384 | -5.72 |
| w29 | 12 | 0.031084 | -12.892 |
| w30 | 8 | -0.00507 | 4.289 |
| w31 | 8 | 0.332963 | -14.529 |
| w32 | 0 | -0.016357 | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.095417 | 2.362 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 7 | 0.075206 | 10.258 |
| w4 | 16 | -0.009261 | -35.822 |
| w5 | 23 | -0.01965 | 113.522 |
| w6 | 12 | -0.24593 | 51.812 |
| w7 | 5 | 0.120497 | -3.06 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | -0.010782 | -4.67 |
| w12 | 6 | -0.081141 | -10.219 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.076789 | -0.523 |
| w15 | 0 | None | 0.0 |
| w16 | 19 | -0.028089 | -35.596 |
| w17 | 2 | 0.251146 | -4.859 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | 0.076953 | 79.879 |
| w26 | 10 | -0.005433 | -4.591 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.009218 | 0.56 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | 0.051453 | 51.54 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.083957 | 12.731 |
| w28 | 6 | -0.019775 | -3.474 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.069587 | 0.979 |
| w25 | 18 | 0.075615 | 85.745 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.171846 | 16.676 |
| w28 | 11 | -0.049265 | -22.721 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23377 coin-days, 5319 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 59 of 366 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 171 | 35.0 | 48.4 | 4211 | 0.091 % |
| choppy | 23.8 % | 224 | 21.0 | 24.8 | 965 | 0.108 % |
| falling | 40.8 % | 163 | 57.0 | 58.5 | 143 | -0.001 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 334 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 174 | 64.5 | 63.2 | 164 | 0.213 % |
| agitated | 34.9 % | 151 | 45.0 | 54.0 | 4579 | 0.085 % |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 576 | 0.107 % |

**Regime**: false changes 68 of 628 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 99 | 22.0 | 31.7 | 109 | 0.231 % |
| rising agitated | 16.2 % | 99 | 27.0 | 38.3 | 3696 | 0.084 % |
| choppy calm | 11.0 % | 122 | 19.0 | 21.0 | 39 | 0.126 % |
| choppy agitated | 8.3 % | 97 | 19.0 | 20.0 | 790 | 0.104 % |
| falling calm | 22.7 % | 122 | 31.5 | 43.4 | 16 | 0.300 % |
| falling agitated | 10.4 % | 80 | 27.0 | 30.3 | 93 | -0.022 % |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 576 | 0.107 % |
