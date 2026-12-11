# Backtest of 098-02.g1.g1.g1_thin-volume-high-close-fade_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1_thin-volume-high-close-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 17 | -0.000553 | -3.517 |
| w2 | 19 | -0.140176 | -24.404 |
| w3 | 38 | 0.106012 | -9.571 |
| w4 | 6 | 0.01076 | 6.524 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.085692 | -3.488 |
| w11 | 4 | -0.054237 | -3.874 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.050994 | 1.738 |
| w14 | 24 | 0.039806 | -15.736 |
| w15 | 37 | 0.039036 | -22.954 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | 0.010053 | 4.449 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.017899 | -6.206 |
| w23 | 37 | -0.026194 | -4.782 |
| w24 | 15 | -0.06398 | -5.95 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | 0.158503 | 5.843 |
| w28 | 11 | -0.166251 | 0.837 |
| w29 | 20 | -0.006322 | -5.026 |
| w30 | 14 | -0.132181 | -6.501 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | -0.055352 | -3.185 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.132975 | 5.647 |
| w23 | 13 | -0.04642 | -5.291 |
| w24 | 8 | 0.065475 | 0.605 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.048176 | 0.414 |
| w30 | 11 | -0.116775 | -2.609 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 20 | 0.078059 | 4.49 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.209683 | 15.157 |
| w14 | 26 | -0.038013 | -15.135 |
| w15 | 12 | 0.071926 | -2.898 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.017358 | 0.681 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.307941 | 23.691 |
| w23 | 6 | -0.04951 | -2.281 |
| w24 | 24 | 0.165031 | 10.239 |
| w25 | 1 | 0.017154 | 11.133 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.083131 | 6.138 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.185131 | -14.525 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | 0.159334 | 5.272 |
| w25 | 1 | 0.025209 | -2.064 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.060163 | 0.594 |
| w30 | 14 | -0.047906 | 0.717 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.097021 | -3.324 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.313605 | 5.444 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.04997 | 3.633 |
| w18 | 4 | 0.010806 | 6.689 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.028382 | 1.701 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | 0.180095 | 4.529 |
| w25 | 1 | 0.02157 | 7.948 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.062556 | 0.433 |
| w30 | 15 | -0.11416 | -5.53 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.205582 | 13.087 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.008322 | 5.429 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | 0.125519 | 4.725 |
| w23 | 20 | -0.023023 | 3.072 |
| w24 | 26 | 0.089147 | -17.337 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.162117 | 11.036 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.124492 | 4.414 |
| w30 | 9 | -0.075297 | -2.675 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.026535 | -2.697 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 2 | 0.028057 | 0.568 |
| w11 | 17 | 0.099113 | 1.931 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.067511 | 0.709 |
| w14 | 6 | 0.110429 | 4.809 |
| w15 | 1 | 0.181294 | 14.275 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | 0.055782 | 4.067 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.020825 | -19.118 |
| w25 | 1 | 0.057994 | 6.693 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.128056 | 3.541 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.034975 | -6.853 |
| w30 | 17 | 0.053722 | 6.474 |
| w31 | 1 | 0.034074 | 5.781 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 3 | 0.04684 | -0.834 |
| w5 | 0 | None | 0.0 |
| w6 | 21 | -0.181898 | -33.965 |
| w7 | 12 | -0.049012 | 0.286 |
| w8 | 1 | 0.097736 | 0.702 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.040688 | 2.008 |
| w11 | 47 | 0.045476 | -1.148 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.0548 | 4.847 |
| w14 | 21 | 0.123584 | -6.729 |
| w15 | 2 | 0.083938 | 0.167 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 39 | 0.024542 | -0.43 |
| w19 | 2 | -0.018472 | 0.019 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | 0.18065 | 15.816 |
| w23 | 29 | -0.054712 | -6.047 |
| w24 | 10 | -0.002596 | -5.403 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.028281 | 3.839 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 29 | -0.045504 | 4.438 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.029943 | -1.48 |
| w23 | 28 | 0.062791 | -6.455 |
| w24 | 47 | 0.141478 | -7.677 |
| w25 | 9 | 0.096379 | 24.405 |
| w26 | 11 | -0.014396 | 8.184 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | 0.018914 | -17.15 |
| w30 | 15 | -0.005387 | 3.283 |
| w31 | 9 | 0.047994 | -0.503 |
| w32 | 47 | 0.01753 | -16.502 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 11 | -0.021457 | -0.987 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 12 | 0.014052 | -1.996 |
| w15 | 16 | 0.061341 | 10.797 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.041792 | -1.045 |
| w18 | 16 | 0.09829 | 19.252 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.015252 | 0.0 |
| w22 | 0 | 0.06865 | 0.0 |
| w23 | 0 | -0.101429 | 0.0 |
| w24 | 21 | 0.084045 | 7.325 |
| w25 | 2 | 0.030281 | 7.984 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.002307 | -0.286 |
| w30 | 12 | -0.027476 | 5.634 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 1895 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 1884 | 0.028 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 11 | -0.354 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 1887 | 0.023 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 8 | 0.670 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 1876 | 0.025 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 11 | -0.354 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 8 | 0.670 % |
