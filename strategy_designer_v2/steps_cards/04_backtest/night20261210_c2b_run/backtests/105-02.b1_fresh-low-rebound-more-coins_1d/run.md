# Backtest of 105-02.b1_fresh-low-rebound-more-coins_1d

- Plan: `../../../../03_test_plan/night20261210_c2b_run/plans/105-02.b1_fresh-low-rebound-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, LDOUSD, DOTUSD, ATOMUSD, TRXUSD, ETHUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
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

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | 0.151876 | 8.39 |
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

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | 0.029956 | 7.605 |
| w11 | 0 | None | 0.0 |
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

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.065072 | 9.006 |
| w21 | 3 | 0.05747 | 3.044 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.103464 | 11.72 |
| w26 | 27 | 0.142879 | -2.67 |
| w27 | 11 | -0.098772 | 2.229 |
| w28 | 3 | 0.108188 | 9.15 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 14 | 0.114759 | 6.364 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.043295 | -8.863 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.028362 | -11.582 |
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
| w20 | 15 | -0.004893 | -12.215 |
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

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 33 | 0.043384 | -13.857 |
| w27 | 5 | 0.009579 | 6.544 |
| w28 | 8 | 0.027351 | -5.694 |
| w29 | 2 | 0.006991 | -0.902 |
| w30 | 7 | 0.004957 | -4.196 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.121623 | 9.402 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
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

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.095116 | 15.47 |
| w18 | 0 | None | 0.0 |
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

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | 0.059818 | 2.284 |
| w21 | 0 | None | 0.0 |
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

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 3 | 0.03877 | -1.424 |
| w10 | 15 | 0.061779 | 10.66 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.092637 | 4.335 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | 0.01722 | -1.767 |
| w21 | 24 | 0.013263 | -5.67 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.009846 | 0.188 |
| w27 | 20 | 0.022007 | 14.914 |
| w28 | 7 | 0.080723 | -1.504 |
| w29 | 10 | 0.158955 | 10.776 |
| w30 | 0 | None | 0.0 |
| w31 | 22 | 0.150686 | 15.106 |
| w32 | 2 | 0.025636 | 0.379 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.10439 | -5.807 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.121464 | 0.243 |
| w29 | 9 | -0.036388 | -3.72 |
| w30 | 12 | -0.050833 | -18.968 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25447 coin-days, 2790 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 46 of 360 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 30.9 % | 158 | 36.5 | 49.7 | 0 | - |
| choppy | 22.4 % | 222 | 22.0 | 25.6 | 13 | 0.070 % |
| falling | 46.8 % | 189 | 64.0 | 63.0 | 2777 | 0.031 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 25 of 350 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 50.2 % | 199 | 67.0 | 64.2 | 0 | - |
| agitated | 32.3 % | 159 | 44.0 | 51.7 | 2758 | 0.033 % |
| unknown | 17.5 % | 201 | 19.0 | 22.1 | 32 | -0.097 % |

**Regime**: false changes 59 of 640 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.9 % | 94 | 17.0 | 26.8 | 0 | - |
| rising agitated | 15.3 % | 99 | 28.0 | 39.5 | 0 | - |
| choppy calm | 12.2 % | 143 | 19.0 | 21.6 | 0 | - |
| choppy agitated | 6.0 % | 76 | 19.0 | 20.0 | 13 | 0.070 % |
| falling calm | 28.2 % | 153 | 33.0 | 46.8 | 0 | - |
| falling agitated | 11.0 % | 83 | 33.0 | 33.7 | 2745 | 0.033 % |
| unknown | 17.5 % | 201 | 19.0 | 22.1 | 32 | -0.097 % |
