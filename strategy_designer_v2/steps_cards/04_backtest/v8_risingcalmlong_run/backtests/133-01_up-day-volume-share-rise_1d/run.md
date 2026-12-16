# Backtest of 133-01_up-day-volume-share-rise_1d

- Plan: `../../../../03_test_plan/v8_risingcalmlong_run/plans/133-01_up-day-volume-share-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 10 | -0.049504 | -5.688 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.043311 | -1.52 |
| w15 | 13 | 0.184146 | 97.644 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.01843 | 1.282 |
| w18 | 5 | -0.144868 | -8.064 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.004163 | 0.0 |
| w23 | 0 | 0.052152 | 0.0 |
| w24 | 23 | -0.163097 | -14.128 |
| w25 | 1 | -0.066446 | -6.792 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.052983 | -6.306 |
| w30 | 10 | -0.218582 | -9.746 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 1 | -0.030768 | -1.334 |
| w16 | 4 | 0.00468 | 5.174 |
| w17 | 0 | None | 0.0 |
| w18 | 8 | -0.007222 | 10.846 |
| w19 | 3 | -0.005027 | -1.066 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.162309 | -6.268 |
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
| w11 | 17 | -0.057988 | -5.144 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 28 | 0.099949 | 29.151 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 2 | 0.168613 | -1.056 |
| w19 | 4 | -0.084977 | -3.057 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.104331 | -5.19 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.072717 | 98.345 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.096721 | 42.814 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.127611 | -7.213 |
| w23 | 0 | -0.08214 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.110925 | -3.308 |
| w30 | 2 | -0.154759 | -10.076 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.002221 | 4.204 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.160857 | -1.795 |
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
| w17 | 9 | -0.051304 | -7.486 |
| w18 | 7 | -0.155758 | -11.516 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.034011 | 13.071 |
| w25 | 0 | -0.02157 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.01875 | -0.532 |
| w30 | 11 | -0.116982 | -5.216 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 8 | 0.165697 | 113.06 |
| w5 | 0 | None | 0.0 |
| w6 | 27 | 0.065397 | 35.206 |
| w7 | 9 | -0.015285 | 9.422 |
| w8 | 0 | 0.003055 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.154139 | -1.004 |
| w11 | 32 | 0.023803 | 12.623 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.113929 | -14.922 |
| w14 | 14 | 0.134709 | 48.83 |
| w15 | 3 | 0.070646 | 3.598 |
| w16 | 2 | 0.332887 | 58.835 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | 0.074243 | 2.227 |
| w19 | 1 | -0.037432 | -3.291 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 25 | -0.092927 | 0.122 |
| w23 | 21 | -0.059104 | -5.475 |
| w24 | 11 | -0.056 | -0.166 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.13343 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 22 | 0.019408 | 8.033 |
| w2 | 28 | 0.131461 | 76.487 |
| w3 | 35 | 0.059913 | 81.111 |
| w4 | 6 | -0.12747 | -23.908 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.042258 | -1.959 |
| w11 | 9 | 0.120564 | 26.245 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.105965 | -14.138 |
| w14 | 18 | 0.05792 | 25.395 |
| w15 | 27 | 0.07505 | 89.836 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.10363 | -7.219 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 24 | -0.164398 | -8.698 |
| w23 | 24 | 0.042024 | -2.436 |
| w24 | 20 | -0.030707 | 17.062 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | -0.1302 | -4.193 |
| w28 | 14 | 0.103599 | 7.457 |
| w29 | 13 | 0.030023 | 7.861 |
| w30 | 16 | -0.129095 | -15.944 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 2 | -0.075955 | -7.144 |
| w11 | 27 | -0.03989 | -11.729 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.016471 | -0.535 |
| w14 | 3 | -0.11097 | -7.155 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.173944 | -16.861 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.100297 | 2.75 |
| w25 | 1 | -0.0657 | -4.762 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.036533 | 6.944 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | -0.019527 | 4.384 |
| w30 | 28 | -0.218535 | -32.327 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 2 | 0.014192 | -1.775 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.121786 | -1.034 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.036831 | -2.455 |
| w30 | 17 | 0.090154 | 4.78 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 17 | 0.023457 | 2.606 |
| w25 | 2 | 0.172753 | 3.817 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.037284 | -1.201 |
| w30 | 2 | -0.015086 | 0.74 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | -0.102828 | -1.255 |
| w23 | 18 | -0.019087 | -2.283 |
| w24 | 20 | 0.151924 | 137.707 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.151423 | -16.114 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.027834 | 0.0 |
| w30 | 4 | -0.152869 | -7.779 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.016484 | -10.4 |


## The regime (common/regime.md, A regime's measures)

26908 coin-days, 2120 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 58 of 398 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.2 % | 185 | 35.0 | 48.2 | 2078 | 0.277 % |
| choppy | 21.8 % | 240 | 20.0 | 24.5 | 42 | 0.179 % |
| falling | 45.0 % | 194 | 63.0 | 62.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 399 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.6 % | 206 | 57.0 | 60.9 | 2064 | 0.266 % |
| agitated | 34.3 % | 179 | 45.0 | 51.6 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 56 | 0.613 % |

**Regime**: false changes 66 of 705 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.9 % | 109 | 20.0 | 29.4 | 2027 | 0.269 % |
| rising agitated | 15.2 % | 107 | 28.0 | 38.3 | 0 | - |
| choppy calm | 10.7 % | 136 | 19.0 | 21.2 | 37 | 0.102 % |
| choppy agitated | 6.7 % | 92 | 19.0 | 19.5 | 0 | - |
| falling calm | 24.0 % | 149 | 28.0 | 43.3 | 0 | - |
| falling agitated | 12.4 % | 98 | 31.0 | 34.2 | 0 | - |
| unknown | 19.1 % | 235 | 19.0 | 21.8 | 56 | 0.613 % |
