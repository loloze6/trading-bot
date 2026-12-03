# Backtest of 102-02_thinning-pullback-volume-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r05_run/plans/102-02_thinning-pullback-volume-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 23 | 0.053684 | 58.088 |
| w4 | 4 | -0.207045 | -13.475 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.020447 | 2.675 |
| w11 | 4 | 0.171765 | 59.282 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.096019 | -12.29 |
| w14 | 25 | 0.001372 | 15.213 |
| w15 | 24 | 0.028612 | 87.508 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 26 | -0.097705 | -6.764 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 25 | -0.126737 | -14.107 |
| w23 | 47 | -0.025702 | -18.758 |
| w24 | 11 | -0.155704 | 3.66 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.148054 | -5.339 |
| w28 | 8 | -0.059592 | -24.015 |
| w29 | 28 | -0.029064 | 15.843 |
| w30 | 13 | -0.096998 | -16.477 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.067714 | 2.863 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 10 | -0.140169 | -14.0 |
| w14 | 20 | -0.038653 | 37.003 |
| w15 | 11 | 0.155816 | 19.348 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.073784 | -2.031 |
| w20 | 2 | -0.098493 | 0.305 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.095163 | -8.769 |
| w23 | 13 | -0.065628 | -6.969 |
| w24 | 11 | 0.064228 | 6.601 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.050987 | 29.441 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 11 | -0.038683 | 0.471 |
| w25 | 2 | -0.083822 | 17.538 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | -0.017279 | 5.626 |
| w30 | 15 | 0.064733 | -17.266 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.313605 | -8.994 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.079249 | -3.802 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.032123 | 2.557 |
| w25 | 1 | -0.066835 | -7.409 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.025133 | -1.82 |
| w30 | 16 | 0.046154 | -7.328 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 4 | -0.103818 | -8.472 |
| w15 | 12 | -0.030989 | -5.761 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.053141 | 3.643 |
| w18 | 10 | -0.038964 | -4.823 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.019579 | 0.0 |
| w22 | 0 | 0.008724 | 0.0 |
| w23 | 0 | 0.121523 | 0.0 |
| w24 | 22 | -0.189896 | -22.998 |
| w25 | 4 | -0.108438 | -13.788 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.073397 | -20.956 |
| w30 | 11 | -0.077356 | -13.211 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 10 | 0.020359 | -0.291 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.106639 | -16.513 |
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

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 14 | 0.011562 | 21.884 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | 0.260711 | 0.0 |
| w19 | 3 | -0.107174 | -3.968 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.08214 | -7.032 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.026095 | 97.303 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.047291 | -3.633 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 10 | 0.086963 | -9.359 |
| w23 | 16 | 0.032359 | -0.871 |
| w24 | 30 | -0.152474 | -5.731 |
| w25 | 12 | -0.081009 | -17.622 |
| w26 | 5 | -0.039063 | 0.131 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | 0.072557 | 51.494 |
| w30 | 16 | -0.020909 | -16.978 |
| w31 | 6 | -0.071156 | -3.306 |
| w32 | 29 | -0.034782 | -22.03 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.088199 | -3.538 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.081425 | -6.808 |
| w30 | 7 | -0.001345 | -7.772 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 3 | -0.081618 | -0.378 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.00542 | -7.528 |
| w11 | 27 | 0.064001 | 41.473 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.045848 | -18.68 |
| w14 | 21 | -0.031442 | 34.539 |
| w15 | 4 | 0.07215 | 7.675 |
| w16 | 2 | 0.074436 | 59.235 |
| w17 | 0 | None | 0.0 |
| w18 | 42 | -0.180368 | -27.147 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | 0.018122 | 5.849 |
| w23 | 40 | 0.056429 | 3.605 |
| w24 | 10 | -0.163116 | -3.592 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.246912 | -5.455 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23498 coin-days, 1961 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 60 of 362 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.7 % | 166 | 36.0 | 50.6 | 1891 | 0.077 % |
| choppy | 23.9 % | 225 | 21.0 | 24.9 | 70 | 0.490 % |
| falling | 40.4 % | 164 | 56.0 | 57.9 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 334 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 174 | 65.0 | 63.1 | 1908 | 0.083 % |
| agitated | 35.2 % | 154 | 45.0 | 53.8 | 0 | - |
| unknown | 18.0 % | 199 | 19.0 | 21.3 | 53 | 0.385 % |

**Regime**: false changes 72 of 627 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.8 % | 93 | 20.0 | 32.3 | 1842 | 0.067 % |
| rising agitated | 17.0 % | 102 | 27.0 | 39.1 | 0 | - |
| choppy calm | 11.3 % | 124 | 19.0 | 21.5 | 66 | 0.537 % |
| choppy agitated | 8.3 % | 98 | 20.0 | 20.0 | 0 | - |
| falling calm | 22.6 % | 123 | 33.0 | 43.2 | 0 | - |
| falling agitated | 9.9 % | 81 | 26.0 | 28.8 | 0 | - |
| unknown | 18.0 % | 199 | 19.0 | 21.3 | 53 | 0.385 % |
