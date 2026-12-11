# Backtest of 098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade_1d

- Plan: `../../../../03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP as BTCUSD, ADAUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, NEARUSD, INJUSD, BCHUSD, ETHUSD, TRXUSD, XRPUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | 0.001451 | -3.051 |
| w2 | 9 | -0.252219 | -39.086 |
| w3 | 6 | 0.051676 | -3.709 |
| w4 | 2 | -0.215853 | 0.971 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.034986 | -4.657 |
| w15 | 11 | 0.033847 | -6.102 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.085094 | 6.46 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.044678 | 1.032 |
| w23 | 2 | -0.212963 | -5.588 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.215769 | 12.536 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.06852 | 4.813 |
| w30 | 4 | -0.12143 | -8.458 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.013947 | -0.922 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.036088 | -2.68 |
| w23 | 3 | -0.091946 | -5.864 |
| w24 | 2 | 0.048031 | -4.122 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.046548 | -1.863 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | -0.012717 | -2.226 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.113412 | 8.547 |
| w14 | 16 | -0.059148 | -9.187 |
| w15 | 4 | 0.103643 | -1.66 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.208301 | 8.61 |
| w23 | 2 | 0.000825 | 0.48 |
| w24 | 8 | 0.224362 | 12.387 |
| w25 | 1 | 0.017154 | 10.074 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.055123 | -0.501 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 4 | -0.028513 | 2.315 |
| w25 | 1 | 0.025209 | -2.372 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.047093 | 2.089 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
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
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | 0.011741 | 2.497 |
| w18 | 3 | 0.013477 | 8.281 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.194431 | 2.893 |
| w25 | 1 | 0.02157 | 7.927 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.101128 | -3.671 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.307058 | 12.557 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.005191 | 4.974 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.207888 | -17.388 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.189939 | 11.016 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | None | -0.067 |
| w11 | 1 | 0.011664 | -1.44 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.121052 | 7.61 |
| w14 | 2 | 0.048428 | 0.147 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.025187 | -0.806 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.043075 | -0.431 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.02731 | -0.822 |
| w30 | 6 | -0.036814 | -1.903 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 1 | 0.036548 | -1.052 |
| w5 | 0 | None | 0.0 |
| w6 | 7 | -0.265132 | -29.745 |
| w7 | 4 | 0.051609 | -2.655 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | None | -0.027 |
| w11 | 7 | 0.098407 | 0.372 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.055384 | 8.983 |
| w14 | 6 | -0.052443 | -11.73 |
| w15 | 2 | 0.103099 | 0.118 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 17 | -0.001995 | -0.624 |
| w19 | 2 | -0.044188 | 0.019 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | 0.046507 | 5.762 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.042256 | -2.582 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.0553 | -0.083 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 8 | -0.06534 | 2.447 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.17734 | -6.678 |
| w23 | 6 | -0.001911 | -0.471 |
| w24 | 20 | 0.06101 | -0.844 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.036611 | 3.899 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.013274 | -1.32 |
| w30 | 3 | -0.029911 | -0.401 |
| w31 | 1 | None | -0.202 |
| w32 | 12 | 0.123322 | 9.085 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 1 | 0.025184 | 0.692 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.036668 | -1.456 |
| w15 | 1 | 0.024955 | 0.891 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.128269 | 4.981 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.0177 | 0.0 |
| w22 | 0 | 0.048477 | 0.0 |
| w23 | 0 | -0.064 | 0.0 |
| w24 | 4 | 0.143201 | 8.319 |
| w25 | 1 | 0.017001 | 6.257 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.099431 | -0.641 |
| w30 | 3 | -0.01342 | 2.039 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

27028 coin-days, 435 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 391 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 38.7 % | 194 | 39.0 | 54.0 | 434 | 0.002 % |
| choppy | 21.8 % | 238 | 21.0 | 24.7 | 1 | 0.169 % |
| falling | 39.5 % | 181 | 50.0 | 59.0 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 31 of 396 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 205 | 63.0 | 62.1 | 434 | -0.003 % |
| agitated | 34.0 % | 179 | 42.0 | 51.3 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 1 | 2.414 % |

**Regime**: false changes 63 of 710 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 14.7 % | 122 | 22.0 | 32.6 | 433 | -0.003 % |
| rising agitated | 17.2 % | 109 | 33.0 | 42.6 | 0 | - |
| choppy calm | 11.2 % | 146 | 19.0 | 20.7 | 1 | 0.169 % |
| choppy agitated | 6.2 % | 93 | 18.0 | 18.0 | 0 | - |
| falling calm | 21.2 % | 140 | 27.5 | 41.0 | 0 | - |
| falling agitated | 10.6 % | 88 | 29.0 | 32.6 | 0 | - |
| unknown | 18.9 % | 234 | 19.0 | 21.8 | 1 | 2.414 % |
