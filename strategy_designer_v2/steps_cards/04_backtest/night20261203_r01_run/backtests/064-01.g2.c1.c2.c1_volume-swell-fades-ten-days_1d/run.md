# Backtest of 064-01.g2.c1.c2.c1_volume-swell-fades-ten-days_1d

- Plan: `../../../../03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c2.c1_volume-swell-fades-ten-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.125105 | 18.106 |
| w16 | 19 | 0.015536 | 27.573 |
| w17 | 8 | -0.060266 | -0.387 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.059712 | -0.006 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.08933 | 1.066 |
| w26 | 0 | 0.05569 | 0.0 |
| w27 | 8 | 0.050885 | -3.147 |
| w28 | 21 | -0.112884 | -7.637 |
| w29 | 7 | 0.07511 | 6.865 |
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
| w13 | 0 | None | 0.0 |
| w14 | 8 | -0.037123 | 4.33 |
| w15 | 21 | 0.011498 | -5.698 |
| w16 | 24 | -0.093436 | -8.37 |
| w17 | 17 | 0.037749 | -4.518 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 37 | 0.1332 | 52.582 |
| w26 | 23 | 0.08889 | 14.846 |
| w27 | 1 | -0.043595 | -0.006 |
| w28 | 4 | 0.018164 | -2.321 |
| w29 | 7 | 0.074981 | -2.633 |
| w30 | 3 | 0.144246 | 4.733 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.067552 | -11.171 |
| w14 | 4 | -0.05066 | 0.86 |
| w15 | 3 | -0.094389 | 7.425 |
| w16 | 37 | 0.082722 | 7.695 |
| w17 | 8 | 0.131188 | 23.95 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.225391 | 13.916 |
| w26 | 8 | -0.132789 | -22.569 |
| w27 | 10 | 0.112862 | 11.063 |
| w28 | 4 | -0.107325 | -4.845 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.055056 | -19.091 |
| w31 | 8 | -0.139002 | -18.334 |
| w32 | 3 | -0.022363 | -7.283 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | 0.065471 | 12.75 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.004945 | -1.477 |
| w28 | 2 | -0.210033 | -1.952 |
| w29 | 6 | 0.009409 | -5.367 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 1 | 0.012064 | 0.437 |
| w25 | 29 | -0.012096 | -10.083 |
| w26 | 10 | 0.029469 | -5.745 |
| w27 | 0 | -0.045521 | 0.0 |
| w28 | 3 | -0.013076 | -2.937 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | -0.148773 | -0.89 |
| w22 | 6 | -0.05169 | 6.35 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | -0.086455 | -15.38 |
| w26 | 7 | -0.10772 | -15.156 |
| w27 | 9 | -0.002272 | -6.036 |
| w28 | 5 | 0.017058 | -1.508 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | 0.017806 | 3.662 |
| w23 | 6 | 0.027662 | 5.987 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | -0.254102 | -17.042 |
| w26 | 4 | -0.131255 | -5.48 |
| w27 | 18 | -0.05677 | -75.243 |
| w28 | 18 | -0.078089 | -5.616 |
| w29 | 5 | -0.003223 | -8.383 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | -0.001423 | 0.343 |
| w15 | 18 | 0.107051 | 8.83 |
| w16 | 23 | 0.066446 | 20.069 |
| w17 | 9 | 0.05473 | 14.758 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 24 | -0.000892 | -5.779 |
| w27 | 6 | 0.001928 | -2.687 |
| w28 | 15 | -0.022295 | 5.957 |
| w29 | 11 | 0.039389 | 10.089 |
| w30 | 18 | 0.001342 | -6.489 |
| w31 | 11 | 0.344298 | 109.782 |
| w32 | 0 | -0.016076 | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.111834 | -4.62 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 6 | 0.073064 | 4.661 |
| w4 | 27 | -0.035315 | -13.618 |
| w5 | 40 | -0.031819 | -39.013 |
| w6 | 36 | -0.239926 | -36.041 |
| w7 | 13 | 0.130357 | 6.03 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 20 | -0.014383 | 2.27 |
| w12 | 5 | -0.089855 | -9.994 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.079122 | -0.461 |
| w15 | 0 | None | 0.0 |
| w16 | 25 | -0.026915 | 0.06 |
| w17 | 10 | 0.249941 | 26.671 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 45 | 0.077071 | -4.643 |
| w26 | 14 | -0.023919 | -8.835 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.01164 | 1.881 |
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
| w25 | 31 | 0.055128 | 18.042 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.073247 | 2.173 |
| w28 | 8 | -0.063968 | -1.221 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.069546 | 0.892 |
| w25 | 29 | 0.048055 | 13.55 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.144336 | 10.99 |
| w28 | 11 | -0.089895 | -8.067 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23377 coin-days, 3871 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 59 of 366 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 171 | 35.0 | 48.4 | 3668 | 0.002 % |
| choppy | 23.8 % | 224 | 21.0 | 24.8 | 203 | -0.054 % |
| falling | 40.8 % | 163 | 57.0 | 58.5 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 334 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 174 | 64.5 | 63.2 | 0 | - |
| agitated | 34.9 % | 151 | 45.0 | 54.0 | 3777 | -0.002 % |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 94 | 0.051 % |

**Regime**: false changes 68 of 628 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 99 | 22.0 | 31.7 | 0 | - |
| rising agitated | 16.2 % | 99 | 27.0 | 38.3 | 3579 | 0.001 % |
| choppy calm | 11.0 % | 122 | 19.0 | 21.0 | 0 | - |
| choppy agitated | 8.3 % | 97 | 19.0 | 20.0 | 198 | -0.057 % |
| falling calm | 22.7 % | 122 | 31.5 | 43.4 | 0 | - |
| falling agitated | 10.4 % | 80 | 27.0 | 30.3 | 0 | - |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 94 | 0.051 % |
