# Backtest of 097-02_drop-from-recent-peak-extends_1d

- Plan: `../../../../03_test_plan/night20261203_r01_run/plans/097-02_drop-from-recent-peak-extends_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 9 | 0.231037 | 30.701 |
| w16 | 23 | -0.003376 | -57.138 |
| w17 | 14 | -0.018542 | 21.385 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.083658 | -0.016 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.072306 | 3.689 |
| w26 | 2 | 0.033504 | 1.615 |
| w27 | 6 | 0.07466 | 16.365 |
| w28 | 35 | 0.033294 | -12.337 |
| w29 | 8 | -0.04241 | 0.776 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | -0.106248 | -18.07 |
| w15 | 21 | -0.066818 | -45.754 |
| w16 | 22 | 0.012658 | -47.881 |
| w17 | 24 | 0.076186 | 4.838 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 37 | 0.157761 | -10.465 |
| w26 | 20 | -0.05194 | -17.956 |
| w27 | 2 | 0.039297 | 0.651 |
| w28 | 7 | -0.059615 | 26.344 |
| w29 | 7 | 0.04887 | -15.163 |
| w30 | 7 | 0.121313 | 15.907 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 14 | 0.103516 | 34.32 |
| w14 | 9 | -0.09372 | -8.079 |
| w15 | 8 | 0.070623 | 8.815 |
| w16 | 30 | 0.148856 | -38.642 |
| w17 | 7 | 0.164837 | 22.164 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.231466 | 5.705 |
| w26 | 15 | 0.149092 | -12.921 |
| w27 | 17 | 0.141095 | 11.754 |
| w28 | 11 | 0.064126 | 18.345 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | 0.121971 | -28.247 |
| w31 | 14 | 0.161953 | 35.641 |
| w32 | 10 | 0.106879 | -3.028 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.192101 | 36.014 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.059941 | -3.774 |
| w28 | 15 | 0.166199 | 18.776 |
| w29 | 9 | 0.011108 | -3.641 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | -0.001718 | -14.422 |
| w25 | 37 | 0.094792 | -33.979 |
| w26 | 14 | -0.061491 | 4.173 |
| w27 | 2 | 0.080081 | 2.211 |
| w28 | 8 | 0.045554 | 10.233 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | 0.131155 | 11.3 |
| w22 | 4 | -0.111962 | 5.806 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 25 | 0.067132 | -6.696 |
| w26 | 10 | -0.049515 | 6.667 |
| w27 | 11 | 0.116263 | 12.743 |
| w28 | 16 | 0.060376 | 11.371 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | -0.028769 | -2.846 |
| w23 | 7 | 0.024878 | -3.156 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.217292 | 11.617 |
| w26 | 11 | 0.143426 | 20.193 |
| w27 | 29 | 0.075646 | -12.372 |
| w28 | 39 | -0.186085 | -19.354 |
| w29 | 11 | -0.028866 | -18.814 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | -0.104592 | -1.799 |
| w15 | 14 | -0.024094 | -19.075 |
| w16 | 26 | -0.055706 | -58.49 |
| w17 | 10 | 0.183579 | 20.604 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | 0.081451 | -12.328 |
| w27 | 5 | 0.000308 | -0.793 |
| w28 | 24 | -0.030015 | -20.18 |
| w29 | 22 | 0.047483 | 43.318 |
| w30 | 18 | -0.023913 | -12.138 |
| w31 | 15 | 0.267263 | -18.828 |
| w32 | 2 | 0.01748 | -6.155 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | 0.068026 | 9.077 |

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 3 | -0.039378 | -4.854 |
| w4 | 24 | -0.002993 | -14.66 |
| w5 | 38 | 0.029884 | -58.542 |
| w6 | 44 | 0.0707 | -58.516 |
| w7 | 17 | 0.181972 | 33.482 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 24 | 0.073215 | -4.73 |
| w12 | 10 | 0.164087 | 18.701 |
| w13 | 0 | None | 0.0 |
| w14 | 6 | -0.041889 | -0.408 |
| w15 | 0 | None | 0.0 |
| w16 | 33 | 0.08103 | -31.608 |
| w17 | 7 | 0.180729 | 36.464 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 33 | 0.002548 | -52.477 |
| w26 | 24 | -0.002178 | -5.897 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.011587 | -5.025 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 27 | 0.048325 | -2.682 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.105201 | 10.913 |
| w28 | 17 | 0.083014 | -42.974 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.040412 | 0.901 |
| w25 | 36 | 0.111482 | -10.035 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.069958 | 7.848 |
| w28 | 25 | 0.065749 | 10.568 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

23377 coin-days, 4076 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 59 of 366 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 35.4 % | 171 | 35.0 | 48.4 | 3767 | -0.053 % |
| choppy | 23.8 % | 224 | 21.0 | 24.8 | 309 | -0.313 % |
| falling | 40.8 % | 163 | 57.0 | 58.5 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 26 of 334 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.1 % | 174 | 64.5 | 63.2 | 0 | - |
| agitated | 34.9 % | 151 | 45.0 | 54.0 | 3897 | -0.067 % |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 179 | -0.198 % |

**Regime**: false changes 68 of 628 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.4 % | 99 | 22.0 | 31.7 | 0 | - |
| rising agitated | 16.2 % | 99 | 27.0 | 38.3 | 3597 | -0.046 % |
| choppy calm | 11.0 % | 122 | 19.0 | 21.0 | 0 | - |
| choppy agitated | 8.3 % | 97 | 19.0 | 20.0 | 300 | -0.318 % |
| falling calm | 22.7 % | 122 | 31.5 | 43.4 | 0 | - |
| falling agitated | 10.4 % | 80 | 27.0 | 30.3 | 0 | - |
| unknown | 18.0 % | 201 | 19.0 | 21.0 | 179 | -0.198 % |
