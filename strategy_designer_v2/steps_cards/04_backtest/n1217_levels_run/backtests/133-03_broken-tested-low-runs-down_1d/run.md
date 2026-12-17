# Backtest of 133-03_broken-tested-low-runs-down_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-03_broken-tested-low-runs-down_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 23 | -0.020638 | -13.528 |
| w2 | 16 | 0.003913 | -10.088 |
| w3 | 21 | -0.174212 | -44.043 |
| w4 | 15 | -0.00608 | -7.2 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 12 | -0.035438 | 0.553 |
| w9 | 4 | 0.112748 | 6.44 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | 0.038168 | 2.972 |
| w12 | 13 | -0.140661 | -11.822 |
| w13 | 0 | None | 0.0 |
| w14 | 2 | -0.083235 | -0.826 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.10017 | -8.424 |
| w19 | 11 | -0.052346 | 3.119 |
| w20 | 4 | -0.095064 | 1.719 |
| w21 | 20 | -0.197628 | -21.502 |
| w22 | 11 | -0.082513 | -2.06 |
| w23 | 13 | -0.097118 | -13.811 |
| w24 | 9 | -0.110738 | -8.576 |
| w25 | 23 | -0.069539 | -26.555 |
| w26 | 20 | 0.060037 | 24.475 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.0941 | -13.536 |
| w29 | 3 | 0.000145 | -1.31 |
| w30 | 15 | -0.107133 | -13.276 |
| w31 | 4 | 0.109735 | 7.384 |
| w32 | 4 | 0.280473 | 27.107 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | 0.062763 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.032317 | -20.062 |
| w19 | 4 | 0.158906 | 15.878 |
| w20 | 0 | -0.111424 | 0.0 |
| w21 | 6 | -0.244644 | -5.865 |
| w22 | 23 | 0.00234 | 0.594 |
| w23 | 0 | -0.073811 | 0.0 |
| w24 | 9 | -0.011829 | -10.869 |
| w25 | 2 | -0.025126 | 0.698 |
| w26 | 3 | 0.111896 | 3.486 |
| w27 | 3 | 0.0038 | -8.29 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.024996 | -15.858 |
| w30 | 18 | -0.046013 | 20.569 |
| w31 | 9 | -0.017565 | 0.538 |
| w32 | 14 | 0.011718 | -4.832 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 2 | -0.058496 | -10.155 |
| w7 | 0 | 0.133756 | 0.0 |
| w8 | 3 | -0.013729 | 0.01 |
| w9 | 15 | 0.105125 | 38.692 |
| w10 | 0 | -0.117603 | 0.0 |
| w11 | 10 | -0.041553 | -6.69 |
| w12 | 14 | 0.20593 | 11.707 |
| w13 | 3 | -0.123994 | -35.248 |
| w14 | 7 | -0.03488 | -13.25 |
| w15 | 4 | -0.12907 | -12.901 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | -0.013564 | -3.208 |
| w19 | 20 | -0.015369 | 7.501 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.007506 | -0.371 |
| w22 | 24 | 0.015637 | -15.185 |
| w23 | 34 | 0.183645 | 14.876 |
| w24 | 19 | 0.004044 | -15.728 |
| w25 | 23 | -0.034436 | -1.62 |
| w26 | 8 | 0.035503 | -1.329 |
| w27 | 5 | 0.109355 | -1.779 |
| w28 | 9 | -0.106077 | -20.267 |
| w29 | 5 | 0.068609 | 12.194 |
| w30 | 2 | -0.037946 | -2.985 |
| w31 | 0 | -0.068692 | 0.0 |
| w32 | 9 | 0.103726 | 1.392 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | 0.062803 | 0.512 |
| w18 | 0 | 0.020964 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.068569 | -3.441 |
| w21 | 4 | 0.391699 | 13.129 |
| w22 | 15 | -0.034273 | -8.158 |
| w23 | 17 | -0.068192 | 0.442 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.106213 | 5.077 |
| w26 | 6 | -0.033201 | -1.863 |
| w27 | 10 | 0.030894 | -1.033 |
| w28 | 12 | -0.004974 | 12.145 |
| w29 | 6 | -0.078377 | -19.353 |
| w30 | 1 | 0.002322 | 1.366 |
| w31 | 7 | -0.044784 | 0.022 |
| w32 | 20 | 0.033286 | 0.153 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | -0.054478 | 0.0 |
| w18 | 5 | -0.100706 | -6.551 |
| w19 | 4 | 0.144507 | 4.589 |
| w20 | 0 | -0.047709 | 0.0 |
| w21 | 7 | 0.016664 | 24.931 |
| w22 | 5 | -0.088665 | -1.871 |
| w23 | 22 | -0.090499 | -3.423 |
| w24 | 2 | -0.026774 | -1.928 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.048744 | 2.438 |
| w27 | 7 | 0.05527 | -12.011 |
| w28 | 5 | 0.13382 | 28.051 |
| w29 | 19 | -0.190146 | -7.399 |
| w30 | 17 | 0.096925 | 25.548 |
| w31 | 3 | 0.012321 | 1.205 |
| w32 | 7 | -0.16322 | -28.107 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | 0.16883 | 1.488 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.055327 | -2.512 |
| w19 | 1 | -0.39126 | -0.025 |
| w20 | 5 | 0.202117 | 9.92 |
| w21 | 2 | -0.016312 | -0.418 |
| w22 | 11 | -0.156996 | -21.819 |
| w23 | 28 | -0.133502 | -17.009 |
| w24 | 16 | -0.009164 | -13.417 |
| w25 | 14 | 0.025494 | -16.068 |
| w26 | 1 | 0.028839 | 1.112 |
| w27 | 0 | 0.052133 | 0.0 |
| w28 | 2 | 0.024428 | 7.956 |
| w29 | 9 | -0.172946 | -7.407 |
| w30 | 6 | 0.062149 | 7.145 |
| w31 | 1 | 0.189416 | 6.376 |
| w32 | 13 | -0.038996 | -0.832 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 8 | 0.027815 | 4.053 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 8 | 0.230098 | -6.22 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | 0.11526 | 0.0 |
| w11 | 4 | 0.000155 | 5.732 |
| w12 | 10 | 0.120639 | 11.625 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 14 | -0.11202 | -8.783 |
| w16 | 4 | 0.033737 | -15.237 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.045663 | 1.55 |
| w19 | 2 | 0.16985 | 21.185 |
| w20 | 14 | 0.020826 | 10.698 |
| w21 | 19 | -0.084981 | -7.402 |
| w22 | 10 | -0.079143 | -24.064 |
| w23 | 26 | -0.148022 | -11.861 |
| w24 | 23 | 0.076705 | -5.247 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | 0.011982 | 19.48 |
| w27 | 14 | -0.081326 | -14.022 |
| w28 | 20 | -0.144284 | 4.514 |
| w29 | 2 | -0.031163 | -0.839 |
| w30 | 13 | 0.163407 | 23.341 |
| w31 | 3 | -0.067365 | -1.804 |
| w32 | 8 | 0.258716 | 15.979 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 181 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 3 | -0.051703 | 3.69 |
| w9 | 3 | -0.149674 | -4.269 |
| w10 | 11 | -0.037567 | -6.339 |
| w11 | 12 | 0.08255 | -31.421 |
| w12 | 3 | 0.001029 | 0.114 |
| w13 | 6 | 0.158582 | 27.967 |
| w14 | 4 | -0.057149 | -2.824 |
| w15 | 1 | 0.049092 | 0.076 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.060953 | -2.865 |
| w18 | 16 | -0.072658 | 11.849 |
| w19 | 13 | -0.067825 | 10.087 |
| w21 | 2 | 0.048374 | 2.841 |
| w22 | 3 | -0.028329 | -3.932 |
| w23 | 8 | -0.00719 | -5.091 |
| w24 | 10 | -0.069284 | -15.622 |
| w25 | 6 | 0.047067 | 8.126 |
| w26 | 20 | -0.091426 | -25.68 |
| w27 | 19 | 0.135001 | -20.248 |
| w28 | 3 | -0.030879 | -15.246 |
| w29 | 10 | -0.094826 | -6.812 |
| w30 | 23 | 0.027439 | 24.676 |
| w31 | 0 | -0.011864 | 0.0 |
| w32 | 21 | -0.007292 | -11.684 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 11 | 0.078305 | -0.091 |
| w14 | 8 | -0.064254 | -8.636 |
| w15 | 8 | 0.051248 | -5.385 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.038194 | 6.83 |
| w19 | 13 | 0.024995 | 9.565 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.023673 | -0.236 |
| w22 | 2 | 0.17347 | 1.943 |
| w23 | 42 | -0.055479 | 15.427 |
| w24 | 0 | 0.023272 | 0.0 |
| w25 | 7 | -0.044686 | -6.294 |
| w26 | 5 | -0.022052 | 18.745 |
| w27 | 2 | 0.049537 | -1.577 |
| w28 | 4 | 0.092011 | 4.723 |
| w29 | 21 | -0.096595 | -13.072 |
| w30 | 8 | 0.109265 | 38.226 |
| w31 | 0 | 0.079276 | 0.0 |
| w32 | 12 | 0.008532 | 12.521 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | -0.065269 | 0.0 |
| w19 | 11 | 0.041 | 8.043 |
| w20 | 2 | -0.053107 | 0.617 |
| w21 | 1 | 0.391553 | 5.92 |
| w22 | 9 | -0.009156 | -0.292 |
| w23 | 1 | 0.085897 | 11.671 |
| w24 | 17 | 0.045602 | -13.431 |
| w25 | 2 | -0.04986 | -4.896 |
| w26 | 0 | 0.196815 | 0.0 |
| w27 | 2 | -0.045451 | -3.9 |
| w28 | 4 | -0.041996 | 12.008 |
| w29 | 2 | -0.081328 | -1.722 |
| w30 | 13 | -0.104028 | -3.396 |
| w31 | 0 | -0.020923 | 0.0 |
| w32 | 8 | 0.03692 | 9.205 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.070657 | 6.42 |
| w23 | 17 | 0.031278 | 11.67 |
| w24 | 27 | 0.054426 | -21.007 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.036012 | 3.538 |
| w27 | 0 | 0.052286 | 0.0 |
| w28 | 5 | 0.193029 | 19.879 |
| w29 | 0 | 0.041484 | 0.0 |
| w30 | 4 | -0.025239 | -5.583 |
| w31 | 2 | 0.049259 | 4.068 |
| w32 | 4 | 0.152669 | 16.239 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.018936 | 0.772 |
| w22 | 7 | -0.046533 | -2.117 |
| w23 | 19 | -0.215489 | 1.172 |
| w24 | 17 | 0.065902 | -17.274 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.08419 | 16.517 |
| w27 | 2 | -0.031971 | -0.576 |
| w28 | 1 | 0.238604 | 6.573 |
| w29 | 7 | -0.096922 | -10.316 |
| w30 | 1 | 0.060432 | 6.54 |
| w31 | 0 | 0.038037 | 0.0 |
| w32 | 3 | -0.048853 | -4.755 |


## The regime (common/regime.md, A regime's measures)

29336 coin-days, 4456 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 444 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 190 | 35.0 | 46.0 | 782 | -0.080 % |
| choppy | 23.5 % | 268 | 22.0 | 25.7 | 1224 | 0.068 % |
| falling | 46.7 % | 226 | 61.0 | 60.6 | 2450 | -0.037 % |
| unknown | 0.1 % | 1 | 21.0 | 21.0 | 0 | - |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 215 | 63.0 | 60.9 | 2860 | -0.044 % |
| agitated | 30.2 % | 172 | 41.5 | 51.6 | 838 | 0.109 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 758 | -0.047 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.9 % | 99 | 16.0 | 23.5 | 309 | -0.168 % |
| rising agitated | 13.6 % | 104 | 28.0 | 38.4 | 275 | 0.086 % |
| choppy calm | 10.9 % | 146 | 19.0 | 21.9 | 721 | 0.014 % |
| choppy agitated | 6.0 % | 88 | 19.0 | 20.0 | 259 | 0.407 % |
| falling calm | 25.8 % | 170 | 31.0 | 44.5 | 1830 | -0.046 % |
| falling agitated | 10.6 % | 91 | 33.0 | 34.2 | 304 | -0.125 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 758 | -0.047 % |
