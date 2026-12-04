# Backtest of 104-01_up-day-no-dip-rise_1d

- Plan: `../../../../03_test_plan/loop20261203b_r01_run/plans/104-01_up-day-no-dip-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC as XRPUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, ZECUSD, BTCUSD, AAVEUSD, ATOMUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | -0.023356 | -27.643 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.062304 | -3.744 |
| w16 | 20 | 0.167817 | 48.573 |
| w17 | 7 | -0.044925 | -4.109 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.03797 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | -0.003546 | 1.71 |
| w25 | 8 | -0.031355 | 1.606 |
| w26 | 3 | -0.047173 | -1.317 |
| w27 | 29 | -0.164742 | -9.439 |
| w28 | 9 | 0.058567 | 5.188 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 16 | -0.069208 | -2.417 |
| w14 | 3 | -0.040512 | -4.618 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 28 | 0.044885 | 15.024 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | -0.035977 | 14.361 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.083061 | -3.052 |
| w29 | 23 | 0.060168 | 33.96 |
| w30 | 4 | -0.074741 | -9.665 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 17 | -0.076337 | 0.539 |
| w14 | 13 | 0.017433 | -4.987 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 35 | -0.092386 | -10.431 |
| w18 | 2 | -0.000944 | 0.221 |
| w19 | 1 | -0.004387 | -1.269 |
| w20 | 9 | -0.16647 | -6.186 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | 0.010253 | -17.602 |
| w26 | 10 | -0.00643 | 8.525 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.125805 | -3.257 |
| w30 | 6 | 0.045194 | 9.697 |
| w31 | 24 | -0.104641 | -14.648 |
| w32 | 12 | 0.026624 | 26.7 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.051184 | 3.156 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.028098 | -20.105 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.129084 | 2.085 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | -0.043041 | 8.001 |
| w22 | 15 | 0.028935 | 10.183 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.156635 | -17.245 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.050026 | -4.244 |
| w26 | 4 | 0.022047 | -1.587 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | 0.068276 | 17.075 |
| w29 | 9 | -0.095693 | -5.68 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 20 | -0.052895 | -0.061 |
| w14 | 9 | -0.006255 | 14.012 |
| w15 | 30 | 0.09237 | 28.342 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | -0.02707 | 3.226 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 26 | 0.022014 | 5.777 |
| w26 | 9 | -0.136293 | -15.608 |
| w27 | 24 | 0.05418 | 25.304 |
| w28 | 10 | 0.001371 | -1.376 |
| w29 | 16 | 0.184271 | 15.956 |
| w30 | 0 | None | 0.0 |
| w31 | 15 | 0.048486 | 5.396 |
| w32 | 10 | -0.01199 | 3.251 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 16 | -0.054666 | 2.453 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.024827 | -0.97 |
| w13 | 1 | -0.034117 | -0.846 |
| w14 | 6 | 0.177034 | 9.733 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | -0.084725 | -5.391 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.015313 | 7.063 |
| w27 | 27 | -0.005679 | 19.434 |
| w28 | 16 | -0.057046 | 0.03 |
| w29 | 8 | -0.028359 | 1.414 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.062227 | -1.9 |
| w26 | 17 | -0.078469 | -17.996 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.075492 | -5.473 |
| w29 | 8 | -0.096427 | 7.065 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.037137 | 1.882 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.054534 | -5.132 |
| w28 | 10 | 0.046357 | 2.01 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 34 | 0.128234 | 130.308 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 13 | -0.02369 | 2.629 |
| w11 | 3 | -0.025518 | -2.945 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 22 | -0.024558 | 19.581 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.059005 | -9.224 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | 0.044055 | -12.852 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.026511 | -11.331 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.06626 | -3.921 |
| w29 | 12 | -0.131281 | -9.49 |
| w30 | 3 | 0.04612 | 1.536 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25808 coin-days, 1683 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 68 of 409 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 33.5 % | 180 | 35.5 | 48.0 | 26 | -0.558 % |
| choppy | 24.4 % | 252 | 21.0 | 25.0 | 1618 | 0.157 % |
| falling | 42.1 % | 189 | 48.0 | 57.5 | 39 | 0.174 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 385 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.9 % | 195 | 64.0 | 60.7 | 0 | - |
| agitated | 35.4 % | 171 | 42.0 | 53.5 | 1660 | 0.139 % |
| unknown | 18.7 % | 231 | 19.0 | 20.9 | 23 | 0.659 % |

**Regime**: false changes 86 of 713 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 11.2 % | 103 | 19.0 | 28.0 | 0 | - |
| rising agitated | 16.6 % | 107 | 28.0 | 40.0 | 25 | -0.544 % |
| choppy calm | 11.7 % | 140 | 19.0 | 21.5 | 0 | - |
| choppy agitated | 8.3 % | 103 | 20.0 | 20.7 | 1596 | 0.149 % |
| falling calm | 23.0 % | 145 | 28.0 | 41.0 | 0 | - |
| falling agitated | 10.5 % | 96 | 23.5 | 28.4 | 39 | 0.174 % |
| unknown | 18.7 % | 231 | 19.0 | 20.9 | 23 | 0.659 % |
