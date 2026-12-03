# Backtest of 064-01.g2.c2.b1_volume-growth-fades-more-coins_1d

- Plan: `../../../../03_test_plan/night20261203_r01_run/plans/064-01.g2.c2.b1_volume-growth-fades-more-coins_1d.md`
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
| w15 | 1 | 0.150615 | 29.45 |
| w16 | 17 | -0.020129 | 26.531 |
| w17 | 9 | -0.115527 | -2.702 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.058396 | -0.009 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.089648 | 16.869 |
| w26 | 1 | 0.05474 | -0.009 |
| w27 | 7 | 0.06658 | -2.091 |
| w28 | 18 | -0.069478 | -4.302 |
| w29 | 5 | 0.085121 | 3.685 |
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
| w14 | 10 | -0.035078 | 4.073 |
| w15 | 19 | 0.014871 | -2.736 |
| w16 | 25 | -0.096579 | -2.631 |
| w17 | 17 | 0.029251 | 3.318 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 35 | 0.139113 | 52.986 |
| w26 | 11 | 0.117856 | 30.968 |
| w27 | 1 | -0.043462 | -0.083 |
| w28 | 7 | 0.014458 | -4.73 |
| w29 | 11 | 0.070697 | -25.789 |
| w30 | 2 | 0.142787 | 5.256 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.101637 | -16.007 |
| w14 | 7 | -0.053245 | 1.288 |
| w15 | 3 | -0.102183 | -3.568 |
| w16 | 30 | 0.105705 | -18.343 |
| w17 | 5 | 0.133925 | 14.876 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.221991 | 14.24 |
| w26 | 6 | -0.118918 | -20.388 |
| w27 | 11 | 0.08219 | 36.885 |
| w28 | 7 | -0.107902 | -13.696 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | -0.050435 | -26.672 |
| w31 | 7 | -0.130623 | -19.462 |
| w32 | 5 | -0.059231 | -15.135 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.039132 | 9.388 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.003577 | -1.7 |
| w28 | 7 | -0.189826 | -9.161 |
| w29 | 6 | 0.000282 | -5.613 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 3 | 0.018357 | 3.467 |
| w25 | 33 | -0.050446 | -1.625 |
| w26 | 7 | 0.082996 | -3.607 |
| w27 | 0 | -0.04549 | 0.0 |
| w28 | 5 | -0.011804 | -7.422 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.154303 | 4.079 |
| w22 | 5 | -0.052961 | 2.98 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.090212 | -5.737 |
| w26 | 12 | -0.050432 | -13.891 |
| w27 | 7 | -0.036538 | -2.605 |
| w28 | 8 | 0.054757 | -0.39 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | 0.018354 | 3.717 |
| w23 | 4 | 0.024267 | 15.585 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.250627 | -4.143 |
| w26 | 5 | -0.126375 | -9.193 |
| w27 | 16 | -0.036844 | -54.117 |
| w28 | 19 | -0.11211 | -6.384 |
| w29 | 10 | -0.00082 | -3.935 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | -0.006576 | -1.846 |
| w15 | 20 | 0.104984 | 10.424 |
| w16 | 24 | 0.044745 | 1.746 |
| w17 | 5 | 0.039668 | 20.101 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | -0.016399 | 3.492 |
| w27 | 6 | 0.00175 | -3.642 |
| w28 | 16 | 0.005384 | -2.426 |
| w29 | 16 | 0.031084 | -1.117 |
| w30 | 15 | -0.00507 | -4.006 |
| w31 | 11 | 0.332963 | 67.58 |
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
| w32 | 2 | -0.095417 | -4.494 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 7 | 0.075206 | 3.109 |
| w4 | 31 | -0.009261 | -13.753 |
| w5 | 37 | -0.01965 | -24.435 |
| w6 | 30 | -0.24593 | -39.154 |
| w7 | 8 | 0.120497 | -8.947 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 13 | -0.010782 | -10.845 |
| w12 | 6 | -0.081141 | -9.312 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.076789 | -1.426 |
| w15 | 0 | None | 0.0 |
| w16 | 28 | -0.028089 | -11.958 |
| w17 | 2 | 0.251146 | -4.709 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 40 | 0.076953 | -20.293 |
| w26 | 19 | -0.005433 | -6.568 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.009218 | 2.953 |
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
| w25 | 29 | 0.051453 | 12.94 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.083957 | 9.84 |
| w28 | 10 | -0.019775 | 0.884 |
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
| w25 | 26 | 0.075615 | 28.207 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.171846 | 16.825 |
| w28 | 9 | -0.049265 | 6.724 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23377 coin-days, 4440 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 59 of 366 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 171 | 35.0 | 48.4 | 3944 | -0.012 % |
| choppy | 23.8 % | 224 | 21.0 | 24.8 | 496 | 0.043 % |
| falling | 40.8 % | 163 | 57.0 | 58.5 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 334 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 174 | 64.5 | 63.2 | 0 | - |
| agitated | 34.9 % | 151 | 45.0 | 54.0 | 4139 | -0.005 % |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 301 | -0.013 % |

**Regime**: false changes 68 of 628 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 99 | 22.0 | 31.7 | 0 | - |
| rising agitated | 16.2 % | 99 | 27.0 | 38.3 | 3686 | -0.012 % |
| choppy calm | 11.0 % | 122 | 19.0 | 21.0 | 0 | - |
| choppy agitated | 8.3 % | 97 | 19.0 | 20.0 | 453 | 0.051 % |
| falling calm | 22.7 % | 122 | 31.5 | 43.4 | 0 | - |
| falling agitated | 10.4 % | 80 | 27.0 | 30.3 | 0 | - |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 301 | -0.013 % |
