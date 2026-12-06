# Backtest of 063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues_1d

- Plan: `../../../../03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 41 | 0.078638 | 88.888 |
| w4 | 4 | -0.065316 | -27.799 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.007261 | -5.935 |
| w11 | 8 | 0.143225 | 36.454 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.116397 | -19.741 |
| w14 | 18 | -0.049922 | 32.057 |
| w15 | 40 | 0.009627 | 121.464 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | -0.077218 | -17.131 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 29 | 0.021518 | 24.228 |
| w23 | 38 | -0.090377 | -17.469 |
| w24 | 12 | -0.000725 | 9.811 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.081074 | -7.9 |
| w28 | 14 | -0.0311 | -2.158 |
| w29 | 29 | -0.045463 | 1.015 |
| w30 | 21 | 0.061514 | -7.365 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.121255 | 31.202 |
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
| w13 | 2 | -0.176112 | -18.015 |
| w14 | 22 | -0.134319 | 42.807 |
| w15 | 8 | -0.230162 | -2.71 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.146799 | -8.103 |
| w23 | 10 | -0.088601 | -6.733 |
| w24 | 15 | -0.075375 | -12.893 |
| w25 | 2 | -0.017154 | -19.827 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.151337 | -0.49 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.306366 | 48.636 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 15 | 0.000621 | -2.313 |
| w25 | 5 | 0.071822 | 40.196 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.009363 | 4.097 |
| w30 | 9 | -0.062988 | -12.46 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 2 | -0.196789 | 0.815 |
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
| w22 | 1 | -0.054668 | -3.643 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.174787 | 6.892 |
| w25 | 1 | -0.02157 | -8.94 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.051031 | -0.734 |
| w30 | 14 | 0.078071 | -7.791 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 9 | -0.05484 | -3.215 |
| w15 | 18 | 0.128611 | 214.968 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | None | -0.037 |
| w18 | 14 | -0.259696 | -21.206 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.005816 | 0.0 |
| w22 | 0 | -0.156321 | 0.0 |
| w23 | 0 | -0.020458 | 0.0 |
| w24 | 17 | -0.193063 | -12.511 |
| w25 | 3 | -0.027059 | -12.353 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.034829 | -3.572 |
| w30 | 13 | 0.019544 | 0.014 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 6 | -0.103818 | -13.213 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.164273 | -12.492 |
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
| w14 | 19 | 0.072036 | 35.303 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.320658 | 30.49 |
| w19 | 2 | -0.086932 | -9.499 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.054249 | -2.218 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.037338 | 116.02 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.034373 | 25.436 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | -0.074359 | -4.728 |
| w23 | 25 | -0.113251 | -11.516 |
| w24 | 47 | -0.012665 | 60.439 |
| w25 | 14 | -0.072259 | -15.345 |
| w26 | 11 | 0.035269 | -8.683 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 32 | 0.011557 | 21.257 |
| w30 | 23 | -0.031529 | -18.123 |
| w31 | 10 | -0.044856 | 3.051 |
| w32 | 54 | 0.134205 | -1.859 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.229123 | 24.734 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.138102 | -8.309 |
| w30 | 6 | 0.052301 | -7.741 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | -0.097736 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.032129 | -0.725 |
| w11 | 31 | -0.007935 | 23.03 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.120589 | -16.79 |
| w14 | 18 | 0.083361 | 99.068 |
| w15 | 5 | -0.078416 | -18.616 |
| w16 | 2 | 0.394338 | 41.405 |
| w17 | 0 | None | 0.0 |
| w18 | 32 | -0.001055 | 12.302 |
| w19 | 2 | -0.025612 | -6.604 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 29 | 0.013026 | 13.619 |
| w23 | 30 | -0.133862 | -15.058 |
| w24 | 13 | -0.010237 | 1.902 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.002165 | -0.797 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23498 coin-days, 2846 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 60 of 362 changes (17 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.7 % | 166 | 36.0 | 50.6 | 2769 | 0.213 % |
| choppy | 23.9 % | 225 | 21.0 | 24.9 | 77 | 0.520 % |
| falling | 40.4 % | 164 | 56.0 | 57.9 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 334 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.7 % | 174 | 65.0 | 63.1 | 2762 | 0.202 % |
| agitated | 35.2 % | 154 | 45.0 | 53.8 | 0 | - |
| unknown | 18.0 % | 199 | 19.0 | 21.3 | 84 | 0.873 % |

**Regime**: false changes 72 of 627 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.8 % | 93 | 20.0 | 32.3 | 2693 | 0.196 % |
| rising agitated | 17.0 % | 102 | 27.0 | 39.1 | 0 | - |
| choppy calm | 11.3 % | 124 | 19.0 | 21.5 | 69 | 0.422 % |
| choppy agitated | 8.3 % | 98 | 20.0 | 20.0 | 0 | - |
| falling calm | 22.6 % | 123 | 33.0 | 43.2 | 0 | - |
| falling agitated | 9.9 % | 81 | 26.0 | 28.8 | 0 | - |
| unknown | 18.0 % | 199 | 19.0 | 21.3 | 84 | 0.873 % |
