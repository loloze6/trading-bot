# Backtest of 034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d

- Plan: `../../../../03_test_plan/loop20261203b_r09_run/plans/034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO as BTCUSD, TRXUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, ATOMUSD, LTCUSD, DOTUSD, BCHUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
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
| w7 | 12 | 0.09044 | 13.104 |
| w8 | 2 | 0.055805 | 1.7 |
| w9 | 0 | None | 0.0 |
| w10 | 24 | -0.000601 | -0.676 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 12 | 0.079813 | 5.201 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 33 | 0.104385 | 10.991 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 34 | 0.086901 | 6.462 |
| w21 | 5 | 0.038987 | 11.441 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.013627 | 1.418 |
| w28 | 2 | 0.024485 | 0.475 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 32 | 0.053193 | 15.659 |
| w32 | 4 | 0.020017 | 1.667 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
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

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.064436 | 0.597 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.047017 | 8.908 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 31 | 0.207694 | 27.888 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 38 | 0.053523 | 1.599 |
| w26 | 13 | 0.177147 | 8.154 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 17 | 0.112845 | 8.008 |
| w32 | 24 | 0.048119 | 12.75 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.048958 | 14.951 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | 0.132679 | 2.122 |
| w29 | 4 | 0.310519 | 14.473 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.033098 | -1.327 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 35 | 0.106088 | -6.842 |
| w27 | 0 | None | 0.0 |
| w28 | 32 | 0.143904 | -0.149 |
| w29 | 1 | -0.121012 | -1.484 |
| w30 | 25 | -0.008426 | 35.087 |
| w31 | 18 | -0.09117 | -22.367 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.019437 | 7.721 |
| w27 | 12 | 0.015646 | 14.155 |
| w28 | 16 | 0.044268 | 2.972 |
| w29 | 3 | -0.081773 | -2.362 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.07222 | 3.139 |
| w27 | 0 | None | 0.0 |
| w28 | 26 | 0.050834 | -10.535 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 4 | 0.080531 | 5.026 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 27 | 0.063925 | -10.443 |
| w27 | 0 | None | 0.0 |
| w28 | 40 | 0.056923 | -9.411 |
| w29 | 13 | -0.079073 | -4.19 |
| w30 | 24 | 0.018195 | -11.884 |
| w31 | 2 | 0.034568 | 5.063 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 21 | -0.029187 | 14.332 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 13 | 0.055596 | 3.114 |
| w14 | 21 | 0.071378 | 8.146 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 26 | 0.100146 | 28.605 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 32 | -0.040286 | 9.636 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.029702 | -3.236 |
| w24 | 17 | 0.05348 | 3.218 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.046988 | -0.613 |
| w27 | 12 | -0.106428 | -8.95 |
| w28 | 19 | 0.027692 | -2.706 |
| w29 | 6 | 0.169817 | 12.081 |
| w30 | 22 | 0.036305 | 2.15 |
| w31 | 2 | -0.00635 | -1.058 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.059471 | -8.609 |
| w27 | 0 | None | 0.0 |
| w28 | 40 | 0.049139 | -0.318 |
| w29 | 0 | None | 0.0 |
| w30 | 35 | -0.051142 | -12.187 |
| w31 | 32 | -0.006708 | -1.467 |
| w32 | 2 | 0.06006 | 4.745 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 25 | 0.131708 | 11.351 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | 0.067016 | 22.203 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 49 | 0.019546 | 4.914 |
| w21 | 24 | 0.084175 | 8.525 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.013304 | -0.205 |
| w27 | 19 | -0.077463 | -8.627 |
| w28 | 16 | 0.110763 | 18.153 |
| w29 | 3 | -0.012823 | 1.907 |
| w30 | 0 | None | 0.0 |
| w31 | 27 | 0.050651 | 0.853 |
| w32 | 29 | 0.037364 | 19.772 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 17 | -0.025489 | -11.442 |
| w22 | 13 | 0.008574 | 20.013 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 24 | -0.068058 | -3.017 |
| w27 | 0 | None | 0.0 |
| w28 | 18 | 0.13167 | 3.73 |
| w29 | 15 | -0.089173 | -10.279 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22644 coin-days, 1880 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 42 of 322 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.3 % | 146 | 39.0 | 53.2 | 0 | - |
| choppy | 22.6 % | 197 | 23.0 | 25.9 | 16 | 0.638 % |
| falling | 43.1 % | 165 | 60.0 | 59.2 | 1864 | 0.161 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 28 of 319 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.2 % | 168 | 67.0 | 63.6 | 0 | - |
| agitated | 35.0 % | 151 | 41.0 | 52.5 | 1843 | 0.164 % |
| unknown | 17.8 % | 186 | 19.0 | 21.7 | 37 | 0.225 % |

**Regime**: false changes 53 of 585 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.9 % | 84 | 20.0 | 29.5 | 0 | - |
| rising agitated | 17.5 % | 93 | 27.0 | 42.7 | 0 | - |
| choppy calm | 11.6 % | 120 | 19.0 | 22.0 | 0 | - |
| choppy agitated | 6.7 % | 79 | 19.0 | 19.3 | 16 | 0.638 % |
| falling calm | 24.6 % | 129 | 31.0 | 43.2 | 0 | - |
| falling agitated | 10.7 % | 80 | 30.5 | 30.2 | 1827 | 0.160 % |
| unknown | 17.8 % | 186 | 19.0 | 21.7 | 37 | 0.225 % |
