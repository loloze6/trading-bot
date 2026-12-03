# Backtest of 081-03_falling-calm-depth-times-high-close-fade_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/081-03_falling-calm-depth-times-high-close-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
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
| w7 | 0 | None | 0.0 |
| w8 | 21 | -0.021562 | -4.004 |
| w9 | 30 | -0.007356 | 12.765 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 12 | -0.039189 | -3.425 |
| w13 | 5 | -0.017064 | -5.179 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 29 | -0.10163 | -15.089 |
| w20 | 2 | 0.058128 | 7.078 |
| w21 | 15 | -0.034622 | -3.6 |
| w22 | 4 | 0.02162 | -1.729 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | 0.117394 | 3.952 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.14325 | -13.758 |
| w31 | 2 | 0.102669 | 1.778 |
| w32 | 15 | -0.06021 | -10.763 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 9 | -0.092439 | -9.061 |
| w19 | 41 | -0.123175 | -16.357 |
| w20 | 2 | 0.022667 | 1.572 |
| w21 | 31 | -0.006214 | 9.073 |
| w22 | 10 | -0.154834 | -17.847 |
| w23 | 8 | -0.023304 | -1.42 |
| w24 | 14 | 0.042399 | -12.65 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.049573 | 6.514 |
| w27 | 6 | 0.020412 | -3.098 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.152079 | -28.698 |
| w30 | 7 | 0.035506 | 14.508 |
| w31 | 14 | 0.036399 | 2.687 |
| w32 | 27 | -0.134078 | -25.688 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 23 | -0.100251 | -10.306 |
| w13 | 8 | -0.102804 | -21.567 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.054781 | -9.284 |
| w19 | 17 | -0.065218 | -13.644 |
| w20 | 0 | None | 0.0 |
| w21 | 19 | -0.029659 | -9.921 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.30492 | -20.85 |
| w24 | 14 | -0.007959 | -11.792 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | 0.018784 | -12.628 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | 0.005322 | 7.33 |
| w31 | 21 | 0.034498 | 6.258 |
| w32 | 17 | -0.0859 | -17.906 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 19 | 0.067443 | -15.612 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.086671 | 10.392 |
| w27 | 18 | 0.008881 | -5.25 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.140057 | -24.695 |
| w30 | 11 | 0.101327 | 33.381 |
| w31 | 4 | 0.059082 | 4.092 |
| w32 | 19 | 0.011917 | -1.71 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | 0.009906 | -2.568 |
| w22 | 3 | -0.030526 | -4.204 |
| w23 | 26 | -0.040422 | -5.218 |
| w24 | 17 | 0.04245 | -11.907 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.262994 | -38.382 |
| w30 | 13 | 0.048599 | 11.984 |
| w31 | 38 | -0.088813 | -17.457 |
| w32 | 28 | -0.095067 | -18.476 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 23 | 0.071888 | -13.366 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.036038 | 4.269 |
| w27 | 12 | -0.073772 | -11.503 |
| w28 | 1 | 0.070087 | 2.457 |
| w29 | 5 | -0.095238 | -7.133 |
| w30 | 28 | 0.036771 | 18.079 |
| w31 | 32 | 0.006095 | 2.319 |
| w32 | 27 | -0.043694 | -19.196 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.039598 | 3.69 |
| w14 | 8 | -0.026296 | -8.558 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 24 | -0.129474 | -19.877 |
| w21 | 0 | -0.016263 | 0.0 |
| w22 | 0 | -0.022284 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.106403 | -21.14 |
| w26 | 7 | -0.090664 | -14.925 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.168777 | -20.047 |
| w30 | 8 | -0.020247 | -1.865 |
| w31 | 3 | 0.086525 | 7.215 |
| w32 | 27 | -0.139078 | -40.192 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | 0.025583 | 3.522 |
| w22 | 18 | 0.073207 | 3.637 |
| w23 | 44 | -0.033078 | -1.042 |
| w24 | 22 | 0.045648 | -13.939 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.10186 | 9.124 |
| w27 | 20 | 0.03334 | -13.302 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.131819 | -28.761 |
| w30 | 18 | 0.03166 | 13.098 |
| w31 | 34 | -0.047418 | -15.522 |
| w32 | 10 | -0.007898 | -8.204 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 1 | 0.139031 | 4.905 |
| w27 | 2 | 0.167744 | 6.849 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.133197 | -9.381 |
| w30 | 0 | None | 0.0 |
| w31 | 26 | 0.003962 | -2.717 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.04606 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | -0.080036 | -4.693 |
| w8 | 32 | 0.063941 | 24.34 |
| w9 | 37 | -0.044673 | -3.352 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 38 | 0.029181 | 7.49 |
| w13 | 6 | 0.032116 | 3.089 |
| w14 | 6 | 0.048527 | 2.471 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.005385 | -0.166 |
| w19 | 36 | -0.094062 | -10.933 |
| w20 | 7 | 0.164601 | 22.473 |
| w21 | 15 | 0.005564 | -6.351 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.148306 | -1.597 |
| w25 | 6 | -0.027541 | -9.1 |
| w26 | 12 | 0.08642 | 10.767 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.112026 | -15.244 |
| w30 | 0 | None | 0.0 |
| w31 | 28 | -0.069615 | -4.188 |
| w32 | 29 | -0.040587 | -9.713 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 7 | 0.067022 | 7.649 |
| w20 | 26 | 0.020772 | 5.328 |
| w21 | 15 | -0.030966 | -7.117 |
| w22 | 6 | -0.105011 | -12.709 |
| w23 | 34 | -0.055526 | -5.113 |
| w24 | 21 | 0.026123 | -18.811 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.090881 | 21.404 |
| w27 | 8 | -0.017554 | -10.312 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.165866 | -26.76 |
| w30 | 0 | None | 0.0 |
| w31 | 30 | -0.045387 | -18.157 |
| w32 | 20 | -0.039161 | -12.526 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 2216 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 0 | - |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 2216 | -0.186 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 2216 | -0.186 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 0 | - |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 0 | - |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 2216 | -0.186 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 0 | - |
