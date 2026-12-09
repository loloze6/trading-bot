# Backtest of 114-01.b1.e2.e2_agitated-jumpy-rise-continues_1d

- Plan: `../../../../03_test_plan/night20261208_r02_run/plans/114-01.b1.e2.e2_agitated-jumpy-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | -0.007937 | 2.795 |
| w2 | 3 | -0.074629 | -6.255 |
| w3 | 4 | 0.067305 | 4.452 |
| w4 | 13 | -0.012937 | 8.687 |
| w5 | 11 | 0.031988 | 111.536 |
| w6 | 13 | 0.034483 | 94.12 |
| w7 | 12 | -0.084519 | -12.041 |
| w8 | 4 | 0.083117 | -5.654 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.070901 | -5.224 |
| w11 | 5 | -0.167541 | -1.506 |
| w12 | 3 | 0.03417 | -12.18 |
| w13 | 6 | 0.024638 | 7.763 |
| w14 | 8 | -0.020114 | 2.54 |
| w15 | 0 | None | 0.0 |
| w16 | 13 | -0.159322 | 6.19 |
| w17 | 8 | 0.125397 | 4.548 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | 0.097701 | -2.721 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.086603 | 33.064 |
| w26 | 11 | -0.023159 | -7.245 |
| w27 | 15 | -0.090592 | 35.546 |
| w28 | 6 | -0.043325 | 8.391 |
| w29 | 4 | 0.092795 | 12.885 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | 0.007178 | 3.621 |
| w32 | 1 | 0.048427 | 1.355 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 11 | -0.121526 | -9.758 |
| w16 | 8 | -0.205472 | -6.325 |
| w17 | 14 | 0.019919 | 5.856 |
| w18 | 2 | -0.134772 | -1.9 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | 0.089278 | 5.347 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.050522 | -0.648 |
| w25 | 13 | 0.074977 | 6.037 |
| w26 | 2 | 0.012243 | -1.09 |
| w27 | 4 | -0.111784 | -9.437 |
| w28 | 8 | -0.227305 | -16.905 |
| w29 | 5 | 0.011215 | 1.611 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.072609 | 2.254 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | 0.081982 | -6.116 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.073845 | -5.784 |
| w11 | 1 | -0.057412 | -7.085 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.028892 | 1.127 |
| w14 | 5 | -0.137115 | -3.204 |
| w15 | 6 | -0.183277 | 1.911 |
| w16 | 12 | 0.045236 | 59.347 |
| w17 | 9 | 0.009411 | 0.577 |
| w18 | 2 | 0.005123 | -8.401 |
| w19 | 2 | -0.004387 | 2.703 |
| w20 | 8 | 0.042475 | -13.492 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.198245 | -43.273 |
| w26 | 22 | -0.013894 | 21.922 |
| w27 | 5 | 0.005123 | 0.722 |
| w28 | 12 | -0.215226 | -0.299 |
| w29 | 8 | -0.056308 | -17.933 |
| w30 | 24 | -0.048222 | 23.459 |
| w31 | 16 | -0.02028 | -8.444 |
| w32 | 9 | 0.079684 | 30.634 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 17 | 0.023404 | -11.688 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.047477 | 0.898 |
| w26 | 13 | -0.09238 | 1.297 |
| w27 | 24 | 0.020613 | 57.494 |
| w28 | 5 | -0.055833 | -6.911 |
| w29 | 6 | 0.077673 | 29.424 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.080516 | 24.419 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.052455 | -1.823 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | 0.172232 | 22.366 |
| w26 | 4 | -0.086589 | -15.81 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.090559 | -26.762 |
| w29 | 2 | -0.10114 | 1.543 |
| w30 | 6 | -0.175011 | -21.45 |
| w31 | 8 | -0.044481 | -20.516 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | 0.034151 | 0.318 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.056841 | 5.28 |
| w21 | 7 | -0.099126 | -1.131 |
| w22 | 3 | 0.045818 | 8.649 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.01068 | 49.342 |
| w26 | 13 | -0.176084 | -26.536 |
| w27 | 8 | -0.135634 | 8.134 |
| w28 | 2 | -0.066823 | -9.19 |
| w29 | 3 | -0.141505 | 2.138 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 11 | 0.083274 | 10.31 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.12466 | -12.771 |
| w26 | 12 | -0.089869 | -10.368 |
| w27 | 10 | -0.101326 | -6.13 |
| w28 | 15 | 0.047785 | 8.196 |
| w29 | 7 | -0.002262 | -1.63 |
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
| w13 | 7 | -0.07778 | -2.106 |
| w14 | 9 | -0.101857 | 3.062 |
| w15 | 10 | -0.03653 | -0.631 |
| w16 | 10 | -0.078884 | 57.478 |
| w17 | 11 | -0.001038 | 5.312 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.006773 | 1.13 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | 0.094169 | 9.892 |
| w26 | 13 | -0.046125 | -0.293 |
| w27 | 12 | -0.133751 | 3.35 |
| w28 | 10 | -0.192621 | -19.212 |
| w29 | 11 | 0.097915 | 21.524 |
| w30 | 7 | -0.118611 | 12.811 |
| w31 | 13 | 0.072973 | 15.379 |
| w32 | 3 | -0.116315 | 1.023 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | 0.095387 | 5.557 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.135392 | -10.896 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.002833 | 6.207 |
| w25 | 11 | 0.136082 | 45.342 |
| w26 | 9 | -0.003782 | -13.655 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.061067 | -5.125 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.008798 | 2.222 |
| w14 | 6 | -0.164473 | -8.231 |
| w15 | 2 | -0.030622 | -17.154 |
| w16 | 14 | 0.003583 | 55.563 |
| w17 | 3 | -0.161504 | -6.602 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.00382 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.063806 | 0.0 |
| w24 | 1 | -0.10723 | -6.031 |
| w25 | 1 | -0.068592 | -7.438 |
| w26 | 3 | -0.065977 | -5.406 |
| w27 | 13 | -0.20937 | -10.228 |
| w28 | 9 | -0.167636 | -14.882 |
| w29 | 6 | -0.05337 | 2.116 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.08303 | -11.026 |
| w32 | 2 | 0.034378 | 5.028 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | -0.099935 | -11.733 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.005521 | 1.922 |
| w23 | 7 | 0.013229 | 10.595 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.023001 | -0.595 |
| w26 | 10 | -0.136889 | -11.333 |
| w27 | 13 | 0.035639 | 47.571 |
| w28 | 15 | -0.058321 | -5.928 |
| w29 | 8 | 0.061243 | 19.516 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 10 | 0.193075 | 260.473 |
| w5 | 14 | -0.040011 | 43.097 |
| w6 | 7 | -0.202564 | -24.342 |
| w7 | 11 | -0.032737 | -12.073 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 12 | -0.161506 | 28.383 |
| w11 | 2 | -0.168574 | -14.355 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.047149 | -0.766 |
| w14 | 9 | -0.152282 | -6.874 |
| w15 | 19 | 0.105162 | 69.629 |
| w16 | 19 | -0.098701 | 26.752 |
| w17 | 10 | 9.5e-05 | 6.198 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.050531 | 1.153 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.006701 | -2.705 |
| w24 | 2 | -0.2156 | -0.546 |
| w25 | 2 | -0.046447 | -7.858 |
| w26 | 5 | -0.0714 | -3.524 |
| w27 | 16 | -0.207063 | -15.866 |
| w28 | 11 | -0.108433 | -14.361 |
| w29 | 7 | -0.034124 | -0.786 |
| w30 | 2 | 0.021672 | -0.988 |
| w31 | 2 | 0.051742 | -4.551 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

28858 coin-days, 7007 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 77 of 451 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.8 % | 201 | 34.0 | 47.1 | 3817 | 0.071 % |
| choppy | 24.3 % | 278 | 22.0 | 25.2 | 1357 | 0.216 % |
| falling | 42.9 % | 209 | 48.0 | 59.2 | 1833 | 0.112 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 37 of 422 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.8 % | 230 | 63.5 | 61.2 | 0 | - |
| agitated | 33.3 % | 182 | 44.0 | 52.8 | 6419 | 0.117 % |
| unknown | 17.9 % | 247 | 19.0 | 20.9 | 588 | 0.035 % |

**Regime**: false changes 89 of 783 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.1 % | 113 | 20.0 | 28.4 | 0 | - |
| rising agitated | 16.0 % | 122 | 27.0 | 37.9 | 3613 | 0.074 % |
| choppy calm | 12.1 % | 164 | 19.0 | 21.2 | 0 | - |
| choppy agitated | 7.5 % | 111 | 19.0 | 19.6 | 1235 | 0.243 % |
| falling calm | 25.6 % | 172 | 28.0 | 42.9 | 0 | - |
| falling agitated | 9.8 % | 91 | 26.0 | 30.9 | 1571 | 0.116 % |
| unknown | 17.9 % | 247 | 19.0 | 20.9 | 588 | 0.035 % |
