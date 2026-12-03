# Backtest of 101-01_slip-from-high-weeks-decline_1d

- Plan: `../../../../03_test_plan/night20261203_r03_run/plans/101-01_slip-from-high-weeks-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM as BTCUSD, TRXUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AAVEUSD, INJUSD, ADAUSD, ETHUSD, ZECUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 12 | -0.129965 | -71.804 |
| w4 | 1 | 0.250575 | 16.717 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.00086 | -1.941 |
| w11 | 5 | -0.154041 | -41.107 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.063979 | 38.849 |
| w14 | 10 | -0.03124 | -30.256 |
| w15 | 19 | 0.089385 | -69.467 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | 0.12657 | 43.205 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.003775 | -29.293 |
| w23 | 38 | 0.024008 | -9.734 |
| w24 | 11 | -0.178695 | -41.066 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.05753 | 0.219 |
| w28 | 14 | -0.133152 | -6.247 |
| w29 | 9 | 0.0427 | -11.477 |
| w30 | 19 | -0.04988 | -5.475 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | 0.111174 | 1.891 |
| w23 | 15 | 0.026624 | 0.821 |
| w24 | 16 | -0.080809 | -48.663 |
| w25 | 17 | 0.138982 | 2.578 |
| w26 | 13 | 0.177426 | -21.405 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.026069 | -33.069 |
| w30 | 14 | -0.016181 | 21.322 |
| w31 | 8 | 0.023415 | -4.523 |
| w32 | 19 | 0.122191 | -10.005 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 7 | 0.096555 | 51.148 |
| w14 | 5 | -0.160448 | -54.468 |
| w15 | 8 | -0.002684 | -10.711 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.062871 | 4.664 |
| w20 | 2 | 0.098493 | 10.48 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | 0.03269 | 16.742 |
| w23 | 11 | 0.01421 | 17.003 |
| w24 | 6 | -0.052977 | 0.422 |
| w25 | 3 | 0.120038 | 15.039 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.15167 | 11.357 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.067285 | -2.248 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.005225 | 2.61 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.015422 | 6.394 |
| w30 | 4 | -0.070864 | 12.224 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.143249 | -8.516 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | -0.073454 | -39.496 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.090657 | 12.808 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.004882 | -14.035 |
| w25 | 1 | 0.133559 | 4.971 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.019377 | 0.809 |
| w30 | 9 | -0.057124 | 2.888 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 11 | -0.106807 | -16.923 |
| w25 | 6 | -0.371214 | -18.719 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.034216 | -33.853 |
| w30 | 14 | -0.063251 | 15.453 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.148764 | 20.96 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.057023 | 5.437 |
| w30 | 6 | -0.043734 | 15.703 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.115264 | 17.84 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 22 | -0.070407 | 31.695 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.065633 | 4.01 |
| w23 | 5 | 0.004184 | 28.403 |
| w24 | 10 | -0.208932 | -59.601 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.036198 | 1.766 |
| w30 | 8 | -0.081291 | 15.132 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | 0.058954 | 3.384 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.020702 | -0.006 |
| w11 | 21 | 0.018912 | -51.306 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.041056 | 56.021 |
| w14 | 13 | -0.05396 | -64.378 |
| w15 | 7 | 0.150059 | -4.366 |
| w16 | 3 | -0.074436 | -16.799 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | -0.08611 | -7.152 |
| w19 | 3 | 0.100302 | 32.721 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.030947 | -41.268 |
| w23 | 34 | -0.068815 | -2.124 |
| w24 | 8 | -0.06943 | -20.66 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.063508 | -3.102 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | -0.008577 | -47.986 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.378028 | -12.039 |
| w19 | 4 | 0.10381 | 4.954 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.156603 | 14.01 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.017431 | -74.85 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.03286 | 4.384 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 8 | 0.031992 | 6.926 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | 0.034514 | 5.577 |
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


## The regime (common/regime.md, A regime's measures)

22404 coin-days, 3797 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 57 of 346 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.0 % | 154 | 36.5 | 51.0 | 3207 | -0.187 % |
| choppy | 23.2 % | 214 | 21.0 | 24.3 | 590 | 0.048 % |
| falling | 41.7 % | 162 | 56.0 | 57.7 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 325 changes (10 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.5 % | 165 | 64.0 | 63.1 | 3348 | -0.173 % |
| agitated | 34.8 % | 145 | 45.0 | 53.8 | 0 | - |
| unknown | 18.8 % | 199 | 19.0 | 21.1 | 449 | 0.014 % |

**Regime**: false changes 71 of 604 changes (12 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.2 % | 88 | 22.5 | 33.6 | 2872 | -0.211 % |
| rising agitated | 15.8 % | 90 | 27.0 | 39.4 | 0 | - |
| choppy calm | 11.1 % | 114 | 19.0 | 21.8 | 476 | 0.057 % |
| choppy agitated | 7.9 % | 92 | 19.0 | 19.3 | 0 | - |
| falling calm | 22.2 % | 120 | 28.5 | 41.4 | 0 | - |
| falling agitated | 11.0 % | 85 | 22.0 | 29.1 | 0 | - |
| unknown | 18.8 % | 199 | 19.0 | 21.1 | 449 | 0.014 % |
