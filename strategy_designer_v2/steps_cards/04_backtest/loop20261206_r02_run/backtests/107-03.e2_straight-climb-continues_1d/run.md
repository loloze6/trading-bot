# Backtest of 107-03.e2_straight-climb-continues_1d

- Plan: `../../../../03_test_plan/loop20261206_r02_run/plans/107-03.e2_straight-climb-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 21 | 0.035963 | 11.265 |
| w2 | 21 | 0.151555 | 87.402 |
| w3 | 43 | 0.05688 | 93.356 |
| w4 | 2 | -0.092796 | -22.881 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.050426 | -2.206 |
| w11 | 10 | 0.130468 | 32.305 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.111039 | -5.379 |
| w14 | 19 | 0.111796 | 39.619 |
| w15 | 38 | 0.018894 | 108.293 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 32 | -0.116276 | -15.395 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 39 | -0.147368 | -0.512 |
| w23 | 59 | 0.156932 | 10.798 |
| w24 | 15 | -0.049973 | 7.566 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | -0.091029 | -2.074 |
| w28 | 20 | 0.041819 | -0.162 |
| w29 | 31 | 0.034917 | 10.52 |
| w30 | 28 | -0.035378 | -5.843 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | -0.074135 | -1.735 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.214687 | 18.31 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.093732 | -3.48 |
| w30 | 13 | 0.077193 | -0.516 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 23 | -0.127738 | -11.066 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 20 | 0.091834 | 40.162 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.228888 | 3.94 |
| w19 | 4 | -0.125899 | -2.825 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.115751 | -2.943 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | 0.078037 | 82.589 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.135725 | 49.837 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | -0.105146 | -4.239 |
| w23 | 5 | 0.003707 | -5.845 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.024963 | -0.968 |
| w30 | 11 | 0.051326 | -1.137 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.03818 | 5.399 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.196678 | -2.318 |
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
| w17 | 4 | -0.052422 | -3.746 |
| w18 | 9 | -0.053026 | -4.107 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.026134 | -3.593 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.034056 | 1.929 |
| w25 | 1 | -0.157683 | -4.187 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.014882 | -0.267 |
| w30 | 25 | -0.038089 | -14.888 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.027949 | 0.0 |
| w2 | 0 | 0.106525 | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | 0.030865 | 4.74 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.142389 | -3.905 |
| w14 | 8 | -0.016062 | 1.523 |
| w15 | 1 | -0.164248 | -10.571 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.224631 | -14.534 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | 0.055466 | 6.645 |
| w22 | 39 | -0.066875 | -5.99 |
| w23 | 12 | -0.154578 | -18.822 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.103044 | -14.581 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.133674 | -10.52 |
| w30 | 21 | -0.115924 | -17.882 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 15 | -0.130305 | -9.447 |
| w25 | 3 | 0.198205 | 7.244 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.045209 | -0.929 |
| w30 | 19 | 0.058975 | -3.721 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.017375 | -9.266 |
| w24 | 2 | -0.102675 | 3.827 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.238309 | -9.808 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 3 | -0.01917 | -1.138 |
| w11 | 32 | -0.002382 | -4.414 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.005949 | 2.936 |
| w14 | 6 | -0.014693 | -5.507 |
| w15 | 3 | -0.380832 | -8.161 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 30 | -0.105021 | -7.942 |
| w23 | 0 | None | 0.0 |
| w24 | 23 | -0.047291 | -0.463 |
| w25 | 1 | -0.109819 | -10.334 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.028216 | 6.356 |
| w28 | 0 | None | 0.0 |
| w29 | 43 | -0.090381 | -6.828 |
| w30 | 32 | -0.019463 | -8.691 |
| w31 | 4 | -0.150986 | -12.215 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 6 | -0.116823 | -7.014 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 9 | -0.038937 | -1.866 |
| w15 | 24 | 0.180319 | 110.415 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.013189 | 0.95 |
| w18 | 19 | -0.217465 | -16.491 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.039666 | 0.0 |
| w22 | 0 | -0.050075 | 0.0 |
| w23 | 0 | 0.098227 | 0.0 |
| w24 | 22 | -0.182483 | -15.381 |
| w25 | 3 | -0.014673 | -2.047 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.024354 | -7.448 |
| w30 | 24 | -0.137845 | -15.477 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 11 | 0.139696 | 95.149 |
| w5 | 0 | None | 0.0 |
| w6 | 23 | 0.114151 | 72.99 |
| w7 | 11 | -0.014138 | 2.125 |
| w8 | 1 | -0.0329 | 0.212 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.007662 | -1.643 |
| w11 | 49 | 0.025951 | 13.131 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.090768 | -12.222 |
| w14 | 16 | 0.16124 | 78.631 |
| w15 | 6 | -0.052926 | -8.576 |
| w16 | 2 | 0.338488 | 45.399 |
| w17 | 0 | None | 0.0 |
| w18 | 53 | 0.158175 | 12.43 |
| w19 | 5 | -0.106928 | -14.208 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 34 | -0.073832 | 11.564 |
| w23 | 60 | -0.038266 | -17.177 |
| w24 | 13 | -0.056565 | 1.742 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.033999 | -1.984 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

29463 coin-days, 3124 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 433 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 200 | 35.0 | 47.5 | 3007 | 0.160 % |
| choppy | 22.0 % | 258 | 21.0 | 25.1 | 117 | 0.240 % |
| falling | 45.8 % | 217 | 60.0 | 62.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 33 of 432 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.3 % | 231 | 59.0 | 60.3 | 3027 | 0.160 % |
| agitated | 34.4 % | 191 | 45.0 | 53.0 | 0 | - |
| unknown | 18.4 % | 252 | 19.0 | 21.5 | 97 | 0.249 % |

**Regime**: false changes 71 of 766 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 115 | 18.0 | 27.6 | 2922 | 0.158 % |
| rising agitated | 15.7 % | 120 | 28.0 | 38.6 | 0 | - |
| choppy calm | 10.7 % | 150 | 19.0 | 21.0 | 105 | 0.215 % |
| choppy agitated | 6.9 % | 98 | 19.0 | 20.7 | 0 | - |
| falling calm | 25.8 % | 171 | 29.0 | 44.5 | 0 | - |
| falling agitated | 11.8 % | 102 | 32.0 | 34.0 | 0 | - |
| unknown | 18.4 % | 252 | 19.0 | 21.5 | 97 | 0.249 % |
