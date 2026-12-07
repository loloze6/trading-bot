# Backtest of 064-01.b1_volume-shrink-rises-more-coins_1d

- Plan: `../../../../03_test_plan/loop20261206_r03_run/plans/064-01.b1_volume-shrink-rises-more-coins_1d.md`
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
| w16 | 37 | 0.119391 | 51.518 |
| w17 | 6 | -0.058915 | -14.919 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 13 | 0.014888 | 4.549 |
| w24 | 4 | -0.105971 | -0.452 |
| w25 | 19 | -0.053307 | -15.12 |
| w26 | 9 | 0.08236 | 4.513 |
| w27 | 1 | -0.065848 | -0.481 |
| w28 | 5 | -0.075637 | -13.664 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.032617 | 0.385 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 22 | 0.106171 | 14.112 |
| w16 | 20 | -0.026302 | 11.659 |
| w17 | 3 | -0.049078 | -2.966 |
| w18 | 16 | -0.030262 | -2.231 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | 0.050522 | 0.0 |
| w25 | 31 | 0.032309 | 0.775 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.166987 | 17.2 |
| w28 | 3 | -0.017968 | -2.911 |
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

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 18 | 0.124452 | 15.771 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.058655 | -0.493 |
| w28 | 14 | 0.036355 | 10.276 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.060472 | -4.722 |
| w23 | 1 | -0.031348 | -3.648 |
| w24 | 0 | None | 0.0 |
| w25 | 35 | 0.056626 | 21.736 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.077608 | 0.796 |
| w28 | 4 | -0.06407 | -6.36 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 14 | -0.130236 | -12.894 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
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

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 36 | 0.028685 | 14.366 |
| w26 | 12 | -0.134974 | -22.552 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.102764 | -6.912 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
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

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 8 | 0.098802 | 16.566 |
| w5 | 30 | -0.031629 | -22.862 |
| w6 | 12 | -0.187509 | -16.573 |
| w7 | 11 | -0.03503 | -4.596 |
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

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.004717 | 2.413 |
| w23 | 1 | -0.086434 | -4.026 |
| w24 | 3 | 0.018357 | 3.467 |
| w25 | 37 | -0.050446 | -18.138 |
| w26 | 12 | 0.082996 | -0.159 |
| w27 | 0 | -0.04549 | 0.0 |
| w28 | 4 | -0.011804 | -5.39 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.234625 | -24.36 |
| w25 | 34 | 0.090075 | 26.209 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | 0.089823 | 0.0 |
| w28 | 7 | -0.042247 | -7.535 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | -0.103965 | -7.552 |
| w2 | 13 | -0.150005 | -10.986 |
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


## The regime (common/regime.md, A regime's measures)

25450 coin-days, 4164 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 362 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 164 | 36.0 | 50.1 | 4121 | -0.001 % |
| choppy | 20.7 % | 217 | 21.0 | 24.3 | 43 | -0.483 % |
| falling | 47.0 % | 190 | 64.5 | 63.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 370 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.1 % | 197 | 53.0 | 59.5 | 0 | - |
| agitated | 35.1 % | 166 | 47.0 | 53.7 | 4143 | -0.005 % |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 21 | -0.257 % |

**Regime**: false changes 60 of 651 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.1 % | 91 | 16.0 | 28.4 | 0 | - |
| rising agitated | 16.5 % | 102 | 30.0 | 41.1 | 4100 | 0.000 % |
| choppy calm | 10.4 % | 123 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 6.2 % | 85 | 19.0 | 18.6 | 43 | -0.483 % |
| falling calm | 25.5 % | 151 | 29.0 | 43.0 | 0 | - |
| falling agitated | 12.4 % | 92 | 31.5 | 34.3 | 0 | - |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 21 | -0.257 % |
