# Backtest of 064-01.g2.c1.c2_volume-surge-fades-rising-market_1d

- Plan: `../../../../03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c2_volume-surge-fades-rising-market_1d.md`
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
| w15 | 3 | 0.150615 | 22.094 |
| w16 | 21 | -0.020129 | 24.814 |
| w17 | 12 | -0.115527 | -7.912 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.058396 | -0.009 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.089648 | 3.926 |
| w26 | 1 | 0.05474 | -0.009 |
| w27 | 9 | 0.06658 | -3.549 |
| w28 | 21 | -0.069478 | -9.317 |
| w29 | 8 | 0.085121 | 7.239 |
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
| w14 | 8 | -0.035078 | 5.15 |
| w15 | 19 | 0.014871 | 4.805 |
| w16 | 25 | -0.096579 | 1.316 |
| w17 | 16 | 0.029251 | 1.611 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 40 | 0.139113 | 59.724 |
| w26 | 22 | 0.117856 | 16.05 |
| w27 | 1 | -0.043462 | -0.083 |
| w28 | 7 | 0.014458 | -3.472 |
| w29 | 6 | 0.070697 | -0.563 |
| w30 | 2 | 0.142787 | 4.129 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.101637 | -18.621 |
| w14 | 8 | -0.053245 | -0.719 |
| w15 | 4 | -0.102183 | -5.915 |
| w16 | 35 | 0.105705 | 25.253 |
| w17 | 8 | 0.133925 | 7.429 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.221991 | 25.496 |
| w26 | 9 | -0.118918 | -19.053 |
| w27 | 11 | 0.08219 | -2.526 |
| w28 | 7 | -0.107902 | -6.74 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | -0.050435 | -19.053 |
| w31 | 8 | -0.130623 | -19.57 |
| w32 | 3 | -0.059231 | -7.909 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | 0.039132 | 7.149 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.003577 | -1.591 |
| w28 | 6 | -0.189826 | -10.039 |
| w29 | 8 | 0.000282 | 0.378 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 3 | 0.018357 | 3.467 |
| w25 | 37 | -0.050446 | -18.138 |
| w26 | 12 | 0.082996 | -0.159 |
| w27 | 0 | -0.04549 | 0.0 |
| w28 | 4 | -0.011804 | -5.39 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | -0.154303 | -6.658 |
| w22 | 4 | -0.052961 | 0.529 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 16 | -0.090212 | -16.084 |
| w26 | 10 | -0.050432 | -13.567 |
| w27 | 12 | -0.036538 | -6.06 |
| w28 | 7 | 0.054757 | -1.75 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | 0.018354 | 5.446 |
| w23 | 7 | 0.024267 | 4.056 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.250627 | -18.769 |
| w26 | 6 | -0.126375 | -5.406 |
| w27 | 23 | -0.036844 | -60.676 |
| w28 | 25 | -0.11211 | -7.5 |
| w29 | 6 | -0.00082 | -7.228 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.006576 | 1.341 |
| w15 | 25 | 0.104984 | 6.593 |
| w16 | 31 | 0.044745 | 12.017 |
| w17 | 8 | 0.039668 | 12.122 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | -0.016399 | -4.271 |
| w27 | 6 | 0.00175 | -0.538 |
| w28 | 19 | 0.005384 | 1.849 |
| w29 | 16 | 0.031084 | 3.696 |
| w30 | 20 | -0.00507 | -4.986 |
| w31 | 13 | 0.332963 | 92.563 |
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
| w32 | 1 | -0.095417 | -5.015 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 4 | 0.075206 | 7.673 |
| w4 | 33 | -0.009261 | -8.774 |
| w5 | 45 | -0.01965 | -34.916 |
| w6 | 41 | -0.24593 | -30.111 |
| w7 | 18 | 0.120497 | 13.215 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 22 | -0.010782 | 11.212 |
| w12 | 6 | -0.081141 | -11.466 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | -0.076789 | -4.254 |
| w15 | 0 | None | 0.0 |
| w16 | 31 | -0.028089 | 2.304 |
| w17 | 9 | 0.251146 | 18.388 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 52 | 0.076953 | 20.235 |
| w26 | 24 | -0.005433 | -6.331 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.009218 | 2.036 |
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
| w25 | 29 | 0.051453 | 12.62 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.083957 | 2.715 |
| w28 | 11 | -0.019775 | -4.858 |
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
| w25 | 30 | 0.075615 | 23.16 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.171846 | 11.97 |
| w28 | 14 | -0.049265 | -9.113 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23377 coin-days, 3766 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 59 of 366 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 171 | 35.0 | 48.4 | 3710 | 0.006 % |
| choppy | 23.8 % | 224 | 21.0 | 24.8 | 56 | -0.299 % |
| falling | 40.8 % | 163 | 57.0 | 58.5 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 334 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 174 | 64.5 | 63.2 | 0 | - |
| agitated | 34.9 % | 151 | 45.0 | 54.0 | 3742 | 0.003 % |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 24 | -0.176 % |

**Regime**: false changes 68 of 628 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 99 | 22.0 | 31.7 | 0 | - |
| rising agitated | 16.2 % | 99 | 27.0 | 38.3 | 3686 | 0.008 % |
| choppy calm | 11.0 % | 122 | 19.0 | 21.0 | 0 | - |
| choppy agitated | 8.3 % | 97 | 19.0 | 20.0 | 56 | -0.299 % |
| falling calm | 22.7 % | 122 | 31.5 | 43.4 | 0 | - |
| falling agitated | 10.4 % | 80 | 27.0 | 30.3 | 0 | - |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 24 | -0.176 % |
