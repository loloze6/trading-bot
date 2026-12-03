# Backtest of 064-01_falling-calm-stretch-keeps-falling_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/064-01_falling-calm-stretch-keeps-falling_1d.md`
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
| w8 | 39 | -0.04029 | -0.63 |
| w9 | 42 | 0.106953 | 69.123 |
| w10 | 2 | -0.031836 | -1.245 |
| w11 | 0 | None | 0.0 |
| w12 | 15 | -0.35808 | -35.033 |
| w13 | 4 | -0.098771 | -8.732 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 41 | -0.093896 | -9.403 |
| w20 | 8 | 0.109699 | 26.243 |
| w21 | 18 | 0.004122 | 16.012 |
| w22 | 3 | 0.008428 | -0.713 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.012313 | -4.685 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.230175 | -13.982 |
| w31 | 7 | 0.101742 | 21.271 |
| w32 | 13 | -0.08518 | -18.955 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | -0.173192 | -9.383 |
| w19 | 51 | -0.080464 | 3.244 |
| w20 | 5 | -0.02037 | 6.057 |
| w21 | 38 | -0.052418 | 14.878 |
| w22 | 6 | -0.136723 | -5.819 |
| w23 | 15 | 0.046397 | 3.897 |
| w24 | 15 | 0.037357 | -16.457 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.056771 | 9.018 |
| w27 | 19 | -0.026398 | -38.766 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.026448 | -3.878 |
| w30 | 18 | -0.014676 | 14.339 |
| w31 | 21 | 0.018491 | 8.217 |
| w32 | 34 | 0.129163 | 30.588 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 23 | -0.005819 | 8.18 |
| w13 | 2 | -0.106573 | -7.227 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | 0.003612 | 3.452 |
| w19 | 21 | -0.039594 | -6.866 |
| w20 | 0 | None | 0.0 |
| w21 | 34 | -0.071119 | -10.98 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.109219 | -14.253 |
| w24 | 8 | -0.135805 | -7.602 |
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
| w24 | 11 | 0.004694 | -11.232 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | -0.105579 | -4.004 |
| w31 | 29 | 0.009821 | 7.263 |
| w32 | 17 | 0.126073 | 0.937 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 24 | 0.033127 | -19.377 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.007796 | 1.06 |
| w27 | 30 | -0.081199 | -26.583 |
| w28 | 0 | None | 0.0 |
| w29 | 48 | -0.100016 | -9.049 |
| w30 | 9 | -0.017187 | 0.252 |
| w31 | 3 | -0.268866 | -1.832 |
| w32 | 37 | -0.079555 | -11.633 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 13 | -0.020613 | -37.777 |
| w22 | 0 | None | 0.0 |
| w23 | 26 | -0.114924 | -1.674 |
| w24 | 29 | 0.022171 | -14.936 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.043121 | -5.088 |
| w30 | 22 | -0.048091 | 3.716 |
| w31 | 30 | 0.00561 | 8.905 |
| w32 | 48 | 0.025491 | 10.13 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 27 | 0.048311 | -20.153 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.062801 | 9.945 |
| w27 | 27 | -0.049993 | -12.863 |
| w28 | 2 | -0.120992 | -8.248 |
| w29 | 28 | -0.121792 | -8.275 |
| w30 | 54 | -0.097078 | 6.916 |
| w31 | 41 | -0.03163 | -2.359 |
| w32 | 60 | 0.030907 | 5.732 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | -0.043858 | -4.089 |
| w14 | 5 | -0.058305 | -8.662 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 35 | 0.045828 | 20.211 |
| w21 | 0 | -0.069596 | 0.0 |
| w22 | 0 | -0.065435 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.048847 | -4.073 |
| w26 | 8 | -0.001233 | 2.824 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.066808 | -6.579 |
| w30 | 22 | -0.027256 | 3.755 |
| w31 | 4 | 0.344605 | 58.412 |
| w32 | 43 | 0.031169 | -0.863 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 21 | -0.085254 | -18.323 |
| w22 | 12 | -0.017372 | -0.002 |
| w23 | 47 | -0.051273 | 26.393 |
| w24 | 23 | 0.044738 | -15.057 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.030745 | 4.586 |
| w27 | 28 | 0.026141 | -22.115 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.083805 | -8.624 |
| w30 | 38 | -0.079684 | 4.649 |
| w31 | 35 | -0.089544 | -14.752 |
| w32 | 18 | -0.131233 | -18.262 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 6 | 0.022286 | -0.616 |
| w27 | 17 | -0.120805 | -21.563 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.115382 | -2.763 |
| w30 | 0 | None | 0.0 |
| w31 | 27 | 0.084511 | 17.865 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.119777 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 39 | -0.022328 | 17.887 |
| w9 | 36 | 0.003863 | 24.702 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 33 | 0.038729 | 12.313 |
| w13 | 2 | -0.097318 | -3.961 |
| w14 | 11 | -0.056878 | -13.581 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.066468 | -7.569 |
| w19 | 51 | -0.11868 | -8.681 |
| w20 | 13 | 0.020886 | 13.824 |
| w21 | 27 | -0.034614 | -10.213 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | -0.135634 | -20.046 |
| w25 | 11 | -0.040174 | -6.523 |
| w26 | 9 | 0.225208 | 12.847 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.070729 | -5.353 |
| w30 | 0 | None | 0.0 |
| w31 | 28 | 0.026743 | 12.061 |
| w32 | 44 | 0.090334 | 13.21 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.131636 | 20.169 |
| w20 | 32 | 0.079269 | 19.89 |
| w21 | 24 | -0.030926 | -5.077 |
| w22 | 2 | -0.028039 | -3.048 |
| w23 | 47 | -0.010712 | 39.904 |
| w24 | 18 | 0.035356 | -14.321 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.032691 | 11.604 |
| w27 | 12 | 0.009933 | -5.317 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.073915 | -4.203 |
| w30 | 1 | 0.500668 | 7.639 |
| w31 | 27 | 0.012244 | -1.449 |
| w32 | 22 | 0.009262 | 2.853 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 4039 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 20 | -2.713 % |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 4019 | 0.018 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 3973 | 0.003 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 66 | 0.084 % |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 20 | -2.713 % |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 3953 | 0.017 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 66 | 0.084 % |
