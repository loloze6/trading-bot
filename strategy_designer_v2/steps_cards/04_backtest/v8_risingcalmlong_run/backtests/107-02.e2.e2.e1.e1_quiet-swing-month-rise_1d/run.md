# Backtest of 107-02.e2.e2.e1.e1_quiet-swing-month-rise_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/107-02.e2.e2.e1.e1_quiet-swing-month-rise_1d.md`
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
| w14 | 1 | -0.066958 | -1.47 |
| w15 | 2 | 0.069029 | 18.202 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.025359 | 0.593 |
| w18 | 4 | -0.180062 | -8.636 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.072999 | 0.0 |
| w22 | 0 | -0.078999 | 0.0 |
| w23 | 0 | 0.131344 | 0.0 |
| w24 | 1 | -0.111365 | -2.982 |
| w25 | 1 | -0.102532 | -4.758 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.089517 | -3.154 |
| w30 | 1 | -0.009314 | -3.322 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | 0.117845 | 9.364 |
| w19 | 1 | -0.070196 | -3.996 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.095626 | -4.14 |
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
| w11 | 1 | -0.050058 | -5.296 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 1 | 0.05403 | 9.626 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.382245 | 6.036 |
| w19 | 1 | -0.107311 | -1.121 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.159341 | -4.841 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.084197 | 31.973 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.021796 | 11.566 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | -0.145078 | -0.465 |
| w23 | 1 | -0.011115 | -1.301 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.059738 | -2.521 |
| w30 | 1 | 0.005527 | -1.749 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.112788 | 2.261 |

- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.003885 | 3.592 |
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
| w22 | 1 | -0.088914 | -5.223 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.034756 | 5.308 |
| w25 | 1 | -0.127703 | -2.048 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.027571 | -0.447 |
| w30 | 1 | 0.051069 | -1.619 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 1 | 0.010445 | 1.437 |
| w8 | 2 | -0.057945 | -2.856 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.051313 | -1.35 |
| w11 | 2 | 0.051437 | 14.04 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.07893 | -7.04 |
| w14 | 1 | 0.118137 | 22.292 |
| w15 | 2 | -0.112329 | -2.822 |
| w16 | 2 | 0.332887 | 10.977 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.127213 | 3.271 |
| w19 | 1 | -0.095085 | -8.345 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.047299 | 8.569 |
| w23 | 2 | 0.012414 | -4.651 |
| w24 | 1 | 0.025025 | 4.772 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.001125 | -0.871 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.036613 | 4.262 |
| w2 | 3 | 0.121449 | 28.041 |
| w3 | 5 | 0.072175 | 42.449 |
| w4 | 1 | -0.191269 | -3.538 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.03355 | -0.167 |
| w11 | 2 | 0.17554 | 17.164 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.081613 | -3.856 |
| w14 | 1 | 0.05144 | 8.208 |
| w15 | 2 | -0.095426 | 36.517 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.168101 | -10.603 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.144171 | 9.787 |
| w23 | 2 | 0.021762 | -1.771 |
| w24 | 1 | 0.038926 | 11.457 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.111603 | 0.395 |
| w28 | 2 | 0.014757 | -2.118 |
| w29 | 1 | -0.021534 | 2.505 |
| w30 | 1 | 0.04903 | -1.619 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.037354 | 0.164 |
| w14 | 1 | -0.09483 | -3.242 |
| w15 | 1 | -0.376231 | -7.477 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.173376 | -6.678 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.037524 | 5.231 |
| w25 | 2 | -0.125523 | -3.496 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.036541 | -1.248 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.057754 | 3.073 |
| w30 | 3 | -0.118885 | -3.314 |
| w31 | 1 | -0.139309 | -1.667 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.00113 | 1.815 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.037172 | -0.774 |
| w30 | 1 | 0.046458 | -2.555 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.048923 | -0.786 |
| w30 | 1 | -0.011736 | -4.057 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.134063 | -4.733 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.09877 | -2.783 |
| w30 | 1 | 0.040596 | -1.736 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.138289 | -5.56 |


## The regime (common/regime.md, A regime's measures)

23373 coin-days, 2958 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 360 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.1 % | 163 | 34.0 | 46.1 | 2748 | 0.062 % |
| choppy | 23.1 % | 218 | 21.0 | 24.8 | 210 | -0.017 % |
| falling | 44.7 % | 171 | 62.0 | 61.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 29 of 353 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.8 % | 175 | 59.0 | 61.2 | 2779 | 0.057 % |
| agitated | 34.8 % | 160 | 41.5 | 50.9 | 0 | - |
| unknown | 19.4 % | 210 | 19.0 | 21.6 | 179 | 0.039 % |

**Regime**: false changes 64 of 632 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.7 % | 92 | 21.0 | 29.7 | 2594 | 0.067 % |
| rising agitated | 14.7 % | 95 | 27.0 | 36.3 | 0 | - |
| choppy calm | 11.0 % | 121 | 19.0 | 21.3 | 185 | -0.080 % |
| choppy agitated | 7.4 % | 88 | 19.0 | 19.8 | 0 | - |
| falling calm | 23.1 % | 127 | 28.0 | 42.5 | 0 | - |
| falling agitated | 12.6 % | 91 | 31.0 | 32.5 | 0 | - |
| unknown | 19.4 % | 210 | 19.0 | 21.6 | 179 | 0.039 % |
