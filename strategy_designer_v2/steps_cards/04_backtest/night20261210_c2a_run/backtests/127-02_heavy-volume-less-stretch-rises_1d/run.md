# Backtest of 127-02_heavy-volume-less-stretch-rises_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/127-02_heavy-volume-less-stretch-rises_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.028409 | 0.0 |
| w2 | 18 | -0.076921 | -20.19 |
| w3 | 0 | None | 0.0 |
| w4 | 6 | 0.073166 | 3.193 |
| w5 | 31 | 0.118449 | 46.037 |
| w6 | 27 | 0.035819 | 17.452 |
| w7 | 15 | -0.054715 | -21.12 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.076332 | -9.043 |
| w11 | 21 | 0.035867 | 13.792 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.028037 | 6.89 |
| w14 | 6 | 0.056422 | 6.548 |
| w15 | 15 | -0.00532 | 13.599 |
| w16 | 25 | -0.109335 | 21.322 |
| w17 | 6 | 0.020756 | -1.518 |
| w18 | 7 | -0.015431 | -12.853 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.054717 | -7.918 |
| w22 | 22 | -0.093316 | -5.212 |
| w23 | 3 | -0.019059 | -16.388 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.037256 | 4.049 |
| w26 | 9 | -0.044591 | -3.377 |
| w27 | 3 | 0.098343 | 7.061 |
| w28 | 19 | -0.099134 | -6.014 |
| w29 | 8 | 0.0819 | -0.822 |
| w30 | 10 | -0.02866 | -3.49 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.111856 | 5.197 |
| w16 | 24 | -0.09469 | 10.146 |
| w17 | 8 | 0.174322 | -5.221 |
| w18 | 19 | -0.04208 | 4.088 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.225806 | 15.625 |
| w25 | 13 | -0.067501 | -8.525 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.02991 | -0.757 |
| w28 | 16 | 0.129804 | -2.783 |
| w29 | 3 | -0.039477 | -5.877 |
| w30 | 3 | 0.032637 | 1.977 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 20 | 0.065288 | 31.284 |
| w7 | 10 | 0.013586 | -2.083 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 12 | -0.069354 | -5.362 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.04707 | -29.868 |
| w14 | 27 | 0.047051 | 6.721 |
| w15 | 8 | -0.190018 | -18.127 |
| w16 | 22 | -0.068842 | 9.238 |
| w17 | 7 | 0.166521 | 9.914 |
| w18 | 9 | 0.058739 | 9.196 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.165835 | -13.002 |
| w25 | 2 | -0.180965 | 3.188 |
| w26 | 11 | -0.071211 | 2.2 |
| w27 | 20 | 0.171111 | 50.516 |
| w28 | 4 | 0.081904 | 0.749 |
| w29 | 0 | None | 0.0 |
| w30 | 31 | 0.050514 | 70.077 |
| w31 | 8 | -0.030507 | -19.939 |
| w32 | 13 | -0.145108 | -8.311 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.056756 | -3.094 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.012493 | 2.581 |
| w25 | 24 | -0.065887 | -14.726 |
| w26 | 0 | None | 0.0 |
| w27 | 38 | 0.046134 | 58.245 |
| w28 | 12 | 0.099505 | -11.903 |
| w29 | 18 | -0.030456 | -9.241 |
| w30 | 7 | 0.028326 | -2.169 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.129256 | 5.324 |
| w23 | 2 | 0.03926 | -2.221 |
| w24 | 10 | 0.123597 | 22.496 |
| w25 | 14 | -0.032801 | -0.545 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.16292 | -15.181 |
| w28 | 8 | -0.030324 | -7.753 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 8 | 0.064366 | 7.229 |
| w16 | 18 | 0.020105 | 54.077 |
| w17 | 6 | 0.234796 | 13.21 |
| w18 | 1 | -0.004127 | -0.889 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.010996 | -6.65 |
| w22 | 8 | -0.037561 | -4.429 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.065395 | 4.966 |
| w25 | 24 | -0.034 | 21.932 |
| w26 | 10 | 0.10904 | -0.435 |
| w27 | 7 | 0.087077 | 16.567 |
| w28 | 14 | 0.010511 | -4.455 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | -0.060847 | -10.612 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 24 | 0.058569 | -3.416 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.035573 | -10.624 |
| w14 | 7 | -0.068745 | -4.985 |
| w15 | 8 | -0.059645 | 3.607 |
| w16 | 23 | -0.106853 | 12.943 |
| w17 | 7 | 0.023904 | -14.102 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | -0.026193 | -17.191 |
| w23 | 5 | -0.004727 | -0.594 |
| w24 | 36 | 0.084426 | 11.022 |
| w25 | 23 | 0.043481 | 26.38 |
| w26 | 10 | 0.047735 | -14.156 |
| w27 | 3 | -0.041202 | -0.98 |
| w28 | 7 | -0.027623 | -0.58 |
| w29 | 22 | 0.028348 | 9.499 |
| w30 | 19 | 0.103643 | -1.006 |
| w31 | 10 | 0.001292 | -6.579 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 30 | 0.1185 | 23.587 |
| w7 | 18 | 0.034466 | -13.316 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 23 | -0.063265 | -10.982 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.027712 | -31.284 |
| w14 | 25 | 0.082854 | 17.704 |
| w15 | 47 | 0.020163 | 14.438 |
| w16 | 25 | 0.030036 | 40.32 |
| w17 | 9 | 0.046292 | -31.573 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.004986 | -4.878 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | 0.059086 | -16.047 |
| w23 | 6 | -0.040843 | -2.27 |
| w24 | 18 | -0.097521 | -4.384 |
| w25 | 2 | -0.144092 | -21.817 |
| w26 | 19 | 0.113143 | -2.446 |
| w27 | 9 | -0.203357 | -12.812 |
| w28 | 32 | 0.030069 | 15.61 |
| w29 | 28 | -0.037925 | -24.009 |
| w30 | 19 | 0.035 | 17.229 |
| w31 | 9 | -0.067599 | 13.369 |
| w32 | 1 | 0.073972 | 6.237 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 13 | -0.035293 | -7.428 |
| w14 | 9 | 0.165847 | 24.63 |
| w15 | 32 | -0.077293 | 5.199 |
| w16 | 35 | -0.076711 | 34.51 |
| w17 | 7 | 0.149476 | -5.04 |
| w18 | 25 | 0.10666 | 37.573 |
| w19 | 5 | 0.025603 | -6.926 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.101935 | -7.65 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.04753 | 13.695 |
| w25 | 26 | 0.048361 | 0.578 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | -0.129445 | -9.992 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 41 | -0.031582 | 51.45 |
| w17 | 5 | 0.19137 | -4.32 |
| w18 | 30 | 0.139145 | 21.927 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.194227 | -17.229 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.072081 | 1.057 |
| w23 | 35 | -0.168467 | -10.7 |
| w24 | 34 | 0.170081 | 80.313 |
| w25 | 30 | -0.016697 | 0.808 |
| w26 | 11 | -0.062887 | -7.383 |
| w27 | 26 | 0.085975 | 56.335 |
| w28 | 26 | 0.120598 | 9.193 |
| w29 | 30 | 0.053789 | 29.278 |
| w30 | 12 | 0.114154 | 2.661 |
| w31 | 7 | 0.013549 | 7.319 |
| w32 | 29 | -0.134031 | -14.133 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 24 | -0.007744 | 15.262 |
| w3 | 15 | 0.011269 | -4.622 |
| w4 | 14 | 0.297612 | 75.823 |
| w5 | 28 | -0.05066 | 25.2 |
| w6 | 33 | 0.012596 | 21.247 |
| w7 | 12 | -0.065355 | -11.769 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.119136 | -6.26 |
| w11 | 21 | 0.002402 | -7.735 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.305669 | -42.491 |
| w14 | 34 | 0.101131 | 40.963 |
| w15 | 38 | 0.027672 | 28.279 |
| w16 | 32 | 0.055625 | 57.681 |
| w17 | 18 | 0.14166 | -24.009 |
| w18 | 40 | 0.102552 | -11.692 |
| w19 | 1 | -0.084318 | -7.81 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 30 | 0.186349 | 27.804 |
| w23 | 21 | 0.031525 | -18.55 |
| w24 | 13 | 0.045123 | 9.633 |
| w25 | 25 | 0.065402 | -1.8 |
| w26 | 12 | 0.024722 | 12.179 |
| w27 | 10 | -0.087686 | -4.105 |
| w28 | 8 | 0.013404 | -12.145 |
| w29 | 17 | -0.008331 | 36.205 |
| w30 | 15 | -0.132384 | -14.761 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 26 | 0.124301 | 9.891 |
| w23 | 5 | 0.031937 | -9.185 |
| w24 | 6 | 0.135135 | 8.749 |
| w25 | 27 | -0.035387 | -16.003 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.032885 | 9.289 |
| w28 | 19 | 0.077577 | -0.393 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | 0.072278 | 10.421 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31162 coin-days, 7077 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 74 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 214 | 35.0 | 48.3 | 6868 | 0.085 % |
| choppy | 24.2 % | 300 | 22.0 | 25.1 | 209 | 0.624 % |
| falling | 42.6 % | 234 | 48.0 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.7 % | 226 | 60.5 | 60.2 | 2181 | 0.092 % |
| agitated | 31.5 % | 192 | 44.0 | 51.2 | 2780 | 0.088 % |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 2116 | 0.127 % |

**Regime**: false changes 81 of 794 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 111 | 18.0 | 27.1 | 2120 | 0.072 % |
| rising agitated | 14.0 % | 118 | 27.0 | 37.0 | 2699 | 0.067 % |
| choppy calm | 11.3 % | 166 | 19.0 | 21.2 | 61 | 0.780 % |
| choppy agitated | 6.8 % | 108 | 19.0 | 19.5 | 81 | 0.781 % |
| falling calm | 22.7 % | 163 | 30.0 | 43.5 | 0 | - |
| falling agitated | 10.8 % | 105 | 31.0 | 32.0 | 0 | - |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 2116 | 0.127 % |
