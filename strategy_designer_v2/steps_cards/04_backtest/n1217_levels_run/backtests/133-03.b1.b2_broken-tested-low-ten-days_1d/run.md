# Backtest of 133-03.b1.b2_broken-tested-low-ten-days_1d

- Plan: `../../../../03_test_plan/n1217_levels_run/plans/133-03.b1.b2_broken-tested-low-ten-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | 0.002338 | -13.848 |
| w2 | 9 | 0.056076 | -1.051 |
| w3 | 19 | -0.105374 | -46.315 |
| w4 | 16 | 0.005767 | -19.46 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 5 | -0.008577 | 12.227 |
| w9 | 5 | 0.083855 | 54.66 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | 0.038168 | 2.972 |
| w12 | 4 | -0.112788 | -4.612 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | -0.062303 | -35.787 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.045036 | -10.277 |
| w19 | 12 | -0.116791 | -9.936 |
| w20 | 3 | 0.023225 | 43.327 |
| w21 | 8 | -0.137075 | -36.272 |
| w22 | 13 | -0.083895 | -22.149 |
| w23 | 8 | -0.123173 | -23.643 |
| w24 | 19 | -0.085713 | -42.181 |
| w25 | 14 | -0.067275 | -32.284 |
| w26 | 8 | 0.073908 | 62.616 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.099128 | -15.7 |
| w29 | 8 | 0.01612 | -14.703 |
| w30 | 4 | 0.003569 | -1.735 |
| w31 | 3 | 0.095116 | 17.495 |
| w32 | 2 | 0.145121 | 30.91 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.082268 | -8.136 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.069849 | -3.254 |
| w19 | 4 | 0.111108 | 36.393 |
| w20 | 3 | -0.104218 | -2.539 |
| w21 | 8 | -0.186648 | -1.049 |
| w22 | 8 | 0.141662 | -8.079 |
| w23 | 2 | -0.086867 | -6.676 |
| w24 | 13 | -0.002053 | -24.002 |
| w25 | 4 | -0.002509 | -5.303 |
| w26 | 1 | 0.118765 | 17.258 |
| w27 | 9 | -0.008158 | -57.187 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.07003 | -34.799 |
| w30 | 13 | -0.007199 | 30.281 |
| w31 | 10 | -0.074259 | -29.366 |
| w32 | 10 | 0.016625 | -24.137 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | -0.058496 | -26.909 |
| w7 | 1 | 0.133756 | 10.677 |
| w8 | 8 | -0.011293 | 26.069 |
| w9 | 3 | 0.047659 | 64.684 |
| w10 | 6 | -0.101498 | -11.279 |
| w11 | 7 | -0.062161 | -3.367 |
| w12 | 9 | 0.029586 | 0.95 |
| w13 | 4 | -0.133113 | -31.007 |
| w14 | 11 | -0.119114 | -30.372 |
| w15 | 7 | -0.1698 | -18.37 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.015438 | -12.687 |
| w19 | 10 | 0.098033 | 36.349 |
| w20 | 0 | None | 0.0 |
| w21 | 19 | -0.09935 | -15.478 |
| w22 | 8 | 0.028545 | -12.636 |
| w23 | 28 | 0.11153 | 8.039 |
| w24 | 12 | 0.002227 | -31.386 |
| w25 | 10 | 0.128373 | 28.957 |
| w26 | 14 | 0.045848 | -20.692 |
| w27 | 5 | 0.080892 | -20.396 |
| w28 | 6 | -0.077777 | -19.475 |
| w29 | 6 | 0.032306 | 9.972 |
| w30 | 4 | -0.060492 | -11.642 |
| w31 | 4 | -0.085806 | -7.934 |
| w32 | 5 | 0.233708 | 14.438 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | 0.062803 | 5.264 |
| w18 | 3 | 0.020964 | -22.043 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | -0.094767 | 21.701 |
| w21 | 5 | 0.189383 | 12.012 |
| w22 | 6 | -0.062669 | -3.515 |
| w23 | 13 | -0.020181 | 25.822 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.028325 | 10.143 |
| w26 | 4 | -0.028563 | -14.54 |
| w27 | 9 | 0.026782 | -20.827 |
| w28 | 4 | 0.018723 | 18.86 |
| w29 | 8 | -0.029354 | -54.038 |
| w30 | 6 | -0.032428 | 28.866 |
| w31 | 9 | 0.023412 | 25.034 |
| w32 | 14 | 0.088432 | -18.871 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | -0.031 | -9.636 |
| w18 | 5 | -0.07165 | 0.283 |
| w19 | 4 | 0.080417 | 0.554 |
| w20 | 4 | -0.011133 | 7.605 |
| w21 | 13 | 0.022347 | 50.392 |
| w22 | 5 | -0.08953 | -25.365 |
| w23 | 10 | -0.054721 | 23.711 |
| w24 | 12 | -0.011927 | -44.707 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.073721 | 34.849 |
| w27 | 5 | -0.020188 | -34.195 |
| w28 | 3 | 0.166784 | 39.968 |
| w29 | 5 | 0.003805 | 9.401 |
| w30 | 8 | 0.063236 | 40.409 |
| w31 | 6 | -0.072294 | 12.133 |
| w32 | 7 | -0.026276 | 9.182 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.090481 | -0.686 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.033641 | 9.981 |
| w19 | 3 | -0.39126 | -3.655 |
| w20 | 3 | 0.098575 | 23.205 |
| w21 | 5 | 0.004815 | -41.314 |
| w22 | 8 | -0.236548 | -27.933 |
| w23 | 16 | -0.047593 | -5.969 |
| w24 | 19 | 0.040561 | -23.677 |
| w25 | 8 | 0.034073 | -58.057 |
| w26 | 3 | -0.003639 | 8.674 |
| w27 | 4 | 0.081103 | -18.874 |
| w28 | 6 | 0.086517 | 12.849 |
| w29 | 6 | -0.059268 | -20.536 |
| w30 | 4 | 0.058347 | 27.406 |
| w31 | 3 | 0.141559 | 16.695 |
| w32 | 11 | -0.039811 | -43.14 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 6 | 0.021711 | 35.299 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 10 | 0.11117 | -10.711 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.11526 | 4.461 |
| w11 | 3 | 0.030957 | 9.572 |
| w12 | 8 | 0.22427 | 43.348 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 9 | -0.125486 | -11.565 |
| w16 | 2 | 0.03948 | -17.742 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.059477 | -5.512 |
| w19 | 2 | 0.16985 | 46.591 |
| w20 | 12 | -0.002676 | 16.211 |
| w21 | 9 | -0.110035 | -0.017 |
| w22 | 10 | -0.110786 | -43.056 |
| w23 | 18 | -0.11635 | -6.124 |
| w24 | 17 | 0.06399 | -16.779 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.044408 | 36.195 |
| w27 | 12 | -0.035599 | -35.203 |
| w28 | 7 | -0.131169 | 6.173 |
| w29 | 5 | 0.00383 | -19.503 |
| w30 | 7 | 0.142311 | 31.436 |
| w31 | 3 | -0.00841 | 3.761 |
| w32 | 3 | 0.263828 | 62.561 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 181 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 3 | -0.014426 | 35.119 |
| w9 | 5 | -0.091845 | 0.098 |
| w10 | 11 | 0.154685 | -12.285 |
| w11 | 9 | 0.030966 | -22.531 |
| w12 | 8 | -0.008942 | 15.527 |
| w13 | 2 | 0.19504 | 49.521 |
| w14 | 12 | 0.003471 | -31.281 |
| w15 | 1 | 0.049092 | 0.243 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.012669 | -4.974 |
| w18 | 5 | 0.001169 | 22.908 |
| w19 | 10 | -0.091871 | 15.881 |
| w21 | 5 | 0.024795 | -49.128 |
| w22 | 12 | -0.068136 | -42.506 |
| w23 | 5 | -0.001326 | 1.12 |
| w24 | 4 | -0.046957 | -16.476 |
| w25 | 6 | 0.028121 | 9.034 |
| w26 | 10 | -0.121363 | -33.971 |
| w27 | 15 | 0.150049 | -63.2 |
| w28 | 3 | -0.030879 | -10.962 |
| w29 | 9 | 0.075817 | -2.467 |
| w30 | 11 | 0.005204 | 29.113 |
| w31 | 10 | -0.019958 | 24.635 |
| w32 | 27 | 0.088044 | -3.921 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 7 | 0.074808 | 35.252 |
| w14 | 10 | 0.033512 | -30.699 |
| w15 | 5 | 0.012004 | -36.781 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.139589 | 26.71 |
| w19 | 5 | -0.001183 | 4.263 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.067916 | 2.457 |
| w22 | 5 | 0.050201 | -10.028 |
| w23 | 17 | -0.000711 | 43.668 |
| w24 | 6 | 0.003841 | -20.782 |
| w25 | 4 | -0.087634 | -7.983 |
| w26 | 3 | 0.01698 | 49.161 |
| w27 | 3 | 0.006079 | -28.445 |
| w28 | 7 | -0.024175 | 8.883 |
| w29 | 18 | -0.152425 | -38.267 |
| w30 | 8 | 0.082218 | 34.802 |
| w31 | 1 | 0.07874 | 0.269 |
| w32 | 6 | -0.016542 | 20.869 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | -0.04092 | -7.056 |
| w19 | 3 | 0.104231 | 28.692 |
| w20 | 4 | -0.102686 | 18.385 |
| w21 | 4 | 0.165979 | 38.076 |
| w22 | 3 | 0.031288 | -2.185 |
| w23 | 12 | 0.050869 | 20.484 |
| w24 | 9 | 0.071963 | -26.514 |
| w25 | 2 | -0.025543 | -2.903 |
| w26 | 1 | 0.196815 | 1.719 |
| w27 | 4 | -0.022134 | -22.302 |
| w28 | 1 | 0.056122 | 20.557 |
| w29 | 2 | -0.081328 | -2.703 |
| w30 | 9 | -0.083846 | 16.463 |
| w31 | 8 | 0.001881 | 13.271 |
| w32 | 9 | -0.032833 | 5.56 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | 0.084149 | 7.161 |
| w23 | 18 | 0.017854 | 19.324 |
| w24 | 26 | -0.03603 | -48.154 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.054493 | 6.421 |
| w27 | 4 | 0.015797 | -25.623 |
| w28 | 1 | 0.243412 | 27.457 |
| w29 | 6 | 0.046402 | -5.913 |
| w30 | 2 | -0.031423 | -9.609 |
| w31 | 8 | -0.01167 | -1.305 |
| w32 | 2 | 0.150151 | 19.279 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 181 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.039886 | 4.96 |
| w22 | 7 | -0.009559 | -19.211 |
| w23 | 10 | -0.0715 | 43.96 |
| w24 | 13 | 0.146772 | -14.512 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.07953 | 56.846 |
| w27 | 2 | 0.00258 | -11.917 |
| w28 | 1 | 0.223393 | 19.417 |
| w29 | 5 | -0.100149 | -31.102 |
| w30 | 3 | -0.037756 | 8.923 |
| w31 | 1 | 0.038037 | 18.995 |
| w32 | 11 | -0.149044 | -13.416 |


## The regime (common/regime.md, A regime's measures)

29336 coin-days, 7687 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 444 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 29.8 % | 190 | 35.0 | 46.0 | 1164 | 0.013 % |
| choppy | 23.5 % | 268 | 22.0 | 25.7 | 1971 | 0.052 % |
| falling | 46.7 % | 226 | 61.0 | 60.6 | 4552 | -0.044 % |
| unknown | 0.1 % | 1 | 21.0 | 21.0 | 0 | - |

**Agitation**: false changes 29 of 390 changes (7 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.7 % | 215 | 63.0 | 60.9 | 4755 | -0.046 % |
| agitated | 30.2 % | 172 | 41.5 | 51.6 | 1518 | 0.125 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 1414 | -0.039 % |

**Regime**: false changes 68 of 701 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.9 % | 99 | 16.0 | 23.5 | 465 | -0.017 % |
| rising agitated | 13.6 % | 104 | 28.0 | 38.4 | 415 | 0.230 % |
| choppy calm | 10.9 % | 146 | 19.0 | 21.9 | 1139 | -0.009 % |
| choppy agitated | 6.0 % | 88 | 19.0 | 20.0 | 380 | 0.425 % |
| falling calm | 25.8 % | 170 | 31.0 | 44.5 | 3151 | -0.064 % |
| falling agitated | 10.6 % | 91 | 33.0 | 34.2 | 723 | -0.092 % |
| unknown | 25.1 % | 244 | 19.0 | 30.2 | 1414 | -0.039 % |
