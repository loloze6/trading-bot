# Backtest of 072-03.b1.g1_choppy-calm-deep-bounce-fades_1d

- Plan: `../../../../03_test_plan/night20261203_r02_run/plans/072-03.b1.g1_choppy-calm-deep-bounce-fades_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM as BTCUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, ADAUSD, LTCUSD, GRTUSD, ALGOUSD, DOTUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.050875 | -2.425 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.046352 | 10.741 |
| w13 | 3 | 0.253854 | 45.225 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.076106 | -25.352 |
| w19 | 2 | -0.010892 | 18.741 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.053002 | -1.094 |
| w23 | 3 | -0.10497 | 1.021 |
| w24 | 7 | -0.071994 | -22.962 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.033128 | 22.618 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.372097 | -2.733 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | -0.084258 | -39.808 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.102441 | -52.104 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.134233 | 10.863 |
| w31 | 9 | 0.016374 | 7.267 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 3 | -0.009057 | 11.867 |
| w13 | 5 | -0.070776 | -10.443 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | 0.007019 | 21.248 |
| w19 | 5 | 0.04639 | 19.819 |
| w20 | 2 | -0.150365 | 17.891 |
| w21 | 5 | 0.03257 | -0.201 |
| w22 | 13 | -0.140772 | -10.212 |
| w23 | 13 | -0.008386 | 5.169 |
| w24 | 5 | -0.002162 | -5.495 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.036686 | -43.661 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.356139 | 10.016 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.092282 | 3.558 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.089927 | 0.221 |
| w30 | 1 | -0.009916 | 20.351 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.107077 | -24.359 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.05323 | -2.638 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.039082 | -22.612 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.072657 | 12.058 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | -0.620212 | -6.328 |
| w22 | 13 | -0.033032 | -1.038 |
| w23 | 7 | 0.023653 | 15.374 |
| w24 | 6 | -0.069832 | -10.431 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.025381 | -9.169 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.050734 | -3.384 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.114448 | 4.041 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | 0.128493 | 40.803 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | 0.086281 | -7.329 |
| w23 | 6 | 0.049678 | 15.499 |
| w24 | 6 | -0.105928 | -8.543 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.220511 | -6.407 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.03284 | -10.966 |
| w30 | 3 | -0.060021 | 12.402 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.119648 | 0.0 |
| w4 | 2 | 0.056075 | 1.247 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | 0.035593 | 0.365 |
| w8 | 6 | 0.073303 | 6.381 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.037265 | 31.414 |
| w14 | 5 | 0.055665 | -8.021 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | 0.064996 | 5.032 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.001257 | -5.547 |
| w22 | 6 | -0.113491 | -18.973 |
| w23 | 14 | -0.246845 | -24.451 |
| w24 | 4 | -0.024463 | 0.953 |
| w25 | 11 | -0.0779 | -24.811 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.001095 | -25.28 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.162344 | -19.977 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.050837 | 4.47 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 5 | -0.142867 | -8.237 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.249574 | -15.862 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.051305 | 27.853 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.289653 | 9.627 |
| w22 | 2 | 0.061248 | 18.81 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.185897 | -4.928 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.027343 | -14.635 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.076774 | 1.849 |
| w30 | 4 | -0.049305 | 21.1 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.003245 | 22.676 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | 0.099224 | 6.792 |
| w24 | 5 | 0.040514 | -3.966 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.20339 | -17.564 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.117745 | 1.922 |
| w30 | 4 | 0.018435 | 24.961 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | 0.031425 | 12.577 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.047271 | 17.258 |
| w22 | 10 | 0.00338 | -13.257 |
| w23 | 1 | 0.092192 | 2.996 |
| w24 | 5 | 0.00887 | -3.537 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.025332 | 0.383 |
| w30 | 4 | -0.038229 | 32.274 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.039271 | 17.215 |


## The regime (common/regime.md, A regime's measures)

21913 coin-days, 2911 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 40 of 306 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 32.2 % | 134 | 38.5 | 52.7 | 254 | 0.045 % |
| choppy | 21.9 % | 188 | 22.0 | 25.5 | 2419 | 0.006 % |
| falling | 45.8 % | 164 | 62.5 | 61.2 | 238 | 0.182 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 24 of 301 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 49.0 % | 166 | 69.5 | 64.6 | 2726 | 0.017 % |
| agitated | 33.4 % | 140 | 40.5 | 52.3 | 0 | - |
| unknown | 17.6 % | 175 | 19.0 | 22.1 | 185 | 0.127 % |

**Regime**: false changes 52 of 555 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.8 % | 78 | 20.5 | 30.3 | 232 | 0.031 % |
| rising agitated | 16.5 % | 83 | 27.0 | 43.5 | 0 | - |
| choppy calm | 11.5 % | 114 | 19.0 | 22.2 | 2266 | -0.003 % |
| choppy agitated | 6.5 % | 72 | 19.0 | 19.7 | 0 | - |
| falling calm | 26.6 % | 136 | 31.5 | 42.9 | 228 | 0.199 % |
| falling agitated | 10.4 % | 77 | 29.0 | 29.7 | 0 | - |
| unknown | 17.6 % | 175 | 19.0 | 22.1 | 185 | 0.127 % |
