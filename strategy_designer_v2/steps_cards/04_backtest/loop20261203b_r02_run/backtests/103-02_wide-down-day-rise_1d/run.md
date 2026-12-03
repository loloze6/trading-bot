# Backtest of 103-02_wide-down-day-rise_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/103-02_wide-down-day-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 3 | 0.105527 | 4.855 |
| w15 | 18 | 0.167932 | 7.118 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | -0.04586 | -19.563 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.09489 | 33.264 |
| w23 | 5 | 0.366573 | 78.679 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.062279 | 0.976 |
| w27 | 2 | 0.102717 | 13.291 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.035051 | 6.54 |
| w30 | 12 | -0.017774 | 3.961 |
| w31 | 3 | 0.027464 | -20.663 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 15 | 0.161304 | 0.037 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | 0.050181 | -8.702 |
| w22 | 19 | 0.08485 | -4.431 |
| w23 | 5 | -0.036243 | -0.137 |
| w24 | 6 | 0.028456 | 8.315 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.016385 | -14.824 |
| w30 | 12 | 0.049934 | -22.084 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.172669 | -5.102 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.071769 | -0.637 |
| w16 | 2 | -0.0042 | 8.093 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | 0.063636 | 23.414 |
| w19 | 15 | -0.059026 | -21.371 |
| w20 | 1 | -0.030198 | -12.228 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.251915 | -8.122 |
| w25 | 4 | 0.015018 | -13.003 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.026685 | -7.882 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.075026 | 10.465 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.071219 | -8.764 |
| w30 | 5 | 0.06055 | -1.135 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.116288 | 12.254 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | 0.108352 | 35.642 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.004852 | 16.412 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.030952 | -16.312 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 14 | 0.08017 | 13.722 |
| w23 | 8 | -0.124294 | -15.563 |
| w24 | 13 | 0.137045 | 14.877 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.034556 | 24.014 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.129566 | -26.752 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.023312 | -6.878 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | 0.109589 | -7.56 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.018625 | 1.827 |
| w11 | 5 | -0.010652 | 6.832 |
| w12 | 7 | -0.14208 | -14.977 |
| w13 | 4 | 0.023231 | 3.941 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | -0.12712 | -17.242 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.055917 | -3.268 |
| w24 | 5 | 0.108433 | 3.266 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.093317 | 3.882 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.006546 | -2.188 |
| w24 | 7 | 0.039646 | -0.326 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.057208 | 28.939 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.027284 | -6.981 |
| w30 | 5 | 0.040757 | -14.264 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.043408 | 3.246 |
| w14 | 5 | 0.162283 | 5.232 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.068873 | 3.566 |
| w18 | 23 | -0.049137 | 3.813 |
| w19 | 4 | 0.027359 | -3.918 |
| w21 | 0 | -0.261853 | 0.0 |
| w22 | 0 | 0.131024 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.017347 | 0.146 |
| w25 | 9 | 0.117698 | 11.493 |
| w26 | 1 | 0.013473 | 5.736 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.010371 | -4.548 |
| w30 | 6 | 0.058822 | -0.021 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.012858 | -5.344 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 7 | -0.085075 | -23.53 |
| w13 | 10 | 0.054545 | 1.087 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | 0.044943 | -0.183 |
| w19 | 8 | -0.116801 | -21.846 |
| w20 | 0 | 0.064869 | 0.0 |
| w21 | 4 | 0.023171 | 3.347 |
| w22 | 20 | 0.045657 | 26.638 |
| w23 | 19 | 0.071855 | -22.549 |
| w24 | 10 | 0.029024 | 13.373 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.076079 | 30.526 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.205023 | -3.212 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | 0.049103 | -35.025 |
| w22 | 4 | -0.10757 | -1.131 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.133341 | 13.693 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.191089 | 45.19 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.015513 | -12.024 |
| w30 | 8 | 0.067219 | -7.771 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.0811 | -28.456 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 9 | 0.115675 | -23.849 |
| w24 | 14 | 0.04078 | -6.106 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.203446 | 29.766 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.048893 | -5.694 |
| w30 | 4 | -0.300739 | -3.966 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.133267 | -17.044 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 1835 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 59 | 0.193 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 1708 | 0.044 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 68 | -0.219 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 1788 | 0.038 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 47 | 0.062 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 59 | 0.193 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 1664 | 0.048 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 65 | -0.347 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 47 | 0.062 % |
