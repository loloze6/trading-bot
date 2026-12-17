# Backtest of 133-03.g1.b1_choppy-fall-rebound-more-coins_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/133-03.g1.b1_choppy-fall-rebound-more-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 19 | 0.055175 | 4.558 |
| w8 | 9 | -0.078411 | -12.067 |
| w9 | 26 | -0.09453 | -19.788 |
| w10 | 0 | None | 0.0 |
| w11 | 16 | 0.060797 | 5.045 |
| w12 | 0 | None | 0.0 |
| w13 | 16 | -0.087664 | -23.472 |
| w14 | 6 | 0.11645 | 11.116 |
| w15 | 6 | 0.016801 | 1.357 |
| w16 | 16 | -0.057693 | 1.31 |
| w17 | 14 | 0.139247 | 25.401 |
| w18 | 35 | 0.076284 | -2.067 |
| w19 | 5 | -0.004789 | -1.621 |
| w21 | 6 | -0.020927 | 1.739 |
| w22 | 34 | 0.123085 | 40.828 |
| w23 | 0 | None | 0.0 |
| w24 | 24 | 0.026458 | 14.657 |
| w25 | 34 | 0.092206 | 18.105 |
| w26 | 15 | -0.054725 | -7.619 |
| w27 | 33 | -0.018948 | 29.541 |
| w28 | 8 | 0.184219 | 10.029 |
| w29 | 12 | -0.094251 | -11.249 |
| w30 | 15 | -0.011095 | -9.081 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.012052 | -1.393 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 14 | 0.003983 | -13.856 |
| w14 | 6 | -0.068584 | -7.226 |
| w15 | 4 | 0.300707 | 27.851 |
| w16 | 4 | -0.042592 | -1.988 |
| w17 | 24 | -0.004003 | 3.712 |
| w18 | 8 | 0.029878 | 4.498 |
| w19 | 37 | 0.141975 | 3.362 |
| w20 | 0 | None | 0.0 |
| w21 | 31 | -0.03956 | -14.983 |
| w22 | 27 | 0.05076 | 3.776 |
| w23 | 8 | 0.110097 | 2.422 |
| w24 | 12 | -0.002293 | 0.749 |
| w25 | 10 | -0.127386 | -12.012 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.217423 | 21.1 |
| w28 | 9 | -0.043955 | -7.917 |
| w29 | 20 | -0.054017 | -14.058 |
| w30 | 15 | 0.057288 | -3.528 |
| w31 | 0 | None | 0.0 |
| w32 | 19 | -0.158614 | -33.144 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 19 | 0.049851 | 12.527 |
| w7 | 22 | 0.188741 | 18.359 |
| w8 | 9 | 0.023348 | -1.195 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 24 | 0.104368 | 11.839 |
| w12 | 0 | None | 0.0 |
| w13 | 25 | 0.008725 | 3.812 |
| w14 | 12 | 0.12896 | 19.367 |
| w15 | 32 | 0.176374 | 31.704 |
| w16 | 10 | -0.009455 | 4.001 |
| w17 | 21 | 0.152423 | 19.508 |
| w18 | 21 | -0.043309 | -12.369 |
| w19 | 28 | -0.036863 | -7.538 |
| w20 | 6 | 0.086652 | 5.234 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | 0.192375 | 32.231 |
| w25 | 40 | 0.067703 | -1.019 |
| w26 | 21 | -0.014823 | -2.113 |
| w27 | 22 | -0.058567 | -4.425 |
| w28 | 10 | 0.019193 | -1.265 |
| w29 | 43 | 0.031716 | 6.273 |
| w30 | 1 | -0.014205 | 0.572 |
| w31 | 26 | -0.017001 | -7.341 |
| w32 | 22 | 0.163913 | 32.248 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | 0.166652 | 19.07 |
| w23 | 40 | 0.108151 | 8.288 |
| w24 | 13 | 0.22966 | 40.821 |
| w25 | 17 | 0.028637 | -2.21 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.05439 | 4.291 |
| w28 | 11 | -0.016496 | -5.195 |
| w29 | 16 | -0.072709 | -9.531 |
| w30 | 10 | 0.045993 | 0.597 |
| w31 | 0 | None | 0.0 |
| w32 | 17 | 0.025096 | -0.975 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | 0.138055 | 15.344 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.281191 | 58.538 |
| w23 | 20 | -0.050533 | -13.906 |
| w24 | 8 | 0.04802 | 12.682 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.071147 | 2.768 |
| w27 | 5 | 0.065399 | 6.328 |
| w28 | 11 | -0.144236 | -17.075 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | 0.064207 | -2.349 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 22 | 0.006132 | 9.922 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.072054 | 7.904 |
| w18 | 19 | -0.047534 | -12.202 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 22 | -0.001602 | -1.907 |
| w22 | 28 | 0.053109 | 9.232 |
| w23 | 24 | -0.105815 | -19.057 |
| w24 | 9 | 0.033113 | 9.479 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | -0.097816 | -22.898 |
| w27 | 6 | -0.015414 | 4.471 |
| w28 | 8 | -0.008181 | -4.248 |
| w29 | 16 | -0.00352 | -0.438 |
| w30 | 11 | 0.012775 | -2.822 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.014258 | -3.083 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 13 | 0.08686 | 13.96 |
| w18 | 24 | 0.033092 | 0.959 |
| w19 | 1 | -0.033018 | -0.404 |
| w20 | 46 | 0.235129 | 43.075 |
| w21 | 3 | -0.073617 | -4.356 |
| w22 | 20 | 0.177225 | 30.212 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.063718 | 3.658 |
| w26 | 28 | 0.085169 | 18.94 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.197427 | 11.136 |
| w31 | 21 | -0.142383 | -16.13 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 4 | -0.037134 | -4.149 |
| w24 | 6 | 0.095689 | 21.122 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | -0.044925 | -17.509 |
| w27 | 13 | 0.021184 | 3.82 |
| w28 | 18 | -0.066523 | -17.194 |
| w29 | 18 | -0.001223 | -3.766 |
| w30 | 25 | -0.104914 | -19.772 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | 0.051827 | 29.027 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | 0.254027 | 27.682 |
| w2 | 19 | 0.07799 | 6.283 |
| w3 | 26 | 0.070985 | 18.72 |
| w4 | 41 | -0.030909 | 7.408 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 15 | 0.050952 | 5.986 |
| w8 | 9 | -0.096925 | -16.065 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | 0.128001 | 15.827 |
| w11 | 8 | -0.038954 | -4.441 |
| w12 | 0 | None | 0.0 |
| w13 | 21 | 0.039273 | -4.584 |
| w14 | 7 | 0.133453 | 14.958 |
| w15 | 26 | 0.056909 | 22.022 |
| w16 | 0 | None | 0.0 |
| w17 | 18 | 0.030535 | 0.624 |
| w18 | 27 | -0.080122 | -21.516 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | -0.002546 | -6.648 |
| w22 | 8 | 0.217256 | 21.838 |
| w23 | 36 | -0.039374 | -9.07 |
| w24 | 11 | 0.021531 | 1.579 |
| w25 | 18 | 0.045402 | 0.766 |
| w26 | 8 | -0.000855 | -4.94 |
| w27 | 16 | -0.042386 | -5.236 |
| w28 | 8 | 0.085983 | 5.256 |
| w29 | 18 | 0.004354 | 1.93 |
| w30 | 22 | -0.037257 | -11.016 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.065745 | -8.731 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.094254 | -19.18 |
| w19 | 11 | -0.051476 | -8.067 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | -0.065577 | -11.357 |
| w22 | 29 | 0.117489 | 25.949 |
| w23 | 31 | -0.096971 | -19.256 |
| w24 | 17 | 0.029533 | 9.036 |
| w25 | 10 | 0.119878 | 6.1 |
| w26 | 36 | -0.093771 | -9.359 |
| w27 | 1 | 0.157501 | 10.029 |
| w28 | 14 | 0.116792 | 9.211 |
| w29 | 20 | 0.096009 | 21.317 |
| w30 | 11 | -0.002418 | -5.852 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.003539 | 0.371 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 17 | 0.054932 | -0.172 |
| w14 | 4 | -0.023492 | -0.11 |
| w15 | 15 | 0.078729 | 15.261 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.045438 | 6.412 |
| w18 | 10 | -0.058676 | -18.456 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 34 | 0.034281 | 12.827 |
| w23 | 16 | -0.036933 | -11.869 |
| w24 | 6 | -0.017705 | 1.886 |
| w25 | 12 | 0.044576 | 1.355 |
| w26 | 4 | -0.019535 | -1.693 |
| w27 | 3 | -0.032153 | -0.274 |
| w28 | 25 | 0.047828 | 4.782 |
| w29 | 26 | -0.018444 | -3.558 |
| w30 | 6 | 0.003362 | -5.604 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.032129 | -4.291 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 22 | 0.219033 | 26.987 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.137391 | 12.316 |
| w11 | 0 | None | 0.0 |
| w12 | 24 | 0.096604 | 9.418 |
| w13 | 20 | 0.143037 | 19.904 |
| w14 | 7 | -0.14299 | -3.105 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 23 | 0.175176 | 30.957 |
| w18 | 21 | 0.030641 | 1.697 |
| w19 | 7 | -0.044935 | -4.882 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.072442 | 13.92 |
| w23 | 7 | -0.154015 | -14.037 |
| w24 | 13 | -0.012846 | 4.154 |
| w25 | 0 | None | 0.0 |
| w26 | 28 | 0.01782 | -2.373 |
| w27 | 19 | -0.057804 | 0.728 |
| w28 | 20 | 0.245056 | 32.963 |
| w29 | 3 | -0.017579 | -0.417 |
| w30 | 17 | -0.140957 | -24.978 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.068185 | 4.503 |


## The regime (common/regime.md, A regime's measures)

29578 coin-days, 3184 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 468 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.0 % | 209 | 37.0 | 48.1 | 0 | - |
| choppy | 23.4 % | 282 | 21.5 | 24.5 | 3184 | 0.232 % |
| falling | 42.6 % | 220 | 47.0 | 57.3 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 218 | 63.0 | 61.3 | 1459 | 0.240 % |
| agitated | 31.1 % | 177 | 41.0 | 52.0 | 924 | 0.221 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 801 | 0.230 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 0 | - |
| rising agitated | 15.9 % | 115 | 28.0 | 40.8 | 0 | - |
| choppy calm | 11.1 % | 154 | 19.0 | 21.2 | 1459 | 0.240 % |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 924 | 0.221 % |
| falling calm | 23.6 % | 170 | 27.5 | 41.0 | 0 | - |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 0 | - |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 801 | 0.230 % |
