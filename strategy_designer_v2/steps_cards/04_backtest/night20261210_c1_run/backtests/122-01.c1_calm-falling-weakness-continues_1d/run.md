# Backtest of 122-01.c1_calm-falling-weakness-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c1_run/plans/122-01.c1_calm-falling-weakness-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH as XRPUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, BTCUSD, AVAXUSD, TRXUSD, BCHUSD, LTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 13 | -0.058548 | -3.582 |
| w11 | 9 | -0.06061 | -49.842 |
| w12 | 22 | -0.043969 | 8.629 |
| w13 | 6 | -0.055082 | -17.828 |
| w14 | 5 | -0.141688 | -23.325 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 19 | -0.00393 | 1.334 |
| w21 | 0 | -0.032936 | 0.0 |
| w22 | 0 | -0.035738 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.044022 | -18.437 |
| w26 | 7 | -0.087829 | -55.713 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.10344 | -26.008 |
| w30 | 4 | 0.001555 | 18.258 |
| w31 | 7 | 0.344751 | 31.475 |
| w32 | 26 | 0.101474 | -51.506 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.160218 | -12.694 |
| w19 | 16 | -0.130746 | 10.853 |
| w20 | 4 | 0.067716 | 12.417 |
| w21 | 21 | -0.140228 | 28.819 |
| w22 | 8 | -0.137119 | -33.283 |
| w23 | 9 | -0.021045 | -13.329 |
| w24 | 9 | 0.00295 | -29.4 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.016977 | -2.197 |
| w27 | 16 | -0.052391 | -84.96 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.042429 | -25.071 |
| w30 | 9 | 0.070039 | 38.948 |
| w31 | 12 | 0.023675 | 14.051 |
| w32 | 25 | 0.19375 | 59.863 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 16 | -0.026354 | 0.22 |
| w9 | 29 | -0.051198 | 31.765 |
| w10 | 10 | -0.081089 | -17.505 |
| w11 | 7 | -0.084774 | -22.504 |
| w12 | 17 | -0.054488 | 1.926 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.011006 | -11.653 |
| w19 | 7 | -0.32168 | -29.345 |
| w20 | 5 | 0.004846 | 1.698 |
| w21 | 11 | -0.097337 | 24.339 |
| w22 | 18 | -0.073075 | -10.293 |
| w23 | 20 | -0.043714 | -2.208 |
| w24 | 13 | -0.129122 | -24.337 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.140975 | -26.273 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.110881 | -19.362 |
| w27 | 11 | -0.182755 | -41.373 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.067232 | -13.392 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | 0.018706 | 7.93 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | 0.181285 | 34.676 |
| w21 | 18 | -0.079404 | 9.102 |
| w22 | 4 | -0.030486 | -30.37 |
| w23 | 15 | -0.022077 | 0.653 |
| w24 | 8 | 0.02897 | -16.282 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.092266 | -10.832 |
| w27 | 18 | -0.096076 | -47.59 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | -0.105607 | -13.555 |
| w30 | 10 | -0.001847 | 17.825 |
| w31 | 3 | -0.378092 | -4.301 |
| w32 | 11 | 0.02702 | 19.232 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.045904 | 12.007 |
| w19 | 20 | -0.144307 | -6.261 |
| w20 | 4 | 0.2261 | 21.837 |
| w21 | 9 | -0.070101 | -74.51 |
| w22 | 2 | -0.107223 | -5.054 |
| w23 | 11 | -0.121638 | -8.633 |
| w24 | 10 | 0.003811 | -23.611 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.044618 | -17.511 |
| w30 | 6 | -0.004987 | 11.642 |
| w31 | 19 | -0.027702 | 10.476 |
| w32 | 18 | 0.088563 | 14.267 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 21 | -0.067179 | -18.133 |
| w9 | 22 | 0.116405 | 95.528 |
| w10 | 5 | -0.067312 | -18.217 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.192173 | -8.207 |
| w13 | 2 | -0.086216 | -7.369 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 20 | -0.168557 | -17.096 |
| w20 | 8 | 0.10684 | 25.83 |
| w21 | 8 | -0.194272 | 6.596 |
| w22 | 6 | 0.00737 | -16.836 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.05526 | -3.474 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.183874 | -10.071 |
| w31 | 6 | 0.107757 | 36.359 |
| w32 | 7 | -0.043442 | -24.496 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 22 | -0.073626 | 7.864 |
| w24 | 11 | 0.140009 | -14.795 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.066055 | -12.849 |
| w27 | 15 | -0.067332 | -40.563 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.056231 | -21.612 |
| w30 | 0 | None | 0.0 |
| w31 | 19 | 0.000579 | 15.215 |
| w32 | 20 | 0.140171 | 40.386 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 25 | -0.116188 | -19.067 |
| w20 | 0 | None | 0.0 |
| w21 | 17 | -0.00616 | 15.088 |
| w22 | 3 | -0.021235 | -7.701 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.053533 | -0.525 |
| w31 | 7 | -0.038433 | -5.962 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | -0.045745 | -23.537 |
| w13 | 3 | -0.139248 | -17.208 |
| w14 | 7 | -0.037613 | -22.434 |
| w15 | 3 | 0.036027 | -8.63 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.147977 | -17.514 |
| w19 | 27 | -0.099412 | -8.53 |
| w20 | 8 | 0.142271 | 28.42 |
| w21 | 6 | 0.025344 | 5.561 |
| w22 | 4 | -0.061554 | -16.916 |
| w23 | 1 | -0.025821 | -46.841 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.112951 | -25.063 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.215736 | 115.577 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.076022 | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | -0.227026 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 23 | -0.057801 | 17.166 |
| w9 | 27 | 0.037242 | 43.655 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 22 | -0.055753 | -1.202 |
| w13 | 4 | -0.057588 | -19.05 |
| w14 | 6 | -0.046772 | -17.562 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.044221 | -11.642 |
| w19 | 21 | -0.220543 | -16.805 |
| w20 | 10 | 0.055975 | 30.295 |
| w21 | 7 | -0.07573 | -7.863 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.17585 | -20.643 |
| w25 | 5 | 0.017376 | -3.061 |
| w26 | 10 | 0.070816 | -7.094 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.070478 | -15.384 |
| w30 | 0 | None | 0.0 |
| w31 | 17 | 0.053798 | 27.473 |
| w32 | 32 | 0.129313 | -0.708 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 2 | -0.003206 | -4.774 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 20 | 0.045769 | 37.824 |
| w9 | 9 | -0.05767 | 1.841 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 16 | -0.017572 | 15.963 |
| w13 | 4 | -0.019134 | -14.904 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 17 | -0.241806 | -26.738 |
| w20 | 18 | 0.1541 | 77.436 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.049258 | -31.836 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 9 | 0.307064 | 49.458 |
| w32 | 20 | 0.140861 | 9.122 |


## The regime (common/regime.md, A regime's measures)

30071 coin-days, 7199 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 64 of 446 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.6 % | 218 | 37.0 | 50.5 | 0 | - |
| choppy | 21.8 % | 268 | 20.0 | 24.5 | 529 | -0.850 % |
| falling | 41.5 % | 207 | 50.0 | 60.4 | 6670 | -0.026 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 36 of 444 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.3 % | 229 | 63.0 | 62.1 | 6660 | -0.088 % |
| agitated | 34.1 % | 197 | 42.0 | 52.1 | 0 | - |
| unknown | 18.6 % | 265 | 19.0 | 21.1 | 539 | -0.059 % |

**Regime**: false changes 73 of 793 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.5 % | 128 | 22.0 | 31.8 | 0 | - |
| rising agitated | 16.5 % | 126 | 29.0 | 39.4 | 0 | - |
| choppy calm | 10.5 % | 157 | 19.0 | 20.0 | 478 | -0.828 % |
| choppy agitated | 7.1 % | 104 | 19.0 | 20.4 | 0 | - |
| falling calm | 23.3 % | 160 | 27.5 | 43.8 | 6182 | -0.031 % |
| falling agitated | 10.5 % | 100 | 31.0 | 31.7 | 0 | - |
| unknown | 18.6 % | 265 | 19.0 | 21.1 | 539 | -0.059 % |
