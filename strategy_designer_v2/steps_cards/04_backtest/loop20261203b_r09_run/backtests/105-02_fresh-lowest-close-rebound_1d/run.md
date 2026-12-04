# Backtest of 105-02_fresh-lowest-close-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r09_run/plans/105-02_fresh-lowest-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO as BTCUSD, TRXUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, ATOMUSD, LTCUSD, DOTUSD, BCHUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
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
| w7 | 6 | 0.112018 | 12.617 |
| w8 | 2 | 0.122302 | 0.663 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | -0.012214 | 7.252 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.098706 | 5.354 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.133206 | 15.197 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 11 | 0.036652 | -6.498 |
| w21 | 1 | 0.109198 | 11.001 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.028311 | 5.938 |
| w28 | 2 | 0.136934 | 5.796 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 19 | 0.150068 | 17.438 |
| w32 | 5 | 0.0138 | -2.584 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.047337 | 4.347 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.06669 | 13.879 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 13 | 0.121577 | 9.172 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | 0.002977 | -4.164 |
| w26 | 4 | 0.048079 | 4.407 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | 0.093881 | 18.207 |
| w32 | 14 | -0.033668 | 1.247 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.096998 | 23.406 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.016326 | -4.339 |
| w29 | 2 | 0.039379 | 1.347 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.031274 | -2.034 |
| w32 | 2 | 0.010713 | 1.415 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | -0.014345 | -17.914 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | 0.117264 | 0.436 |
| w29 | 1 | -0.099738 | -1.522 |
| w30 | 6 | 0.205223 | 44.67 |
| w31 | 9 | -0.176324 | -27.723 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.170338 | 19.688 |
| w27 | 4 | -0.038999 | 7.431 |
| w28 | 9 | 0.126907 | 6.326 |
| w29 | 2 | -0.145351 | -4.258 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.043295 | -8.863 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.028362 | -11.582 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.088366 | 2.507 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.052242 | -20.766 |
| w27 | 0 | None | 0.0 |
| w28 | 14 | 0.066255 | -0.645 |
| w29 | 9 | 0.012851 | 1.774 |
| w30 | 5 | -0.005022 | -11.953 |
| w31 | 2 | 0.218518 | 5.397 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | 0.024956 | 7.842 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | 0.049326 | 3.507 |
| w14 | 13 | 0.02405 | 8.433 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 16 | 0.10273 | 19.934 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 13 | 0.003465 | -8.08 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.017142 | -4.336 |
| w24 | 6 | -0.007819 | 1.366 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.043187 | -1.484 |
| w27 | 12 | -0.037 | -0.572 |
| w28 | 8 | -0.009159 | -5.028 |
| w29 | 2 | 0.006065 | 0.973 |
| w30 | 7 | 0.022825 | -1.967 |
| w31 | 2 | 0.058495 | 0.542 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.091368 | -12.295 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.096758 | -0.888 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | -0.005752 | -18.11 |
| w31 | 12 | 0.025693 | -5.106 |
| w32 | 1 | 0.141622 | 3.703 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 10 | 0.060934 | 9.156 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.062018 | 15.965 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 20 | 0.100058 | -5.365 |
| w21 | 14 | 0.05713 | 2.034 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.001072 | -0.176 |
| w27 | 7 | 0.007308 | 6.05 |
| w28 | 5 | 0.101304 | 9.935 |
| w29 | 2 | 0.047367 | 1.288 |
| w30 | 0 | None | 0.0 |
| w31 | 14 | 0.045445 | 0.248 |
| w32 | 13 | 0.161746 | 33.487 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.0729 | -11.804 |
| w22 | 5 | 0.161633 | 9.182 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.049127 | -16.169 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.08126 | 2.75 |
| w29 | 7 | -0.076737 | -5.446 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22644 coin-days, 2393 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 42 of 322 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.3 % | 146 | 39.0 | 53.2 | 0 | - |
| choppy | 22.6 % | 197 | 23.0 | 25.9 | 3 | 1.276 % |
| falling | 43.1 % | 165 | 60.0 | 59.2 | 2390 | 0.070 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 319 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 168 | 67.0 | 63.6 | 0 | - |
| agitated | 35.0 % | 151 | 41.0 | 52.5 | 2373 | 0.073 % |
| unknown | 17.8 % | 186 | 19.0 | 21.7 | 20 | -0.188 % |

**Regime**: false changes 53 of 585 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 84 | 20.0 | 29.5 | 0 | - |
| rising agitated | 17.5 % | 93 | 27.0 | 42.7 | 0 | - |
| choppy calm | 11.6 % | 120 | 19.0 | 22.0 | 0 | - |
| choppy agitated | 6.7 % | 79 | 19.0 | 19.3 | 3 | 1.276 % |
| falling calm | 24.6 % | 129 | 31.0 | 43.2 | 0 | - |
| falling agitated | 10.7 % | 80 | 30.5 | 30.2 | 2370 | 0.072 % |
| unknown | 17.8 % | 186 | 19.0 | 21.7 | 20 | -0.188 % |
