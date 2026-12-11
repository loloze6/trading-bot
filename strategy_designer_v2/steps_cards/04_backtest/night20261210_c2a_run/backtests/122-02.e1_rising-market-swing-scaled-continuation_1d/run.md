# Backtest of 122-02.e1_rising-market-swing-scaled-continuation_1d

- Plan: `../../../../03_test_plan/night20261210_c2a_run/plans/122-02.e1_rising-market-swing-scaled-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.083723 | 0.0 |
| w2 | 23 | 0.024481 | 1.594 |
| w3 | 0 | None | 0.0 |
| w4 | 9 | -0.038909 | -0.863 |
| w5 | 41 | -0.018973 | 41.482 |
| w6 | 29 | 0.099746 | 103.205 |
| w7 | 19 | -0.007642 | -1.12 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | 0.008412 | 10.786 |
| w11 | 31 | 0.076098 | 5.489 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.131041 | -7.601 |
| w14 | 4 | -0.067022 | -7.425 |
| w15 | 23 | 0.028468 | 3.125 |
| w16 | 45 | 0.00558 | 41.174 |
| w17 | 5 | 0.067565 | 11.516 |
| w18 | 3 | -0.111154 | -7.507 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.04041 | -0.233 |
| w22 | 30 | -0.083 | -10.098 |
| w23 | 4 | -0.093837 | -6.003 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | -0.06499 | -4.191 |
| w26 | 10 | 0.006167 | -3.796 |
| w27 | 10 | 0.074143 | 13.152 |
| w28 | 23 | -0.030139 | -15.124 |
| w29 | 11 | -0.117021 | -4.047 |
| w30 | 11 | -0.028946 | -6.47 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | -0.051484 | -2.939 |
| w16 | 38 | -0.011983 | 27.166 |
| w17 | 4 | -0.141215 | 1.428 |
| w18 | 20 | -0.139655 | -18.566 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.083361 | 24.842 |
| w25 | 32 | 0.117377 | 10.09 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.018649 | -1.195 |
| w28 | 13 | -0.014779 | -5.581 |
| w29 | 4 | -0.170471 | -7.399 |
| w30 | 7 | 0.002484 | -3.931 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 21 | -0.002046 | 23.122 |
| w7 | 10 | -0.007761 | -6.153 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | 0.07382 | 4.17 |
| w12 | 0 | None | 0.0 |
| w13 | 12 | -0.090557 | -8.799 |
| w14 | 32 | -0.016486 | 18.251 |
| w15 | 7 | -0.112816 | -23.504 |
| w16 | 39 | 0.03338 | 36.276 |
| w17 | 4 | -0.022525 | 1.325 |
| w18 | 10 | 0.046855 | 2.418 |
| w19 | 1 | -0.039669 | -0.752 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | -0.03842 | 0.0 |
| w26 | 6 | 0.09819 | 8.547 |
| w27 | 19 | -0.001674 | 28.521 |
| w28 | 6 | -0.078775 | -5.943 |
| w29 | 1 | -0.102835 | -4.965 |
| w30 | 45 | 0.028633 | 134.999 |
| w31 | 6 | -0.127227 | -10.721 |
| w32 | 20 | 0.037933 | 29.605 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.032943 | -1.786 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.173089 | -9.727 |
| w25 | 38 | -0.027016 | -15.03 |
| w26 | 0 | None | 0.0 |
| w27 | 48 | -0.045672 | 14.428 |
| w28 | 17 | -0.083716 | -10.703 |
| w29 | 19 | -0.083423 | -0.779 |
| w30 | 9 | 0.01794 | -6.014 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.071036 | -4.478 |
| w23 | 2 | 0.000242 | -0.426 |
| w24 | 19 | -0.151073 | 0.417 |
| w25 | 30 | 0.063534 | 0.851 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.077316 | -5.4 |
| w28 | 9 | -0.087531 | -9.481 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 12 | 0.052517 | 8.829 |
| w16 | 30 | 0.004851 | 270.824 |
| w17 | 26 | 0.038544 | 3.466 |
| w18 | 6 | -0.042066 | -9.672 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.000769 | 1.089 |
| w22 | 10 | -0.114461 | -7.087 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.037865 | 13.444 |
| w25 | 30 | 0.186186 | 81.605 |
| w26 | 14 | -0.098357 | -4.816 |
| w27 | 17 | 0.244247 | 62.205 |
| w28 | 12 | -0.018326 | -4.673 |
| w29 | 1 | -0.021525 | -0.124 |
| w30 | 14 | 0.149969 | 9.427 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 34 | -0.091968 | -13.942 |
| w12 | 0 | None | 0.0 |
| w13 | 13 | -0.044013 | -12.159 |
| w14 | 3 | -0.066845 | -8.447 |
| w15 | 11 | -0.066344 | -20.117 |
| w16 | 39 | 0.042049 | 66.509 |
| w17 | 6 | -0.007145 | 9.975 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.075646 | -4.454 |
| w23 | 10 | -0.146345 | -5.97 |
| w24 | 38 | 0.023571 | 20.576 |
| w25 | 27 | 0.17424 | 62.523 |
| w26 | 14 | -0.014879 | -7.567 |
| w27 | 9 | -0.009105 | -4.305 |
| w28 | 9 | -0.115447 | -8.583 |
| w29 | 30 | -0.150641 | -11.157 |
| w30 | 21 | -0.097496 | -16.24 |
| w31 | 6 | -0.077901 | -7.921 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 37 | 0.033619 | 50.341 |
| w7 | 19 | -0.049456 | 2.738 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 26 | -0.001436 | -1.757 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.073175 | -9.845 |
| w14 | 33 | -0.084336 | 18.499 |
| w15 | 42 | -0.102027 | 7.75 |
| w16 | 48 | 0.030079 | 55.964 |
| w17 | 10 | -0.086649 | -14.961 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.200911 | -14.996 |
| w23 | 5 | -0.072877 | -6.321 |
| w24 | 32 | -0.1744 | -9.264 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | -0.079373 | -6.041 |
| w27 | 9 | -0.044182 | -12.36 |
| w28 | 48 | -0.073918 | 15.821 |
| w29 | 25 | 0.103016 | 35.459 |
| w30 | 32 | -0.174162 | -12.25 |
| w31 | 3 | 0.219516 | 37.922 |
| w32 | 6 | 0.125601 | 27.704 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 15 | -0.031221 | -26.784 |
| w14 | 14 | 0.033595 | 26.656 |
| w15 | 29 | -0.018478 | -3.959 |
| w16 | 40 | 0.003558 | 40.174 |
| w17 | 5 | -0.080285 | -6.862 |
| w18 | 23 | -0.207669 | -16.74 |
| w19 | 3 | -0.097317 | -4.131 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.136599 | -0.882 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.171521 | -5.367 |
| w25 | 31 | 0.092681 | 0.059 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.14288 | -11.171 |
| w28 | 4 | -0.13158 | -11.892 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 45 | 0.0447 | 95.308 |
| w17 | 12 | -0.201991 | -14.301 |
| w18 | 24 | -0.172063 | -23.643 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | -0.04909 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.021958 | 5.859 |
| w23 | 46 | -0.065646 | -1.674 |
| w24 | 57 | -0.133512 | 15.757 |
| w25 | 35 | 0.108759 | 21.513 |
| w26 | 15 | -0.081708 | -14.749 |
| w27 | 49 | 0.089876 | 123.869 |
| w28 | 37 | -0.230235 | -16.168 |
| w29 | 54 | -0.056295 | 32.199 |
| w30 | 17 | -0.022954 | -18.47 |
| w31 | 12 | -0.014896 | 2.01 |
| w32 | 50 | 0.1016 | 11.549 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 32 | -0.020522 | -4.278 |
| w3 | 16 | 0.00257 | -2.42 |
| w4 | 22 | 0.257515 | 174.293 |
| w5 | 41 | 0.064607 | 73.705 |
| w6 | 39 | 0.01604 | 55.03 |
| w7 | 20 | 0.084072 | 6.524 |
| w8 | 2 | -0.097736 | -0.2 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.010719 | -2.907 |
| w11 | 32 | 0.130783 | 38.793 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.123459 | -12.788 |
| w14 | 34 | 0.162382 | 74.028 |
| w15 | 42 | -0.050421 | -6.19 |
| w16 | 50 | -0.029518 | 60.661 |
| w17 | 27 | -0.040418 | 9.881 |
| w18 | 36 | -0.083411 | -5.979 |
| w19 | 4 | -0.067777 | -11.111 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 31 | -0.072716 | -0.822 |
| w23 | 29 | -0.054423 | -10.44 |
| w24 | 14 | -0.01863 | 9.154 |
| w25 | 39 | 0.155143 | 62.605 |
| w26 | 14 | 0.129568 | 7.969 |
| w27 | 13 | -0.115001 | -7.558 |
| w28 | 10 | -0.120237 | -14.87 |
| w29 | 12 | 0.002847 | 11.382 |
| w30 | 12 | 0.030817 | -4.098 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 24 | -0.249469 | -20.077 |
| w23 | 4 | -0.045944 | -12.142 |
| w24 | 9 | -0.026524 | 0.833 |
| w25 | 32 | -0.070687 | -24.197 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.089112 | -16.315 |
| w28 | 16 | -0.098281 | -20.068 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.069578 | -15.452 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

31162 coin-days, 6993 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 74 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.1 % | 214 | 35.0 | 48.3 | 6912 | 0.190 % |
| choppy | 24.2 % | 300 | 22.0 | 25.1 | 81 | -0.125 % |
| falling | 42.6 % | 234 | 48.0 | 56.8 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 41 of 441 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 43.7 % | 226 | 60.5 | 60.2 | 2086 | 0.176 % |
| agitated | 31.5 % | 192 | 44.0 | 51.2 | 2872 | 0.179 % |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 2035 | 0.209 % |

**Regime**: false changes 81 of 794 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.7 % | 111 | 18.0 | 27.1 | 2055 | 0.177 % |
| rising agitated | 14.0 % | 118 | 27.0 | 37.0 | 2849 | 0.182 % |
| choppy calm | 11.3 % | 166 | 19.0 | 21.2 | 31 | 0.114 % |
| choppy agitated | 6.8 % | 108 | 19.0 | 19.5 | 23 | -0.174 % |
| falling calm | 22.7 % | 163 | 30.0 | 43.5 | 0 | - |
| falling agitated | 10.8 % | 105 | 31.0 | 32.0 | 0 | - |
| unknown | 24.8 % | 279 | 19.0 | 27.7 | 2035 | 0.209 % |
