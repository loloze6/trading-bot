# Backtest of 103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 9 | -0.00407 | -1.381 |
| w15 | 23 | 0.135571 | -4.776 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | -0.162028 | -39.262 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | 0.054369 | 24.579 |
| w23 | 6 | 0.228986 | 64.211 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.002228 | 0.578 |
| w27 | 5 | 0.016409 | 13.995 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.023369 | 7.407 |
| w30 | 20 | -0.128753 | 8.989 |
| w31 | 3 | 0.006666 | -11.925 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 18 | 0.053406 | -9.128 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | 0.105562 | -22.477 |
| w22 | 20 | 0.068839 | 19.167 |
| w23 | 6 | 0.00885 | -2.053 |
| w24 | 7 | 0.007375 | 6.661 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.002898 | -20.644 |
| w30 | 6 | 0.053067 | -20.402 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.188056 | -14.18 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.100793 | -1.978 |
| w16 | 5 | 0.010351 | 27.323 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | 0.036955 | 25.595 |
| w19 | 22 | -0.100582 | -30.868 |
| w20 | 5 | -0.062384 | -11.593 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.17373 | -11.67 |
| w25 | 5 | 0.134262 | -10.777 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.02738 | -9.237 |
| w30 | 2 | -0.005985 | 1.107 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.059426 | 7.112 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.099567 | -5.787 |
| w30 | 7 | 0.015606 | -10.096 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.070263 | 20.077 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | 0.077389 | 31.608 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.033886 | 7.632 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.026457 | -18.194 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.620212 | 55.497 |
| w22 | 19 | 0.036554 | 1.048 |
| w23 | 12 | -0.1856 | -25.756 |
| w24 | 11 | -0.041377 | -6.579 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.133714 | 17.155 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.087165 | -13.22 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.030164 | -9.58 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 13 | 0.120756 | 0.801 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.100098 | -3.348 |
| w11 | 6 | -0.002714 | 4.885 |
| w12 | 9 | -0.087357 | -18.442 |
| w13 | 9 | 0.086214 | 38.802 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 17 | -0.126247 | -19.514 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.000318 | -12.556 |
| w24 | 9 | -0.070366 | -7.606 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.157787 | 14.677 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | -0.036391 | -1.99 |
| w24 | 10 | 0.014063 | 8.991 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.037129 | 10.916 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.036135 | -14.725 |
| w30 | 10 | 0.005626 | -17.317 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.080882 | 2.214 |
| w14 | 12 | 0.282326 | 54.93 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.098964 | 4.608 |
| w18 | 31 | -0.008639 | 5.476 |
| w19 | 4 | 0.032931 | -3.557 |
| w21 | 0 | -0.239713 | 0.0 |
| w22 | 0 | -0.082434 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.06045 | 3.522 |
| w25 | 12 | 0.020453 | 4.958 |
| w26 | 2 | 0.018934 | 4.133 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.19115 | 39.838 |
| w30 | 8 | 0.055799 | -9.123 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.043523 | -6.642 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 10 | -0.126275 | -13.729 |
| w13 | 9 | -0.016901 | 0.346 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 15 | -0.052604 | -18.643 |
| w19 | 10 | -0.116773 | -40.051 |
| w20 | 0 | 0.064869 | 0.0 |
| w21 | 4 | 0.022573 | 3.235 |
| w22 | 24 | 0.093611 | 27.03 |
| w23 | 23 | 0.020179 | -27.264 |
| w24 | 12 | 0.007714 | 7.752 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 28 | 0.177769 | 42.878 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.131212 | -24.193 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.129016 | -27.278 |
| w22 | 4 | -0.109063 | -0.684 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.010507 | 20.94 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.140171 | 42.814 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.048349 | 1.825 |
| w30 | 11 | 0.10681 | -9.972 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | -0.024135 | -30.267 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 12 | 0.101693 | -32.964 |
| w24 | 18 | -0.078941 | -5.187 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.074992 | 59.023 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.250154 | 35.88 |
| w30 | 4 | -0.339449 | -5.943 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.201071 | 38.524 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 2315 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 83 | -0.091 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 2161 | 0.089 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 71 | -0.214 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 2252 | 0.067 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 63 | 0.305 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 82 | -0.085 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 2102 | 0.085 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 68 | -0.303 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 63 | 0.305 % |
