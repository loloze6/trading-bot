# Backtest of 087-02_swing-scaled-month-high-gap_1d

- Plan: `../../../../03_test_plan/night20261210_c2c_run/plans/087-02_swing-scaled-month-high-gap_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA as BTCUSD, NEARUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, AAVEUSD, AVAXUSD, ZECUSD, ATOMUSD, INJUSD, ADAUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 9 | -0.089049 | -11.934 |
| w8 | 2 | -0.077084 | -4.011 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | 0.117694 | 0.635 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.075044 | -14.771 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | -0.101039 | -21.586 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 14 | -0.127611 | -1.829 |
| w21 | 2 | -0.053368 | -1.991 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.023224 | -6.307 |
| w28 | 3 | -0.160249 | -12.368 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 26 | -0.070126 | -9.566 |
| w32 | 7 | -0.028413 | -4.073 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | -0.012076 | 8.902 |
| w29 | 13 | 0.004173 | -5.998 |
| w30 | 8 | 0.057268 | 4.344 |
| w31 | 5 | -0.021913 | 0.16 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | 0.093165 | 2.074 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.090906 | -7.007 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.072432 | -16.051 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 16 | -0.114041 | -18.252 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 33 | 0.010123 | 3.89 |
| w26 | 4 | -0.036815 | -16.438 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 14 | -0.088626 | -18.803 |
| w32 | 14 | 0.004546 | -8.17 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 19 | -0.09284 | -14.932 |
| w21 | 5 | -0.010661 | -0.21 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.099971 | -8.993 |
| w26 | 36 | 0.049417 | 15.039 |
| w27 | 20 | 0.14883 | 5.954 |
| w28 | 4 | -0.124812 | -14.217 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 19 | -0.128606 | -17.57 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.024183 | 2.026 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.094806 | 14.437 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 22 | -0.043179 | 7.133 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.13224 | -14.517 |
| w27 | 11 | 0.06226 | -6.092 |
| w28 | 8 | -0.041645 | -0.652 |
| w29 | 3 | 0.123324 | 11.085 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 28 | -0.015304 | 3.366 |
| w21 | 3 | 0.107411 | 1.536 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | -0.050842 | -14.269 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.014263 | 5.335 |
| w29 | 2 | -0.155733 | -19.763 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.038251 | 1.761 |
| w32 | 2 | -0.010713 | -1.434 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.10439 | 1.642 |
| w27 | 0 | None | 0.0 |
| w28 | 14 | -0.003611 | 9.18 |
| w29 | 19 | 0.043145 | 1.837 |
| w30 | 12 | 0.076468 | 14.687 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.049064 | 0.818 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.093919 | -9.664 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.081853 | -19.126 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | -0.106587 | -6.624 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.122698 | -14.018 |
| w26 | 7 | -0.081359 | -19.33 |
| w27 | 0 | None | 0.0 |
| w28 | 21 | -0.003282 | 5.684 |
| w29 | 3 | -0.116755 | -12.292 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | -0.173107 | -23.411 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 18 | -0.030878 | -15.015 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.088087 | -7.656 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.026294 | 20.321 |
| w27 | 0 | None | 0.0 |
| w28 | 24 | 0.02841 | 10.149 |
| w29 | 14 | -0.054743 | -7.912 |
| w30 | 10 | 0.035941 | 8.916 |
| w31 | 4 | -0.188899 | -14.911 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.029481 | 3.116 |
| w27 | 5 | -0.05085 | -4.499 |
| w28 | 19 | 0.043161 | 16.211 |
| w29 | 19 | -0.036519 | -16.808 |
| w30 | 17 | 0.102975 | 29.225 |
| w31 | 6 | -0.083548 | -4.214 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 23 | -0.076628 | -9.667 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.027486 | 7.318 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.019302 | -1.822 |
| w29 | 4 | -0.125853 | -13.643 |
| w30 | 2 | 0.083942 | 5.833 |
| w31 | 2 | -0.083257 | -5.442 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

24723 coin-days, 2525 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 372 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.4 % | 162 | 36.5 | 49.4 | 0 | - |
| choppy | 23.0 % | 231 | 22.0 | 24.6 | 16 | -0.056 % |
| falling | 44.6 % | 182 | 61.0 | 60.6 | 2509 | -0.105 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 371 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 193 | 61.0 | 60.3 | 0 | - |
| agitated | 33.8 % | 158 | 45.0 | 52.9 | 2505 | -0.106 % |
| unknown | 19.1 % | 223 | 19.0 | 21.2 | 20 | 0.077 % |

**Regime**: false changes 76 of 667 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 89 | 18.0 | 27.7 | 0 | - |
| rising agitated | 16.6 % | 99 | 30.0 | 41.5 | 0 | - |
| choppy calm | 11.7 % | 132 | 19.0 | 21.8 | 0 | - |
| choppy agitated | 6.8 % | 92 | 19.0 | 18.2 | 16 | -0.056 % |
| falling calm | 25.5 % | 150 | 28.0 | 42.0 | 0 | - |
| falling agitated | 10.4 % | 85 | 23.0 | 30.3 | 2489 | -0.106 % |
| unknown | 19.1 % | 223 | 19.0 | 21.2 | 20 | 0.077 % |
