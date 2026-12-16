# Backtest of 107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 770 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | 0.002533 | 1.098 |
| w15 | 2 | 0.387273 | 39.175 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | -0.01408 | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | 0.026613 | 0.0 |
| w23 | 0 | -0.044768 | 0.0 |
| w24 | 3 | -0.133533 | -2.599 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.017276 | -0.124 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | -0.089725 | -8.501 |
| w19 | 4 | -0.037555 | -1.111 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.206262 | -3.602 |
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

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 17 | -0.137964 | -9.338 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 11 | -0.0774 | -2.736 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.154189 | 2.857 |
| w19 | 0 | -0.068884 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.199686 | 34.073 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.007089 | -0.033 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | -0.096633 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.025504 | -0.163 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.050091 | -1.448 |

- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.176226 | -1.025 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | -0.123711 | -6.608 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.119162 | -0.375 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 5 | -0.216238 | -4.097 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 14 | -0.016762 | 0.228 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.112299 | -12.544 |
| w14 | 15 | 0.051036 | 23.305 |
| w15 | 1 | -0.052677 | 0.258 |
| w16 | 1 | 0.359455 | 5.962 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.050386 | 1.21 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.060013 | -1.038 |
| w23 | 1 | -0.122755 | -1.888 |
| w24 | 11 | -0.107227 | -3.693 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.178785 | 0.0 |
| w2 | 7 | 0.069339 | 26.317 |
| w3 | 13 | -0.016001 | 2.082 |
| w4 | 6 | -0.120568 | -15.842 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.043143 | 1.099 |
| w11 | 5 | 0.078512 | 17.815 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | -0.031534 | -0.973 |
| w15 | 23 | -0.011835 | 24.58 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.151511 | -4.975 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.092572 | -2.376 |
| w23 | 10 | -0.04341 | -2.392 |
| w24 | 10 | -0.014708 | 7.337 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.036787 | 1.742 |
| w28 | 0 | -0.103477 | 0.0 |
| w29 | 8 | 0.024792 | 0.695 |
| w30 | 0 | -0.049463 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | -0.054818 | -2.888 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.063385 | 0.514 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.009241 | 0.041 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.123259 | -3.56 |
| w30 | 2 | -0.046332 | -1.156 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.095572 | -5.005 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.042023 | -4.469 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.054075 | -1.827 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.027834 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.080994 | -4.19 |


## The regime (common/regime.md, A regime's measures)

23373 coin-days, 546 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 360 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.1 % | 163 | 34.0 | 46.1 | 546 | 0.168 % |
| choppy | 23.1 % | 218 | 21.0 | 24.8 | 0 | - |
| falling | 44.7 % | 171 | 62.0 | 61.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 353 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.8 % | 175 | 59.0 | 61.2 | 546 | 0.168 % |
| agitated | 34.8 % | 160 | 41.5 | 50.9 | 0 | - |
| unknown | 19.4 % | 210 | 19.0 | 21.6 | 0 | - |

**Regime**: false changes 64 of 632 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.7 % | 92 | 21.0 | 29.7 | 546 | 0.168 % |
| rising agitated | 14.7 % | 95 | 27.0 | 36.3 | 0 | - |
| choppy calm | 11.0 % | 121 | 19.0 | 21.3 | 0 | - |
| choppy agitated | 7.4 % | 88 | 19.0 | 19.8 | 0 | - |
| falling calm | 23.1 % | 127 | 28.0 | 42.5 | 0 | - |
| falling agitated | 12.6 % | 91 | 31.0 | 32.5 | 0 | - |
| unknown | 19.4 % | 210 | 19.0 | 21.6 | 0 | - |
