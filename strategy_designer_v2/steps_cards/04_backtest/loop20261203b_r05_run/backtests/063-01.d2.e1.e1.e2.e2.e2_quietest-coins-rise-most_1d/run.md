# Backtest of 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most_1d

- Plan: `../../../../03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 15 | 0.102672 | 101.217 |
| w4 | 2 | 0.230241 | -12.839 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.014594 | -0.325 |
| w11 | 7 | 0.12692 | -15.202 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.074409 | -10.606 |
| w14 | 9 | 0.08964 | 43.353 |
| w15 | 11 | -0.10262 | 56.157 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | -0.159183 | -18.407 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.159236 | -10.628 |
| w23 | 20 | -0.069365 | -20.202 |
| w24 | 12 | 0.037599 | -1.852 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.091155 | -8.304 |
| w28 | 8 | 0.003535 | -2.236 |
| w29 | 12 | 0.002935 | 10.451 |
| w30 | 8 | 0.086227 | 3.075 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 1 | -0.123691 | -9.082 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | 0.026099 | -0.776 |
| w14 | 9 | 0.117709 | 62.981 |
| w15 | 4 | -0.081353 | -1.538 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.063081 | -1.549 |
| w20 | 2 | -0.098493 | -7.618 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.119342 | -21.378 |
| w23 | 6 | -0.053456 | -8.546 |
| w24 | 6 | -0.071326 | -0.951 |
| w25 | 1 | -0.112828 | -4.107 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.153967 | -10.359 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.247704 | 11.472 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.11341 | 2.081 |
| w25 | 5 | 0.171509 | 23.79 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.070399 | 9.789 |
| w30 | 6 | -0.044152 | -16.701 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.243854 | 2.692 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | -0.095531 | -7.474 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.075988 | 2.304 |
| w25 | 0 | 0.152311 | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.033058 | 0.0 |
| w30 | 8 | -0.016884 | -9.726 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 990 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 3 | -0.071284 | -1.071 |
| w15 | 12 | 0.070037 | 59.067 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.024038 | 0.408 |
| w18 | 5 | -0.177093 | -10.883 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.03718 | 0.0 |
| w22 | 0 | 0.06416 | 0.0 |
| w23 | 0 | 0.164778 | 0.0 |
| w24 | 2 | -0.110041 | -4.653 |
| w25 | 1 | -0.107508 | -2.748 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.118369 | -1.922 |
| w30 | 4 | -0.045168 | -13.447 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.07821 | -1.476 |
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

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | 0.20518 | 51.142 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.202245 | 4.184 |
| w19 | 1 | -0.144927 | 1.237 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.15885 | -0.204 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.211746 | -24.154 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.24862 | 50.432 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | -0.098726 | -3.758 |
| w23 | 10 | 0.007358 | 2.745 |
| w24 | 19 | 0.084051 | 56.053 |
| w25 | 7 | -0.246294 | -38.43 |
| w26 | 5 | -0.04099 | -1.947 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.022393 | 18.753 |
| w30 | 1 | -0.067354 | -7.906 |
| w31 | 5 | -0.013362 | 2.194 |
| w32 | 17 | 0.126261 | 14.931 |

- ALGOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.128482 | -14.482 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.099689 | -2.846 |
| w30 | 5 | -0.014239 | -7.944 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 990 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | -0.060824 | -4.871 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.068 | -2.381 |
| w11 | 25 | 0.12712 | 37.088 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.00892 | 7.925 |
| w14 | 8 | 0.142703 | 58.313 |
| w15 | 3 | -0.099774 | -4.122 |
| w16 | 2 | 0.321375 | 10.944 |
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.042692 | -5.938 |
| w19 | 1 | -0.097076 | -10.413 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.062696 | 15.639 |
| w23 | 15 | -0.018955 | -17.814 |
| w24 | 4 | -0.062905 | -1.311 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.0336 | -1.241 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

22646 coin-days, 3053 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 55 of 344 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.7 % | 162 | 37.0 | 51.3 | 2919 | 0.089 % |
| choppy | 23.6 % | 214 | 21.5 | 25.0 | 134 | 0.006 % |
| falling | 39.7 % | 154 | 57.5 | 58.4 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 323 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 166 | 64.5 | 62.7 | 2932 | 0.088 % |
| agitated | 35.9 % | 150 | 45.0 | 54.2 | 0 | - |
| unknown | 18.1 % | 193 | 19.0 | 21.3 | 121 | 0.017 % |

**Regime**: false changes 68 of 602 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.2 % | 91 | 21.0 | 32.8 | 2819 | 0.087 % |
| rising agitated | 17.4 % | 100 | 27.0 | 39.4 | 0 | - |
| choppy calm | 11.1 % | 115 | 19.0 | 21.8 | 113 | 0.103 % |
| choppy agitated | 8.5 % | 95 | 20.0 | 20.3 | 0 | - |
| falling calm | 21.7 % | 115 | 32.0 | 42.8 | 0 | - |
| falling agitated | 10.0 % | 79 | 24.0 | 28.6 | 0 | - |
| unknown | 18.1 % | 193 | 19.0 | 21.3 | 121 | 0.017 % |
