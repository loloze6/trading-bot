# Backtest of 103-01.g1.b2_range-multiple-three-day-lift_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/103-01.g1.b2_range-multiple-three-day-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 12 | -0.00407 | 2.099 |
| w15 | 24 | 0.135571 | 24.16 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | -0.162028 | -30.022 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 24 | 0.054369 | 20.996 |
| w23 | 7 | 0.228986 | 56.591 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | 0.002228 | -6.844 |
| w27 | 9 | 0.016409 | 2.905 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.023369 | 4.746 |
| w30 | 21 | -0.128753 | 3.718 |
| w31 | 6 | 0.006666 | -19.357 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 24 | 0.053406 | -7.526 |
| w20 | 0 | None | 0.0 |
| w21 | 21 | 0.105562 | 2.128 |
| w22 | 37 | 0.068839 | 28.642 |
| w23 | 6 | 0.00885 | -0.877 |
| w24 | 14 | 0.007375 | 11.287 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.002898 | -5.605 |
| w30 | 12 | 0.053067 | -25.099 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.188056 | -10.236 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.100793 | -4.156 |
| w16 | 7 | 0.010351 | 21.645 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | 0.036955 | 10.024 |
| w19 | 29 | -0.100582 | -18.041 |
| w20 | 5 | -0.062384 | -4.39 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | 0.17373 | 4.712 |
| w25 | 5 | 0.134262 | -0.856 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.02738 | 1.195 |
| w30 | 2 | -0.005985 | 1.323 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.059426 | 1.239 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.099567 | -8.653 |
| w30 | 7 | 0.015606 | -3.464 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | 0.070263 | 21.161 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.077389 | 24.036 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | -0.033886 | -0.693 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | -0.026457 | -13.558 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.620212 | 54.371 |
| w22 | 21 | 0.036554 | 18.427 |
| w23 | 13 | -0.1856 | -26.283 |
| w24 | 17 | -0.041377 | -2.072 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.133714 | 20.299 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.087165 | 0.239 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.030164 | -5.131 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 16 | 0.120756 | 15.267 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.100098 | -2.168 |
| w11 | 7 | -0.002714 | -0.925 |
| w12 | 10 | -0.087357 | -17.207 |
| w13 | 13 | 0.086214 | 36.186 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 21 | -0.126247 | -19.082 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.000318 | -7.603 |
| w24 | 11 | -0.070366 | -5.491 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.157787 | 14.239 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.036391 | -2.924 |
| w24 | 11 | 0.014063 | 14.888 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.037129 | 0.512 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.036135 | -4.87 |
| w30 | 14 | 0.005626 | -13.674 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | 0.080882 | 5.887 |
| w14 | 11 | 0.282326 | 54.267 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.098964 | 4.934 |
| w18 | 35 | -0.008639 | 10.763 |
| w19 | 4 | 0.032931 | -3.307 |
| w21 | 0 | -0.239713 | 0.0 |
| w22 | 0 | -0.082434 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.06045 | 7.233 |
| w25 | 12 | 0.020453 | -4.443 |
| w26 | 3 | 0.018934 | -0.375 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.19115 | 30.425 |
| w30 | 9 | 0.055799 | 1.142 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.043523 | -1.778 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 9 | -0.126275 | -7.738 |
| w13 | 10 | -0.016901 | 8.559 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | -0.052604 | -24.257 |
| w19 | 13 | -0.116773 | -26.655 |
| w20 | 0 | 0.064869 | 0.0 |
| w21 | 4 | 0.022573 | 2.097 |
| w22 | 32 | 0.093611 | 23.337 |
| w23 | 32 | 0.020179 | -14.384 |
| w24 | 14 | 0.007714 | -1.069 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 29 | 0.177769 | 30.464 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.131212 | -13.776 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.129016 | -27.278 |
| w22 | 4 | -0.109063 | -3.277 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.010507 | 19.762 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.140171 | 36.496 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.048349 | 6.534 |
| w30 | 12 | 0.10681 | -4.715 |
| w31 | 0 | None | 0.0 |
| w32 | 19 | -0.024135 | -18.167 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 15 | 0.101693 | -10.726 |
| w24 | 21 | -0.078941 | -1.981 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.074992 | 32.285 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.250154 | 40.921 |
| w30 | 2 | -0.339449 | 2.897 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.201071 | 35.753 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 1815 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 31 | 0.350 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 1759 | 0.215 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 25 | -0.719 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 1794 | 0.187 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 21 | 1.718 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 31 | 0.350 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 1738 | 0.197 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 25 | -0.719 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 21 | 1.718 % |
