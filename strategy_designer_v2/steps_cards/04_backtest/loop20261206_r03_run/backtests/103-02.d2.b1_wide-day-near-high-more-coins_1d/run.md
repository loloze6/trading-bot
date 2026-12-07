# Backtest of 103-02.d2.b1_wide-day-near-high-more-coins_1d

- Plan: `../../../../03_test_plan/loop20261206_r03_run/plans/103-02.d2.b1_wide-day-near-high-more-coins_1d.md`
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
| w16 | 28 | 0.02346 | 62.399 |
| w17 | 6 | -0.123872 | -11.154 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 15 | -0.167486 | -9.229 |
| w24 | 16 | 0.060543 | 12.33 |
| w25 | 22 | 0.1998 | 89.902 |
| w26 | 21 | 0.045844 | 1.091 |
| w27 | 0 | -0.062714 | 0.0 |
| w28 | 9 | -0.211805 | -14.637 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.056244 | -3.51 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 31 | -0.008331 | -0.618 |
| w16 | 24 | -0.100317 | -4.161 |
| w17 | 2 | 0.032713 | 0.762 |
| w18 | 18 | -0.19403 | -15.039 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.050522 | 0.0 |
| w25 | 15 | 0.156086 | 25.168 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.274137 | -2.798 |
| w28 | 13 | -0.190513 | -5.654 |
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
| w13 | 9 | -0.078893 | -10.05 |
| w14 | 13 | -0.20556 | -9.094 |
| w15 | 4 | -0.082481 | -3.488 |
| w16 | 31 | 0.070064 | 35.529 |
| w17 | 7 | 0.035961 | -5.778 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.117959 | -16.657 |
| w26 | 16 | 0.086526 | 4.255 |
| w27 | 8 | -0.242369 | -18.9 |
| w28 | 4 | -0.105986 | -2.728 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | -0.014047 | 24.475 |
| w31 | 8 | -0.187111 | -10.64 |
| w32 | 2 | -0.123002 | -2.564 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 26 | -0.036689 | -11.063 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.058407 | 0.0 |
| w28 | 21 | -0.109574 | -26.288 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.075089 | -5.925 |
| w23 | 2 | -0.054524 | -1.494 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | 0.194722 | 28.693 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.060843 | 0.0 |
| w28 | 9 | -0.204166 | -11.141 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 14 | -0.025216 | -12.436 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.031797 | -1.988 |
| w22 | 3 | 0.043238 | 4.395 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.007917 | 1.258 |
| w26 | 28 | -0.043628 | -7.136 |
| w27 | 6 | -0.166345 | -6.051 |
| w28 | 11 | -0.107668 | -11.125 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 30 | 0.036066 | 45.304 |
| w26 | 22 | -0.107921 | -8.837 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | -0.139366 | -0.125 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.184357 | -10.811 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.063655 | 0.0 |
| w28 | 9 | -0.263035 | -10.021 |
| w29 | 8 | -0.035244 | -6.862 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 6 | 0.147006 | 20.052 |
| w5 | 38 | 0.16205 | 142.723 |
| w6 | 8 | -0.134033 | -6.05 |
| w7 | 4 | -0.084639 | -3.055 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 21 | -0.091225 | 3.498 |
| w15 | 26 | 0.006188 | 38.802 |
| w16 | 37 | -0.125804 | 29.052 |
| w17 | 13 | -0.024448 | 7.495 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 34 | 0.172214 | 31.12 |
| w26 | 33 | 0.090214 | 10.633 |
| w27 | 0 | -0.046763 | 0.0 |
| w28 | 15 | -0.169373 | -19.608 |
| w29 | 9 | -0.091725 | -0.408 |
| w30 | 6 | -0.223357 | -7.727 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.080428 | -3.722 |
| w23 | 1 | -0.084691 | -1.454 |
| w24 | 11 | -0.106662 | -7.56 |
| w25 | 18 | 0.147211 | 68.672 |
| w26 | 19 | 0.018174 | -1.243 |
| w27 | 0 | -0.0868 | 0.0 |
| w28 | 6 | -0.200124 | -14.865 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.198659 | 48.461 |
| w25 | 28 | 0.069902 | 16.285 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.066561 | 0.0 |
| w28 | 8 | -0.232544 | -14.453 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 17 | 0.003164 | 2.684 |
| w2 | 11 | -0.067718 | -4.116 |
| w3 | 3 | 0.09458 | 15.371 |
| w4 | 42 | 0.018633 | 19.969 |
| w5 | 48 | 0.067939 | 90.036 |
| w6 | 47 | 0.117538 | 112.401 |
| w7 | 4 | -0.177312 | -15.485 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 15 | 0.049 | 19.224 |
| w12 | 14 | -0.056134 | -21.229 |
| w13 | 0 | None | 0.0 |
| w14 | 12 | -0.218224 | -3.914 |
| w15 | 0 | None | 0.0 |
| w16 | 35 | -0.131135 | 15.183 |
| w17 | 9 | -0.080116 | -14.786 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 42 | 0.038314 | 31.671 |
| w26 | 44 | -0.028854 | -3.962 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.001994 | 0.783 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25450 coin-days, 3953 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 52 of 362 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.3 % | 164 | 36.0 | 50.1 | 3888 | 0.127 % |
| choppy | 20.7 % | 217 | 21.0 | 24.3 | 65 | 0.169 % |
| falling | 47.0 % | 190 | 64.5 | 63.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 370 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.1 % | 197 | 53.0 | 59.5 | 0 | - |
| agitated | 35.1 % | 166 | 47.0 | 53.7 | 3910 | 0.124 % |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 43 | 0.400 % |

**Regime**: false changes 60 of 651 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.1 % | 91 | 16.0 | 28.4 | 0 | - |
| rising agitated | 16.5 % | 102 | 30.0 | 41.1 | 3845 | 0.124 % |
| choppy calm | 10.4 % | 123 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 6.2 % | 85 | 19.0 | 18.6 | 65 | 0.169 % |
| falling calm | 25.5 % | 151 | 29.0 | 43.0 | 0 | - |
| falling agitated | 12.4 % | 92 | 31.5 | 34.3 | 0 | - |
| unknown | 18.9 % | 216 | 19.0 | 22.2 | 43 | 0.400 % |
