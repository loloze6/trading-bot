# Backtest of 103-02.g1.d2_calm-chop-wide-down-day-lift_1d

- Plan: `../../../../03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d2_calm-chop-wide-down-day-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 6 | 0.104644 | 5.729 |
| w15 | 21 | 0.16676 | 20.079 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | -0.043347 | -12.109 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.08911 | 17.396 |
| w23 | 5 | 0.366609 | 45.877 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | -0.060329 | -9.529 |
| w27 | 5 | 0.103512 | 1.099 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.035051 | 3.263 |
| w30 | 12 | -0.020685 | 5.871 |
| w31 | 4 | 0.029472 | -6.861 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 18 | 0.165326 | -2.741 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | 0.056479 | 11.064 |
| w22 | 25 | 0.087351 | 3.045 |
| w23 | 5 | -0.036028 | 0.676 |
| w24 | 10 | 0.026516 | 9.429 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.018992 | 5.242 |
| w30 | 11 | 0.046811 | -28.848 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.169702 | -2.266 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.0757 | -3.663 |
| w16 | 2 | -0.0042 | 3.818 |
| w17 | 0 | None | 0.0 |
| w18 | 15 | 0.059681 | 6.651 |
| w19 | 15 | -0.066231 | -20.16 |
| w20 | 1 | -0.0303 | -3.931 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.248539 | 12.648 |
| w25 | 4 | 0.019679 | -2.37 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.036581 | -5.916 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.069171 | -1.136 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.071277 | 8.313 |
| w30 | 6 | 0.050612 | 1.6 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.121191 | 8.49 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | 0.107871 | 22.015 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.00639 | 6.485 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.028735 | -15.273 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.08139 | 16.945 |
| w23 | 9 | -0.133347 | -15.465 |
| w24 | 13 | 0.133396 | 17.836 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.034706 | 18.542 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.130824 | -5.148 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.026714 | -2.128 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | 0.12036 | 4.776 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.01666 | 3.242 |
| w11 | 5 | -0.011154 | -0.037 |
| w12 | 8 | -0.147352 | -17.419 |
| w13 | 6 | 0.022781 | 12.395 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 18 | -0.136178 | -17.468 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.056933 | 2.217 |
| w24 | 3 | 0.106695 | 8.865 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.093016 | 1.755 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.005161 | -2.917 |
| w24 | 7 | 0.039435 | 5.248 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.062214 | 10.198 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.031833 | 7.788 |
| w30 | 13 | 0.033867 | -15.594 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | 0.040711 | 2.959 |
| w14 | 6 | 0.16794 | 9.948 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.06268 | 5.663 |
| w18 | 21 | -0.044612 | 10.496 |
| w19 | 4 | 0.032931 | -3.307 |
| w21 | 0 | -0.255954 | 0.0 |
| w22 | 0 | 0.130032 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.019232 | 3.448 |
| w25 | 8 | 0.11239 | 20.913 |
| w26 | 1 | 0.013642 | 5.853 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.013037 | 9.377 |
| w30 | 9 | 0.078127 | 7.784 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.01276 | -3.647 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 9 | -0.074004 | -3.192 |
| w13 | 10 | 0.055505 | 2.819 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | 0.034716 | 7.1 |
| w19 | 6 | -0.114579 | -17.71 |
| w20 | 0 | 0.064869 | 0.0 |
| w21 | 4 | 0.022573 | 2.097 |
| w22 | 21 | 0.040972 | 30.125 |
| w23 | 24 | 0.074068 | -13.339 |
| w24 | 10 | 0.029802 | 15.278 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | 0.076058 | 11.37 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.190635 | -1.178 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | 0.049103 | -28.386 |
| w22 | 4 | -0.109063 | -3.277 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.132047 | 36.408 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.192955 | 30.464 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.018006 | 5.253 |
| w30 | 9 | 0.065906 | -3.63 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | -0.082844 | -22.183 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 12 | 0.114129 | -8.122 |
| w24 | 14 | 0.047489 | -0.535 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.201257 | 19.472 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.047068 | 8.993 |
| w30 | 3 | -0.307562 | 6.124 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.136715 | -18.274 |


## The regime (common/regime.md, A regime's measures)

21798 coin-days, 1293 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 355 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 28.6 % | 150 | 30.5 | 41.6 | 17 | 0.760 % |
| choppy | 26.0 % | 217 | 22.0 | 26.1 | 1251 | 0.239 % |
| falling | 45.4 % | 167 | 62.0 | 59.2 | 25 | -1.019 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 321 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 162 | 64.0 | 61.8 | 1278 | 0.211 % |
| agitated | 35.5 % | 149 | 41.0 | 51.9 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 15 | 1.195 % |

**Regime**: false changes 67 of 604 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 8.7 % | 80 | 16.0 | 23.8 | 17 | 0.760 % |
| rising agitated | 14.5 % | 92 | 27.0 | 34.5 | 0 | - |
| choppy calm | 12.8 % | 126 | 19.0 | 22.1 | 1236 | 0.228 % |
| choppy agitated | 8.4 % | 88 | 20.0 | 20.8 | 0 | - |
| falling calm | 24.4 % | 123 | 31.0 | 43.3 | 25 | -1.019 % |
| falling agitated | 12.6 % | 85 | 31.0 | 32.2 | 0 | - |
| unknown | 18.6 % | 189 | 19.0 | 21.4 | 15 | 1.195 % |
