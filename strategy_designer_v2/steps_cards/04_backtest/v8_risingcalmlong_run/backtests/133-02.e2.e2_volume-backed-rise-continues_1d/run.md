# Backtest of 133-02.e2.e2_volume-backed-rise-continues_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/133-02.e2.e2_volume-backed-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 6 | -0.139663 | -5.132 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.025954 | -0.471 |
| w15 | 12 | 0.225917 | 109.627 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.030117 | 1.742 |
| w18 | 9 | -0.181684 | -7.808 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.104655 | 0.0 |
| w22 | 0 | 0.004099 | 0.0 |
| w23 | 0 | 0.026606 | 0.0 |
| w24 | 10 | -0.203907 | -7.858 |
| w25 | 1 | -0.104113 | -3.731 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.15462 | -8.646 |
| w30 | 12 | 0.0008 | -4.813 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | -0.146564 | -0.756 |
| w16 | 3 | -0.0017 | 8.382 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.010283 | 16.547 |
| w19 | 6 | -0.045816 | -2.918 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.155754 | -3.164 |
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

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 17 | -0.030523 | -4.699 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 17 | 0.093125 | 33.078 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.225662 | 0.463 |
| w19 | 2 | -0.084294 | -2.163 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.119055 | -1.561 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | 0.101737 | 90.06 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.106467 | 38.763 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.150794 | -10.163 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.013695 | 0.082 |
| w30 | 1 | -0.118635 | -3.827 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.063823 | 4.524 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.180037 | -2.754 |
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
| w17 | 6 | -0.035915 | -3.691 |
| w18 | 5 | -0.165064 | -4.581 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.048008 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.023087 | 5.83 |
| w25 | 1 | -0.1185 | -6.916 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.005055 | -0.377 |
| w30 | 12 | -0.074887 | -4.732 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 9 | 0.195324 | 135.263 |
| w5 | 0 | None | 0.0 |
| w6 | 19 | 0.124065 | 54.994 |
| w7 | 8 | -0.038946 | 1.762 |
| w8 | 0 | -0.026397 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.103098 | -3.248 |
| w11 | 24 | 0.051886 | 12.625 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.125725 | -9.798 |
| w14 | 17 | 0.205398 | 68.516 |
| w15 | 4 | -0.005586 | -5.28 |
| w16 | 4 | 0.347095 | 50.502 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | 0.071145 | 5.051 |
| w19 | 1 | -0.01751 | -3.508 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.080572 | 6.461 |
| w23 | 27 | -0.054069 | -7.406 |
| w24 | 7 | -0.068839 | 0.538 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.076971 | -1.242 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 18 | 0.014457 | 3.666 |
| w2 | 19 | 0.067875 | 32.435 |
| w3 | 41 | 0.049202 | 70.405 |
| w4 | 7 | -0.185561 | -24.011 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.005673 | -3.188 |
| w11 | 11 | 0.124552 | 32.166 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.087647 | -3.97 |
| w14 | 22 | 0.055856 | 16.899 |
| w15 | 30 | 0.063241 | 66.922 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.108902 | -5.918 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 32 | -0.083364 | 1.172 |
| w23 | 23 | -0.010776 | -8.201 |
| w24 | 16 | -0.05322 | 8.216 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | -0.043828 | 4.189 |
| w28 | 5 | 0.089022 | 3.161 |
| w29 | 17 | -0.015772 | -2.915 |
| w30 | 21 | -0.078067 | -8.62 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 3 | -0.056168 | -2.448 |
| w11 | 18 | 0.028229 | -2.394 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.00914 | 2.391 |
| w14 | 1 | -0.042175 | -2.926 |
| w15 | 0 | -0.181294 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.151936 | -12.542 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.195344 | -6.752 |
| w25 | 1 | -0.119677 | -7.375 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.025575 | 5.183 |
| w28 | 0 | None | 0.0 |
| w29 | 27 | -0.078985 | -3.753 |
| w30 | 19 | -0.133068 | -17.058 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 2 | 0.057071 | 0.005 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.049951 | 2.015 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.029779 | -1.963 |
| w30 | 11 | 0.020794 | 2.227 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 14 | -0.036997 | -0.625 |
| w25 | 3 | 0.184824 | 3.228 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.043835 | -1.533 |
| w30 | 2 | -0.061709 | -0.311 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | -0.114348 | -0.727 |
| w23 | 25 | -0.009247 | -1.999 |
| w24 | 24 | 0.213257 | 174.188 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.052483 | -4.375 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.083518 | -3.161 |
| w30 | 3 | -0.124554 | -3.48 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.109583 | -14.06 |


## The regime (common/regime.md, A regime's measures)

26908 coin-days, 2434 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 398 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 185 | 35.0 | 48.2 | 2405 | 0.260 % |
| choppy | 21.8 % | 240 | 20.0 | 24.5 | 29 | 0.105 % |
| falling | 45.0 % | 194 | 63.0 | 62.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 399 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.6 % | 206 | 57.0 | 60.9 | 2367 | 0.251 % |
| agitated | 34.3 % | 179 | 45.0 | 51.6 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 67 | 0.511 % |

**Regime**: false changes 66 of 705 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.9 % | 109 | 20.0 | 29.4 | 2343 | 0.253 % |
| rising agitated | 15.2 % | 107 | 28.0 | 38.3 | 0 | - |
| choppy calm | 10.7 % | 136 | 19.0 | 21.2 | 24 | -0.013 % |
| choppy agitated | 6.7 % | 92 | 19.0 | 19.5 | 0 | - |
| falling calm | 24.0 % | 149 | 28.0 | 43.3 | 0 | - |
| falling agitated | 12.4 % | 98 | 31.0 | 34.2 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 67 | 0.511 % |
