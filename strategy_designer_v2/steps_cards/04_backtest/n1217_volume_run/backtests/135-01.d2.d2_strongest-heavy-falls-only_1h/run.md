# Backtest of 135-01.d2.d2_strongest-heavy-falls-only_1h

- Plan: `../../../../03_test_plan/n1217_volume_run/plans/135-01.d2.d2_strongest-heavy-falls-only_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM as XRPUSD, ADAUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, GRTUSD, CRVUSD, INJUSD, AVAXUSD, ATOMUSD; 1h bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 4 | 4e-05 | -4.817 |
| w12 | 0 | None | 0.0 |
| w13 | 24 | 0.030498 | 7.743 |
| w14 | 27 | 0.007501 | -0.688 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 48 | -0.003769 | -6.822 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | 0.009893 | 0.254 |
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
| w20 | 44 | 0.010034 | 1.325 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | 0.005252 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 42 | 0.006715 | -0.312 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.013096 | 0.465 |
| w29 | 8 | 0.009399 | -1.038 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.00347 | -1.089 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 2.6e-05 | -0.634 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 33 | -0.00044 | 11.643 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 49 | 0.003075 | 5.245 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.020945 | 0.411 |
| w25 | 17 | 0.006981 | 4.279 |
| w26 | 35 | -0.006049 | 18.027 |
| w27 | 0 | None | 0.0 |
| w28 | 41 | 0.035105 | 15.208 |
| w29 | 5 | 0.032633 | 10.545 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 71 | -0.00642 | -5.208 |
| w21 | 24 | 0.012455 | -2.936 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | 0.010413 | 6.182 |
| w27 | 0 | None | 0.0 |
| w28 | 31 | 0.011296 | -6.275 |
| w29 | 6 | 0.042872 | 11.06 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 67 | 0.005814 | -1.017 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.011827 | 0.771 |
| w27 | 0 | None | 0.0 |
| w28 | 65 | 0.019444 | -5.267 |
| w29 | 6 | -0.007992 | -4.973 |
| w30 | 36 | 0.017722 | 77.987 |
| w31 | 31 | 0.001586 | -4.396 |
| w32 | 43 | 0.033137 | 8.457 |

- DOGEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked); w17 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 9315 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 15 | 0.01151 | -2.69 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 20 | 0.016197 | 4.885 |
| w27 | 23 | 0.005655 | 5.607 |
| w28 | 0 | 0.021381 | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 39 | -0.002725 | 6.427 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | 0.032461 | 0.0 |
| w14 | 5 | 0.008217 | 3.118 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 38 | 0.016502 | 10.302 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 54 | -0.018217 | -37.432 |
| w21 | 46 | 0.010205 | 9.549 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.020768 | -2.704 |
| w28 | 15 | 0.013642 | 22.532 |
| w29 | 0 | -0.014485 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 41 | 0.00601 | -9.571 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 46 | 0.043979 | 5.627 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.007615 | -3.042 |
| w27 | 0 | None | 0.0 |
| w28 | 24 | -0.008096 | -13.612 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.001871 | -8.681 |
| w31 | 2 | -0.001447 | 0.521 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 20 | 0.003697 | 15.994 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.00658 | 3.485 |
| w26 | 70 | 0.029251 | -7.416 |
| w27 | 37 | -0.002637 | 8.272 |
| w28 | 2 | 0.00668 | 0.545 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked); w22 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 10320 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.004991 | 4.353 |
| w27 | 13 | 0.021026 | 8.223 |
| w28 | 69 | 0.011212 | -21.915 |
| w29 | 0 | -0.002696 | 0.0 |
| w30 | 6 | -0.014596 | -6.184 |
| w31 | 7 | 0.009887 | 8.068 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 46 | 0.01154 | -7.417 |
| w29 | 7 | -0.005564 | -2.896 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked); w15 (the coin's 1h history is shorter than the plan's warm-up: 11400 bars asked, 10880 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 50 | 0.031352 | 30.362 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | 0.008405 | 11.063 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 56 | -0.017293 | -8.572 |
| w27 | 0 | None | 0.0 |
| w28 | 57 | 0.047324 | 3.435 |
| w29 | 7 | 0.002725 | -2.51 |
| w30 | 14 | -0.006633 | -3.744 |
| w31 | 10 | 0.005392 | 18.65 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23505 coin-days, 1228 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 62 of 395 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 24.4 % | 147 | 31.0 | 39.1 | 0 | - |
| choppy | 28.1 % | 244 | 22.5 | 27.1 | 7 | 1.206 % |
| falling | 47.4 % | 197 | 47.0 | 56.6 | 1221 | 0.138 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 27 of 323 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 52.9 % | 189 | 66.0 | 65.8 | 0 | - |
| agitated | 29.9 % | 140 | 41.5 | 50.2 | 1200 | 0.139 % |
| unknown | 17.2 % | 187 | 20.0 | 21.7 | 28 | 0.367 % |

**Regime**: false changes 68 of 647 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 7.2 % | 76 | 18.0 | 22.4 | 0 | - |
| rising agitated | 12.7 % | 84 | 26.0 | 35.4 | 0 | - |
| choppy calm | 15.2 % | 150 | 21.0 | 23.8 | 0 | - |
| choppy agitated | 7.9 % | 97 | 19.0 | 19.2 | 5 | -0.577 % |
| falling calm | 30.4 % | 167 | 29.0 | 42.9 | 0 | - |
| falling agitated | 9.3 % | 79 | 15.0 | 27.7 | 1195 | 0.142 % |
| unknown | 17.2 % | 187 | 20.0 | 21.7 | 28 | 0.367 % |
