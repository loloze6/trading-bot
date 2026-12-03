# Backtest of 081-02_falling-calm-decline-depth-high-close-fade_1d

- Plan: `../../../../03_test_plan/night20261203_r04_run/plans/081-02_falling-calm-decline-depth-high-close-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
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
| w8 | 20 | 0.006052 | 0.477 |
| w9 | 30 | 0.004673 | 14.058 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 11 | -0.025585 | -1.343 |
| w13 | 5 | -0.014362 | -2.928 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 24 | -0.098454 | -9.049 |
| w20 | 3 | 0.047388 | 2.854 |
| w21 | 14 | -0.035608 | -2.205 |
| w22 | 4 | 0.021137 | -1.375 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.100862 | 1.303 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.14325 | -13.758 |
| w31 | 1 | 0.094072 | -0.25 |
| w32 | 15 | -0.067512 | -8.9 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 8 | -0.110783 | -9.647 |
| w19 | 36 | -0.129326 | -10.406 |
| w20 | 1 | 0.02495 | 1.02 |
| w21 | 35 | -0.000378 | 8.143 |
| w22 | 7 | -0.113487 | -9.618 |
| w23 | 7 | -0.022712 | -0.435 |
| w24 | 11 | 0.045798 | -8.107 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.022176 | 2.195 |
| w27 | 5 | 0.019225 | -2.27 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.186265 | -28.442 |
| w30 | 7 | 0.028401 | 11.37 |
| w31 | 11 | 0.023612 | 0.746 |
| w32 | 25 | -0.130539 | -22.173 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 16 | -0.113349 | -8.446 |
| w13 | 8 | -0.112799 | -18.13 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.033742 | -5.627 |
| w19 | 14 | -0.028585 | -5.938 |
| w20 | 0 | None | 0.0 |
| w21 | 18 | 0.014894 | -1.221 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.298155 | -16.084 |
| w24 | 13 | -0.025962 | -8.79 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 11 | -0.015242 | -13.368 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | 0.030219 | 8.839 |
| w31 | 18 | 0.051804 | 6.468 |
| w32 | 14 | -0.09457 | -15.78 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 16 | 0.052115 | -16.236 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.092401 | 8.505 |
| w27 | 14 | 0.012492 | -2.77 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.156328 | -22.155 |
| w30 | 15 | 0.114375 | 32.286 |
| w31 | 3 | 0.057702 | 2.288 |
| w32 | 19 | 0.007198 | -1.893 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | 0.019688 | 0.122 |
| w22 | 3 | -0.030649 | -2.462 |
| w23 | 23 | -0.015554 | -0.802 |
| w24 | 19 | 0.03387 | -8.276 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.273749 | -16.434 |
| w30 | 11 | 0.040142 | 8.297 |
| w31 | 32 | -0.066126 | -9.268 |
| w32 | 25 | -0.104596 | -15.272 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 20 | 0.066798 | -12.364 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.054346 | 4.616 |
| w27 | 8 | -0.086466 | -7.872 |
| w28 | 1 | 0.070087 | 1.492 |
| w29 | 4 | -0.131736 | -3.456 |
| w30 | 27 | 0.035302 | 13.685 |
| w31 | 26 | 0.019241 | 3.722 |
| w32 | 24 | -0.003956 | -5.135 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 7 | 0.026673 | 1.473 |
| w14 | 6 | -0.036531 | -5.682 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 21 | -0.085924 | -9.341 |
| w21 | 0 | 0.008504 | 0.0 |
| w22 | 0 | -0.074219 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.101704 | -14.147 |
| w26 | 7 | -0.113329 | -12.023 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.180367 | -9.009 |
| w30 | 9 | -0.054363 | -3.259 |
| w31 | 3 | 0.090152 | 5.191 |
| w32 | 27 | -0.13815 | -34.092 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | 0.017474 | 1.677 |
| w22 | 17 | 0.042486 | 0.423 |
| w23 | 39 | -0.046017 | -0.443 |
| w24 | 18 | 0.043894 | -11.049 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.084566 | 4.253 |
| w27 | 17 | 0.033612 | -7.996 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.190999 | -26.827 |
| w30 | 15 | -0.000169 | 4.93 |
| w31 | 32 | -0.039545 | -10.188 |
| w32 | 11 | -0.036202 | -5.716 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 1 | 0.139031 | 2.8 |
| w27 | 2 | 0.154068 | 2.437 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.163994 | -2.348 |
| w30 | 0 | None | 0.0 |
| w31 | 23 | 0.00691 | -1.362 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | 0.044917 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | -0.080036 | -3.323 |
| w8 | 30 | 0.021901 | 12.669 |
| w9 | 33 | -0.021914 | 3.483 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 31 | 0.015647 | 4.556 |
| w13 | 5 | 0.034031 | 2.641 |
| w14 | 6 | 0.047134 | 0.811 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.025414 | 0.648 |
| w19 | 34 | -0.116372 | -11.429 |
| w20 | 5 | 0.139955 | 16.324 |
| w21 | 14 | 0.010281 | -2.885 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.152554 | 0.0 |
| w25 | 6 | -0.032526 | -4.871 |
| w26 | 10 | 0.078518 | 6.494 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.144959 | -9.409 |
| w30 | 0 | None | 0.0 |
| w31 | 21 | -0.082789 | -4.208 |
| w32 | 25 | -0.070484 | -13.196 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 6 | 0.068484 | 4.667 |
| w20 | 22 | 0.038176 | 8.836 |
| w21 | 10 | 0.005397 | -0.646 |
| w22 | 5 | -0.107145 | -6.793 |
| w23 | 31 | -0.060421 | -4.915 |
| w24 | 18 | 0.016237 | -16.457 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.095236 | 16.269 |
| w27 | 6 | -0.018028 | -6.576 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.229859 | -26.111 |
| w30 | 0 | None | 0.0 |
| w31 | 29 | -0.062381 | -14.323 |
| w32 | 19 | -0.014807 | -7.713 |


## The regime (common/regime.md, A regime's measures)

22763 coin-days, 2161 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 342 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.1 % | 146 | 37.5 | 48.5 | 0 | - |
| choppy | 23.7 % | 210 | 22.0 | 25.7 | 0 | - |
| falling | 45.2 % | 173 | 60.0 | 59.5 | 2161 | -0.132 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 30 of 326 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 48.1 % | 173 | 67.0 | 63.2 | 2161 | -0.132 % |
| agitated | 34.1 % | 148 | 40.0 | 52.4 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 0 | - |

**Regime**: false changes 64 of 608 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.0 % | 86 | 19.5 | 26.5 | 0 | - |
| rising agitated | 16.3 % | 86 | 28.0 | 43.2 | 0 | - |
| choppy calm | 12.2 % | 125 | 19.0 | 22.2 | 0 | - |
| choppy agitated | 7.2 % | 82 | 19.0 | 20.1 | 0 | - |
| falling calm | 25.9 % | 141 | 29.0 | 41.8 | 2161 | -0.132 % |
| falling agitated | 10.5 % | 83 | 29.0 | 28.9 | 0 | - |
| unknown | 17.9 % | 192 | 19.0 | 21.2 | 0 | - |
