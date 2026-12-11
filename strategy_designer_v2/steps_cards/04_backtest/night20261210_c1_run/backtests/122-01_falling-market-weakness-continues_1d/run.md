# Backtest of 122-01_falling-market-weakness-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c1_run/plans/122-01_falling-market-weakness-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH as XRPUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, BTCUSD, AVAXUSD, TRXUSD, BCHUSD, LTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | -0.167378 | -19.993 |
| w8 | 31 | -0.100164 | -6.397 |
| w9 | 14 | -0.074464 | -33.755 |
| w10 | 16 | -0.058548 | -3.482 |
| w11 | 13 | -0.026462 | -18.472 |
| w12 | 32 | -0.043969 | 2.215 |
| w13 | 13 | -0.090451 | -20.095 |
| w14 | 19 | -0.024676 | -8.837 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.046762 | -4.076 |
| w18 | 0 | None | 0.0 |
| w19 | 21 | -0.00393 | 15.355 |
| w21 | 0 | -0.032936 | 0.0 |
| w22 | 6 | 0.0057 | -12.721 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.044022 | -8.0 |
| w26 | 29 | -0.074009 | -35.369 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.072635 | -5.036 |
| w30 | 16 | -0.027151 | 6.795 |
| w31 | 31 | 0.013861 | 15.246 |
| w32 | 38 | 0.092622 | -7.008 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 38 | -0.217028 | -20.085 |
| w13 | 8 | -0.03521 | -14.317 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.160218 | -13.843 |
| w19 | 37 | -0.130746 | -3.361 |
| w20 | 35 | -0.048665 | 9.39 |
| w21 | 41 | -0.13975 | 3.079 |
| w22 | 7 | -0.137119 | -22.524 |
| w23 | 14 | -0.028337 | 4.328 |
| w24 | 17 | 0.072075 | -12.911 |
| w25 | 0 | None | 0.0 |
| w26 | 35 | -0.048865 | -20.192 |
| w27 | 24 | -0.00427 | -51.62 |
| w28 | 5 | -0.047278 | -3.67 |
| w29 | 18 | 0.053909 | -2.375 |
| w30 | 29 | 0.066174 | 40.152 |
| w31 | 27 | -0.090258 | 7.209 |
| w32 | 25 | 0.19375 | 54.801 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 8 | -0.033686 | -2.751 |
| w8 | 28 | -0.026354 | 1.418 |
| w9 | 35 | -0.051198 | 12.668 |
| w10 | 23 | -0.051953 | -13.11 |
| w11 | 12 | -0.039074 | -7.948 |
| w12 | 30 | -0.125501 | -7.778 |
| w13 | 7 | -0.050285 | -24.69 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | -0.057881 | -4.044 |
| w18 | 4 | -0.011006 | -8.18 |
| w19 | 14 | -0.209448 | -30.986 |
| w20 | 25 | 0.015947 | 22.176 |
| w21 | 27 | -0.097337 | 10.119 |
| w22 | 25 | -0.073075 | -8.132 |
| w23 | 36 | -0.080638 | 5.0 |
| w24 | 17 | -0.113278 | -15.538 |
| w25 | 13 | 0.012479 | -5.792 |
| w26 | 11 | -0.072455 | -25.213 |
| w27 | 0 | None | 0.0 |
| w28 | 19 | -0.132387 | -24.706 |
| w29 | 4 | -0.001192 | -4.926 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.150804 | -10.576 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 33 | 0.049319 | 23.528 |
| w21 | 12 | -0.081023 | -10.721 |
| w22 | 3 | -0.001794 | -5.615 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 33 | -0.058039 | -20.869 |
| w27 | 19 | -0.20255 | -34.662 |
| w28 | 22 | -0.075496 | 3.442 |
| w29 | 15 | -0.055039 | -5.672 |
| w30 | 27 | 0.020101 | 26.555 |
| w31 | 28 | -0.013331 | 3.411 |
| w32 | 0 | None | 0.0 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 35 | -0.049598 | 8.291 |
| w19 | 39 | 0.012886 | 14.708 |
| w20 | 34 | 0.092839 | 34.487 |
| w21 | 32 | -0.086142 | 1.635 |
| w22 | 3 | -0.030486 | -11.306 |
| w23 | 26 | -0.04651 | -0.702 |
| w24 | 16 | 0.02897 | -6.871 |
| w25 | 0 | None | 0.0 |
| w26 | 29 | -0.02776 | 10.646 |
| w27 | 22 | -0.096076 | -28.759 |
| w28 | 20 | -0.115782 | -2.033 |
| w29 | 27 | -0.105607 | -7.684 |
| w30 | 27 | 0.010794 | -15.178 |
| w31 | 27 | -0.035531 | 5.646 |
| w32 | 34 | -0.025462 | 9.409 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | 0.002002 | -5.048 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | -0.045904 | 3.538 |
| w19 | 42 | -0.144307 | -11.515 |
| w20 | 31 | -0.037534 | 12.871 |
| w21 | 21 | -0.025608 | -70.092 |
| w22 | 2 | -0.107223 | -3.938 |
| w23 | 17 | -0.121638 | -3.962 |
| w24 | 19 | 0.003811 | -9.826 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.131055 | -18.229 |
| w27 | 5 | -0.028547 | -4.546 |
| w28 | 13 | -0.139489 | -10.6 |
| w29 | 13 | 0.04973 | 0.434 |
| w30 | 25 | 0.019501 | 19.091 |
| w31 | 29 | -0.027702 | 2.544 |
| w32 | 27 | 0.088563 | 8.795 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | -0.119028 | -7.643 |
| w8 | 28 | -0.042578 | -9.05 |
| w9 | 33 | 0.112071 | 75.855 |
| w10 | 14 | 0.001141 | -1.832 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | -0.165285 | -17.141 |
| w13 | 5 | -0.044025 | -11.686 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | -0.077852 | -10.108 |
| w18 | 0 | None | 0.0 |
| w19 | 32 | -0.168557 | -10.112 |
| w20 | 33 | 0.03174 | 37.914 |
| w21 | 23 | -0.051532 | -15.022 |
| w22 | 5 | 0.00737 | -4.675 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.05526 | -0.859 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.071299 | -3.439 |
| w28 | 2 | -0.034078 | -4.502 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | -0.200228 | -14.31 |
| w31 | 28 | 0.082182 | 34.314 |
| w32 | 28 | 0.153092 | 1.179 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 33 | -0.138977 | -3.966 |
| w22 | 3 | -0.083963 | -17.173 |
| w23 | 27 | -0.073626 | 13.762 |
| w24 | 13 | 0.140009 | -0.691 |
| w25 | 0 | None | 0.0 |
| w26 | 25 | -0.057543 | -4.336 |
| w27 | 17 | -0.067332 | -30.326 |
| w28 | 16 | -0.130593 | -6.671 |
| w29 | 17 | 0.04158 | -1.319 |
| w30 | 23 | 0.001414 | 10.676 |
| w31 | 29 | 0.005699 | 8.109 |
| w32 | 28 | 0.140171 | 27.712 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.038183 | -4.407 |
| w18 | 0 | None | 0.0 |
| w19 | 34 | -0.116188 | -13.105 |
| w20 | 2 | -0.047345 | -0.02 |
| w21 | 24 | -0.00616 | 16.653 |
| w22 | 3 | -0.021235 | -7.695 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | -0.053533 | -1.078 |
| w31 | 8 | -0.038433 | -5.612 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 25 | -0.023548 | 6.027 |
| w9 | 24 | 0.076635 | 26.823 |
| w10 | 13 | 0.035557 | -6.604 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | -0.045745 | -6.152 |
| w13 | 9 | -0.074344 | -14.208 |
| w14 | 16 | -0.058874 | -9.74 |
| w15 | 4 | 0.036027 | -2.81 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.040924 | -4.255 |
| w18 | 19 | -0.147977 | -20.443 |
| w19 | 39 | -0.099412 | -5.913 |
| w20 | 35 | 0.085065 | 50.611 |
| w21 | 35 | -0.223679 | -21.904 |
| w22 | 3 | -0.061554 | -7.437 |
| w23 | 8 | -0.025821 | -56.337 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.046324 | 3.307 |
| w27 | 17 | -0.123429 | -29.383 |
| w28 | 15 | -0.118376 | -13.544 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | -0.081703 | -7.476 |
| w32 | 29 | 0.238221 | 135.68 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.076022 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 21 | -0.227026 | -50.761 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.017636 | -1.186 |
| w8 | 40 | -0.057801 | 15.168 |
| w9 | 36 | 0.029472 | 30.444 |
| w10 | 8 | 0.03737 | -2.521 |
| w11 | 0 | None | 0.0 |
| w12 | 43 | -0.13277 | -6.485 |
| w13 | 7 | -0.054637 | -15.597 |
| w14 | 15 | -0.042198 | -9.585 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | -0.066129 | -5.673 |
| w18 | 5 | -0.044221 | -9.26 |
| w19 | 35 | -0.220543 | -9.172 |
| w20 | 34 | -0.019877 | 21.279 |
| w21 | 16 | -0.07573 | -10.838 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | 0.017344 | 3.134 |
| w24 | 16 | -0.140917 | -12.421 |
| w25 | 7 | 0.017376 | -3.775 |
| w26 | 21 | -0.033233 | 3.865 |
| w27 | 10 | 0.000133 | -10.467 |
| w28 | 10 | -0.059456 | -2.939 |
| w29 | 6 | -0.003392 | -3.221 |
| w30 | 11 | -0.044021 | 0.01 |
| w31 | 29 | 0.027418 | 20.678 |
| w32 | 34 | 0.129313 | 4.027 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 0 | None | 0.0 |
| w3 | 20 | -0.001797 | 15.329 |
| w4 | 2 | -0.003206 | -2.814 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | -0.131838 | -18.004 |
| w8 | 30 | 0.045769 | 23.9 |
| w9 | 34 | 0.038061 | 36.451 |
| w10 | 14 | -0.038372 | -2.31 |
| w11 | 0 | None | 0.0 |
| w12 | 23 | -0.017572 | 6.234 |
| w13 | 5 | -0.0263 | -8.627 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 19 | -0.241806 | -21.484 |
| w20 | 32 | 0.108443 | 62.368 |
| w21 | 28 | -0.109987 | -13.467 |
| w22 | 4 | -0.059976 | -4.871 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.049258 | -20.793 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.092006 | 0.78 |
| w27 | 16 | -0.141581 | -28.36 |
| w28 | 20 | -0.121865 | 21.063 |
| w29 | 4 | -0.136238 | -7.536 |
| w30 | 8 | -0.129086 | -8.062 |
| w31 | 21 | 0.09449 | 29.396 |
| w32 | 27 | 0.159314 | 12.008 |


## The regime (common/regime.md, A regime's measures)

32623 coin-days, 10790 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 75 of 492 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.1 % | 237 | 36.0 | 49.7 | 0 | - |
| choppy | 21.8 % | 293 | 20.0 | 24.3 | 238 | -0.645 % |
| falling | 42.1 % | 230 | 48.5 | 59.7 | 10552 | -0.017 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 38 of 466 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.3 % | 237 | 60.0 | 61.0 | 5701 | -0.016 % |
| agitated | 32.2 % | 204 | 41.5 | 51.4 | 2361 | -0.104 % |
| unknown | 23.5 % | 293 | 19.0 | 26.2 | 2728 | 0.000 % |

**Regime**: false changes 78 of 827 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 12.6 % | 130 | 22.0 | 31.6 | 0 | - |
| rising agitated | 15.3 % | 128 | 28.0 | 39.1 | 0 | - |
| choppy calm | 9.7 % | 158 | 19.0 | 20.1 | 138 | -1.046 % |
| choppy agitated | 6.8 % | 112 | 19.0 | 19.9 | 61 | 0.256 % |
| falling calm | 22.0 % | 167 | 27.0 | 42.9 | 5563 | 0.009 % |
| falling agitated | 10.0 % | 107 | 29.0 | 30.5 | 2300 | -0.113 % |
| unknown | 23.5 % | 293 | 19.0 | 26.2 | 2728 | 0.000 % |
