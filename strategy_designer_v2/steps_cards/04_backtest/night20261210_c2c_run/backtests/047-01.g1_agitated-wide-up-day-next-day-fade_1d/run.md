# Backtest of 047-01.g1_agitated-wide-up-day-next-day-fade_1d

- Plan: `../../../../03_test_plan/night20261210_c2c_run/plans/047-01.g1_agitated-wide-up-day-next-day-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA as BTCUSD, NEARUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, AAVEUSD, AVAXUSD, ZECUSD, ATOMUSD, INJUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 16 | 0.066415 | 7.171 |
| w8 | 3 | 0.00495 | 0.292 |
| w9 | 0 | None | 0.0 |
| w10 | 13 | 0.007071 | -6.467 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 15 | 0.008428 | -0.83 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 28 | -0.111642 | -17.745 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 22 | -0.098326 | -5.657 |
| w21 | 6 | -0.088906 | -4.468 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.073001 | -5.308 |
| w28 | 2 | -0.226773 | -3.281 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 29 | 0.024461 | 2.993 |
| w32 | 7 | -0.022341 | -2.09 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 27 | 0.072044 | 12.114 |
| w29 | 12 | -0.047528 | -8.733 |
| w30 | 10 | 0.002147 | 0.19 |
| w31 | 6 | -0.006546 | 0.764 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 19 | 0.096236 | 3.364 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.066984 | -2.003 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.076653 | -12.439 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 24 | -0.042019 | -7.55 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 29 | -0.021089 | -3.701 |
| w26 | 16 | 0.071645 | 0.554 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 16 | -0.013634 | -1.872 |
| w32 | 18 | 0.039045 | -1.078 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 22 | -0.049352 | -7.173 |
| w21 | 5 | 0.056934 | 2.734 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.048256 | 3.407 |
| w26 | 48 | 0.139952 | 24.285 |
| w27 | 16 | 0.131778 | 6.268 |
| w28 | 7 | -0.009672 | -0.876 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 30 | 0.017007 | 0.263 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.039352 | 1.878 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | 0.193778 | 15.9 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 25 | -0.012619 | 2.552 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.107837 | -9.725 |
| w27 | 11 | 0.077456 | 0.862 |
| w28 | 16 | 0.006905 | 2.639 |
| w29 | 3 | 0.017964 | 0.33 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 38 | 0.036582 | 6.57 |
| w21 | 9 | 0.010486 | 0.693 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | -0.051092 | -13.02 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | 0.121856 | 12.571 |
| w29 | 6 | -0.020182 | -4.943 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.016405 | -0.632 |
| w32 | 0 | -0.010713 | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.10439 | 0.617 |
| w27 | 0 | None | 0.0 |
| w28 | 29 | 0.115613 | 19.618 |
| w29 | 14 | -0.029665 | -5.966 |
| w30 | 19 | -0.003948 | 1.567 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.039107 | 0.566 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.020213 | -0.034 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 27 | -0.004111 | -3.895 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 16 | -0.062434 | -5.408 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.139272 | -14.284 |
| w26 | 9 | -0.112816 | -14.934 |
| w27 | 0 | None | 0.0 |
| w28 | 29 | 0.00433 | 0.868 |
| w29 | 4 | -0.110786 | -8.931 |
| w30 | 0 | None | 0.0 |
| w31 | 14 | -0.271592 | -26.229 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 24 | -0.074827 | -15.736 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.027368 | -0.675 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.053334 | 7.553 |
| w27 | 0 | None | 0.0 |
| w28 | 28 | 0.063423 | 6.3 |
| w29 | 9 | -0.107163 | -10.753 |
| w30 | 14 | -0.022582 | -0.279 |
| w31 | 4 | -0.188087 | -13.156 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.023249 | 0.889 |
| w27 | 5 | -0.027329 | -2.84 |
| w28 | 37 | 0.10459 | 15.064 |
| w29 | 19 | -0.085679 | -17.828 |
| w30 | 16 | 0.046299 | 6.257 |
| w31 | 4 | -0.118546 | -7.964 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 32 | -0.018703 | 0.485 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.028841 | 3.201 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.031204 | -1.953 |
| w29 | 4 | -0.060428 | -5.904 |
| w30 | 1 | -0.006268 | 0.096 |
| w31 | 4 | -0.153079 | -10.444 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

24723 coin-days, 1235 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 372 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.4 % | 162 | 36.5 | 49.4 | 0 | - |
| choppy | 23.0 % | 231 | 22.0 | 24.6 | 0 | - |
| falling | 44.6 % | 182 | 61.0 | 60.6 | 1235 | -0.064 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 371 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 193 | 61.0 | 60.3 | 0 | - |
| agitated | 33.8 % | 158 | 45.0 | 52.9 | 1235 | -0.064 % |
| unknown | 19.1 % | 223 | 19.0 | 21.2 | 0 | - |

**Regime**: false changes 76 of 667 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 89 | 18.0 | 27.7 | 0 | - |
| rising agitated | 16.6 % | 99 | 30.0 | 41.5 | 0 | - |
| choppy calm | 11.7 % | 132 | 19.0 | 21.8 | 0 | - |
| choppy agitated | 6.8 % | 92 | 19.0 | 18.2 | 0 | - |
| falling calm | 25.5 % | 150 | 28.0 | 42.0 | 0 | - |
| falling agitated | 10.4 % | 85 | 23.0 | 30.3 | 1235 | -0.064 % |
| unknown | 19.1 % | 223 | 19.0 | 21.2 | 0 | - |
