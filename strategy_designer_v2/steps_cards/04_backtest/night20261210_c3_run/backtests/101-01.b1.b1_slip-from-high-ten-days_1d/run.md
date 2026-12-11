# Backtest of 101-01.b1.b1_slip-from-high-ten-days_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/101-01.b1.b1_slip-from-high-ten-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | -0.062629 | -8.737 |
| w2 | 19 | 0.041628 | -26.228 |
| w3 | 30 | -0.129965 | -50.296 |
| w4 | 1 | 0.250575 | 27.455 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.00086 | -1.941 |
| w11 | 8 | -0.154041 | -43.874 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.063979 | 17.985 |
| w14 | 17 | -0.03124 | -17.193 |
| w15 | 36 | 0.089385 | -45.276 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | 0.12657 | 23.563 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | -0.003775 | -23.638 |
| w23 | 46 | 0.024008 | 19.506 |
| w24 | 16 | -0.178695 | -29.288 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.05753 | -0.512 |
| w28 | 18 | -0.133152 | -11.321 |
| w29 | 25 | 0.0427 | -4.15 |
| w30 | 22 | -0.04988 | -19.376 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 29 | -0.070407 | 16.48 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.065633 | 3.003 |
| w23 | 18 | 0.004184 | 35.42 |
| w24 | 12 | -0.208932 | -38.312 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.036198 | 1.766 |
| w30 | 19 | -0.081291 | -0.508 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 25 | 0.054975 | -3.071 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.096555 | 21.678 |
| w14 | 14 | -0.160448 | -41.281 |
| w15 | 12 | -0.002684 | -6.891 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.062871 | 4.664 |
| w20 | 2 | 0.098493 | 21.416 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.03269 | 5.671 |
| w23 | 12 | 0.01421 | 4.763 |
| w24 | 21 | -0.052977 | -8.035 |
| w25 | 3 | 0.120038 | 19.692 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.15167 | 18.068 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.067285 | -11.747 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 16 | -0.075208 | -11.338 |
| w25 | 2 | -0.106629 | -2.164 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.048238 | 2.243 |
| w30 | 18 | -0.102163 | -5.611 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.026017 | 10.746 |
| w24 | 4 | -0.137978 | -5.23 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.26074 | 2.233 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.00989 | 1.293 |
| w18 | 5 | 0.065086 | 7.624 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.090657 | 11.329 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.004882 | -6.008 |
| w25 | 1 | 0.133559 | 5.476 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.019377 | 0.809 |
| w30 | 17 | -0.057124 | -5.952 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.185566 | 19.217 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.000445 | 2.773 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 11 | 0.042096 | -13.153 |
| w23 | 31 | -0.077591 | -7.338 |
| w24 | 25 | 0.037719 | -55.194 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.148764 | 13.733 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.057023 | 5.437 |
| w30 | 12 | -0.043734 | -9.087 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.115264 | 17.84 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | 0.033171 | -0.029 |
| w11 | 19 | -0.056293 | -13.97 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.124417 | -2.194 |
| w14 | 9 | 0.043211 | 4.265 |
| w15 | 3 | 0.391237 | 22.156 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | 0.119297 | 8.512 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | -0.108863 | -27.82 |
| w25 | 2 | 0.128977 | -0.545 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.050405 | 1.868 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.070691 | -19.727 |
| w30 | 24 | 0.044402 | -4.846 |
| w31 | 1 | 0.139721 | 15.307 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 19 | 0.058594 | -80.443 |
| w5 | 0 | None | 0.0 |
| w6 | 23 | -0.138308 | -59.246 |
| w7 | 10 | 0.109665 | -6.353 |
| w8 | 2 | 0.058954 | 3.549 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.020702 | -0.006 |
| w11 | 39 | 0.018912 | -35.04 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.041056 | 4.79 |
| w14 | 19 | -0.05396 | -39.936 |
| w15 | 8 | 0.150059 | -13.69 |
| w16 | 3 | -0.074436 | -16.199 |
| w17 | 0 | None | 0.0 |
| w18 | 33 | -0.08611 | -19.0 |
| w19 | 3 | 0.100302 | 10.132 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.030947 | -20.792 |
| w23 | 48 | -0.068815 | 7.834 |
| w24 | 11 | -0.06943 | -11.917 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.063508 | -9.141 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 21 | -0.021889 | 2.932 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.111174 | 4.882 |
| w23 | 21 | 0.026624 | -0.582 |
| w24 | 46 | -0.080809 | -53.916 |
| w25 | 14 | 0.138982 | 11.454 |
| w26 | 13 | 0.177426 | 3.954 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | 0.026069 | -25.877 |
| w30 | 28 | -0.016181 | 6.186 |
| w31 | 13 | 0.023415 | -3.925 |
| w32 | 45 | 0.122191 | -16.846 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 6 | -0.042759 | -0.165 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | 0.026153 | 1.883 |
| w15 | 23 | 0.044645 | -48.315 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.037325 | -2.287 |
| w18 | 9 | 0.133864 | 26.555 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.042941 | 0.0 |
| w22 | 0 | 0.029433 | 0.0 |
| w23 | 0 | -0.121393 | 0.0 |
| w24 | 21 | 0.051666 | 3.478 |
| w25 | 4 | 0.059863 | 1.95 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.010303 | -1.152 |
| w30 | 20 | -0.027497 | 5.075 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 4200 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 3900 | -0.169 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 300 | 0.016 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 3961 | -0.145 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 239 | -0.349 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 3701 | -0.152 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 260 | -0.044 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 239 | -0.349 % |
