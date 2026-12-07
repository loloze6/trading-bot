# Backtest of 107-03.e1.e1_smooth-rise-above-own-past_1d

- Plan: `../../../../03_test_plan/loop20261206_r02_run/plans/107-03.e1.e1_smooth-rise-above-own-past_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 12 | 0.031643 | 5.069 |
| w2 | 6 | 0.147985 | 40.227 |
| w3 | 21 | 0.060963 | 44.897 |
| w4 | 2 | -0.136168 | -9.363 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.03842 | -0.555 |
| w11 | 5 | 0.154674 | 21.768 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.082305 | -4.844 |
| w14 | 4 | 0.090372 | 21.232 |
| w15 | 4 | -0.020366 | 61.106 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.179844 | -10.145 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.176821 | 7.364 |
| w23 | 4 | 0.02341 | -1.494 |
| w24 | 5 | 0.010176 | 11.559 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.105784 | 0.338 |
| w28 | 2 | 0.009898 | -0.817 |
| w29 | 5 | -0.006253 | 3.964 |
| w30 | 8 | 0.005226 | -4.343 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.073965 | -1.516 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.149237 | 9.63 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.093741 | -2.439 |
| w30 | 1 | 0.033975 | -1.11 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | -0.091741 | -4.081 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 9 | 0.069897 | 19.987 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.382636 | 15.096 |
| w19 | 1 | -0.108587 | -3.044 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.159341 | -3.857 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.086667 | 34.958 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.084582 | 22.341 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.150723 | -5.027 |
| w23 | 1 | -0.011115 | -1.274 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.059738 | -2.521 |
| w30 | 1 | 0.005527 | -1.749 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.091445 | 3.075 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.00589 | 3.592 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.053076 | -2.631 |
| w18 | 1 | -0.093931 | -3.039 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.088914 | -2.706 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.025348 | 4.036 |
| w25 | 1 | -0.127703 | -2.402 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.027571 | -0.447 |
| w30 | 3 | -0.005872 | -3.305 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.009962 | 0.0 |
| w2 | 0 | 0.047668 | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 1 | 0.019632 | 1.247 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.133666 | -6.521 |
| w14 | 2 | 0.011826 | 0.985 |
| w15 | 1 | -0.316931 | -4.937 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.132483 | -7.269 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.04615 | 1.918 |
| w22 | 13 | -0.051087 | -3.008 |
| w23 | 3 | -0.150349 | -11.7 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.103044 | -4.574 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.088403 | -2.949 |
| w30 | 3 | -0.065255 | -8.243 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | -0.074419 | -0.36 |
| w25 | 3 | 0.193729 | 3.49 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.048923 | -0.786 |
| w30 | 1 | -0.011736 | -4.057 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.034565 | -2.703 |
| w24 | 2 | 0.060524 | -0.038 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.238309 | -7.402 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.069003 | -1.226 |
| w11 | 7 | 0.059579 | 2.387 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.009697 | 2.04 |
| w14 | 1 | -0.09483 | -3.242 |
| w15 | 1 | -0.376231 | -5.82 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.173121 | -9.646 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.011532 | 2.836 |
| w25 | 1 | -0.116994 | -4.518 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.029135 | 3.035 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.101944 | 1.288 |
| w30 | 8 | -0.122007 | -7.062 |
| w31 | 1 | -0.139309 | -2.532 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.039456 | -1.656 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.047704 | -1.589 |
| w15 | 5 | 0.150404 | 51.617 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.024882 | 0.618 |
| w18 | 4 | -0.187968 | -10.519 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.072999 | 0.0 |
| w22 | 0 | -0.060336 | 0.0 |
| w23 | 0 | 0.106277 | 0.0 |
| w24 | 2 | -0.134379 | -5.022 |
| w25 | 1 | -0.102532 | -3.033 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.089056 | -4.354 |
| w30 | 5 | -0.032653 | -6.121 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 6 | 0.154365 | 47.425 |
| w5 | 0 | None | 0.0 |
| w6 | 11 | 0.12832 | 32.18 |
| w7 | 5 | -0.042133 | 4.363 |
| w8 | 1 | -0.057945 | -0.322 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.048928 | -1.631 |
| w11 | 11 | 0.050993 | 10.225 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.098197 | -5.507 |
| w14 | 4 | 0.168968 | 44.533 |
| w15 | 3 | -0.098485 | -2.952 |
| w16 | 2 | 0.337375 | 14.136 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | 0.116232 | 6.583 |
| w19 | 1 | -0.095085 | -2.535 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.075625 | 7.463 |
| w23 | 6 | -0.027745 | -6.012 |
| w24 | 3 | 0.015923 | 4.123 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.001125 | -1.276 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

29463 coin-days, 2956 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 433 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 200 | 35.0 | 47.5 | 2948 | 0.104 % |
| choppy | 22.0 % | 258 | 21.0 | 25.1 | 8 | 0.527 % |
| falling | 45.8 % | 217 | 60.0 | 62.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 33 of 432 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.3 % | 231 | 59.0 | 60.3 | 2941 | 0.106 % |
| agitated | 34.4 % | 191 | 45.0 | 53.0 | 0 | - |
| unknown | 18.4 % | 252 | 19.0 | 21.5 | 15 | 0.002 % |

**Regime**: false changes 71 of 766 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 115 | 18.0 | 27.6 | 2936 | 0.105 % |
| rising agitated | 15.7 % | 120 | 28.0 | 38.6 | 0 | - |
| choppy calm | 10.7 % | 150 | 19.0 | 21.0 | 5 | 0.560 % |
| choppy agitated | 6.9 % | 98 | 19.0 | 20.7 | 0 | - |
| falling calm | 25.8 % | 171 | 29.0 | 44.5 | 0 | - |
| falling agitated | 11.8 % | 102 | 32.0 | 34.0 | 0 | - |
| unknown | 18.4 % | 252 | 19.0 | 21.5 | 15 | 0.002 % |
