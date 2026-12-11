# Backtest of 101-01.b1_slip-from-high-more-coins_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/101-01.b1_slip-from-high-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | -0.062629 | -10.488 |
| w2 | 12 | 0.041628 | -46.863 |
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

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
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

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 16 | 0.054975 | -11.539 |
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

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | -0.075208 | -11.082 |
| w25 | 2 | -0.106629 | 0.47 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.048238 | 2.243 |
| w30 | 8 | -0.102163 | 11.818 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.026017 | 1.579 |
| w24 | 4 | -0.137978 | -12.287 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.26074 | 4.066 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.00989 | 1.296 |
| w18 | 5 | 0.065086 | 17.713 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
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

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.185566 | 20.224 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.000445 | 10.078 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | 0.042096 | -31.134 |
| w23 | 24 | -0.077591 | -12.029 |
| w24 | 16 | 0.037719 | -78.742 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.148764 | 20.96 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.057023 | 5.437 |
| w30 | 6 | -0.043734 | 15.703 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.115264 | 17.84 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | 0.033171 | -0.029 |
| w11 | 13 | -0.056293 | -21.833 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.124417 | -0.227 |
| w14 | 7 | 0.043211 | 4.785 |
| w15 | 3 | 0.391237 | 26.972 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | 0.119297 | 3.798 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.108863 | -21.684 |
| w25 | 2 | 0.128977 | 1.825 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.050405 | 4.055 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.070691 | -12.192 |
| w30 | 15 | 0.044402 | -6.619 |
| w31 | 1 | 0.139721 | 6.029 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 14 | 0.058594 | -90.565 |
| w5 | 0 | None | 0.0 |
| w6 | 13 | -0.138308 | -77.611 |
| w7 | 5 | 0.109665 | -4.208 |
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

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 16 | -0.021889 | -10.8 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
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

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.042759 | 5.502 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | 0.026153 | 1.883 |
| w15 | 23 | 0.044645 | -96.685 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.037325 | -2.287 |
| w18 | 11 | 0.133864 | 36.839 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.042941 | 0.0 |
| w22 | 0 | 0.029433 | 0.0 |
| w23 | 0 | -0.121393 | 0.0 |
| w24 | 11 | 0.051666 | 7.376 |
| w25 | 3 | 0.059863 | 12.712 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.010303 | 9.837 |
| w30 | 8 | -0.027497 | 5.558 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 4949 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 4242 | -0.236 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 707 | 0.041 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 4329 | -0.205 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 620 | -0.139 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 3755 | -0.245 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 574 | 0.057 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 620 | -0.139 % |
