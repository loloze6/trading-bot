# Backtest of 123-02.b1_calm-bear-weakness-continues_1d

- Plan: `../../../../03_test_plan/night20261210_c1_run/plans/123-02.b1_calm-bear-weakness-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH as XRPUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, BTCUSD, AVAXUSD, TRXUSD, BCHUSD, LTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 16 | -0.058548 | -3.482 |
| w11 | 7 | -0.06061 | -25.107 |
| w12 | 32 | -0.043969 | 2.215 |
| w13 | 6 | -0.055082 | -10.051 |
| w14 | 5 | -0.141688 | -19.74 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 21 | -0.00393 | 15.355 |
| w21 | 0 | -0.032936 | 0.0 |
| w22 | 0 | -0.035738 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | -0.044022 | -8.0 |
| w26 | 5 | -0.087829 | -33.524 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.10344 | -6.579 |
| w30 | 13 | 0.001555 | 7.575 |
| w31 | 8 | 0.344751 | 32.009 |
| w32 | 32 | 0.101474 | -6.385 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 7 | -0.160218 | -13.843 |
| w19 | 37 | -0.130746 | -3.361 |
| w20 | 5 | 0.067716 | 7.953 |
| w21 | 39 | -0.140228 | 2.31 |
| w22 | 7 | -0.137119 | -22.524 |
| w23 | 12 | -0.021045 | 2.746 |
| w24 | 8 | 0.00295 | -14.336 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.016977 | 2.672 |
| w27 | 13 | -0.052391 | -53.051 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.042429 | -7.808 |
| w30 | 19 | 0.070039 | 25.829 |
| w31 | 13 | 0.023675 | 17.302 |
| w32 | 25 | 0.19375 | 54.801 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 28 | -0.026354 | 1.418 |
| w9 | 35 | -0.051198 | 12.668 |
| w10 | 9 | -0.081089 | -13.015 |
| w11 | 7 | -0.084774 | -11.248 |
| w12 | 17 | -0.054488 | -4.209 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.011006 | -8.18 |
| w19 | 6 | -0.32168 | -16.413 |
| w20 | 5 | 0.004846 | 1.698 |
| w21 | 27 | -0.097337 | 10.119 |
| w22 | 25 | -0.073075 | -8.132 |
| w23 | 32 | -0.043714 | 7.374 |
| w24 | 13 | -0.129122 | -13.949 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.140975 | -22.686 |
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
| w26 | 10 | -0.110881 | -14.079 |
| w27 | 13 | -0.182755 | -30.777 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.067232 | -7.494 |
| w30 | 0 | None | 0.0 |
| w31 | 21 | 0.018706 | 7.117 |
| w32 | 0 | None | 0.0 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.181285 | 29.313 |
| w21 | 23 | -0.079404 | 0.022 |
| w22 | 3 | -0.030486 | -11.306 |
| w23 | 23 | -0.022077 | 5.571 |
| w24 | 16 | 0.02897 | -6.871 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | -0.092266 | -8.237 |
| w27 | 22 | -0.096076 | -28.759 |
| w28 | 0 | None | 0.0 |
| w29 | 27 | -0.105607 | -7.684 |
| w30 | 12 | -0.001847 | 12.02 |
| w31 | 3 | -0.378092 | -4.889 |
| w32 | 25 | 0.02702 | 11.927 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 18 | -0.045904 | 3.538 |
| w19 | 42 | -0.144307 | -11.515 |
| w20 | 4 | 0.2261 | 17.771 |
| w21 | 11 | -0.070101 | -69.447 |
| w22 | 2 | -0.107223 | -3.938 |
| w23 | 17 | -0.121638 | -3.962 |
| w24 | 19 | 0.003811 | -9.826 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.044618 | -4.101 |
| w30 | 12 | -0.004987 | 8.052 |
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
| w7 | 0 | None | 0.0 |
| w8 | 26 | -0.067179 | -11.914 |
| w9 | 33 | 0.116405 | 75.541 |
| w10 | 4 | -0.067312 | -1.014 |
| w11 | 0 | None | 0.0 |
| w12 | 14 | -0.192173 | -17.361 |
| w13 | 2 | -0.086216 | -5.341 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 32 | -0.168557 | -10.112 |
| w20 | 8 | 0.10684 | 20.775 |
| w21 | 12 | -0.194272 | -2.847 |
| w22 | 5 | 0.00737 | -4.675 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.05526 | -0.859 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.183874 | -13.84 |
| w31 | 7 | 0.107757 | 29.432 |
| w32 | 9 | -0.043442 | -21.261 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 27 | -0.073626 | 13.762 |
| w24 | 13 | 0.140009 | -0.691 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.066055 | -4.103 |
| w27 | 17 | -0.067332 | -30.326 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.056231 | -6.177 |
| w30 | 0 | None | 0.0 |
| w31 | 27 | 0.000579 | 6.747 |
| w32 | 28 | 0.140171 | 27.712 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 34 | -0.116188 | -13.105 |
| w20 | 0 | None | 0.0 |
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

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | -0.045745 | -6.152 |
| w13 | 2 | -0.139248 | -8.713 |
| w14 | 8 | -0.037613 | -9.24 |
| w15 | 4 | 0.036027 | -2.81 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | -0.147977 | -20.443 |
| w19 | 39 | -0.099412 | -5.913 |
| w20 | 8 | 0.142271 | 22.631 |
| w21 | 10 | 0.025344 | 4.093 |
| w22 | 3 | -0.061554 | -7.437 |
| w23 | 8 | -0.025821 | -56.337 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.112951 | -17.865 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.215736 | 108.533 |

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
| w8 | 40 | -0.057801 | 15.168 |
| w9 | 36 | 0.037242 | 29.107 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 29 | -0.055753 | -1.449 |
| w13 | 4 | -0.057588 | -10.815 |
| w14 | 8 | -0.046772 | -9.985 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | -0.044221 | -9.26 |
| w19 | 35 | -0.220543 | -9.172 |
| w20 | 10 | 0.055975 | 20.415 |
| w21 | 16 | -0.07573 | -10.838 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.17585 | -15.723 |
| w25 | 7 | 0.017376 | -3.775 |
| w26 | 11 | 0.070816 | -9.597 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.070478 | -7.426 |
| w30 | 0 | None | 0.0 |
| w31 | 22 | 0.053798 | 20.615 |
| w32 | 34 | 0.129313 | 4.027 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 2 | -0.003206 | -2.814 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 30 | 0.045769 | 23.9 |
| w9 | 12 | -0.05767 | -0.661 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 23 | -0.017572 | 6.234 |
| w13 | 3 | -0.019134 | -4.89 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 19 | -0.241806 | -21.484 |
| w20 | 20 | 0.1541 | 65.925 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.049258 | -20.793 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 9 | 0.307064 | 40.994 |
| w32 | 23 | 0.140861 | 6.517 |


## The regime (common/regime.md, A regime's measures)

30071 coin-days, 5712 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 64 of 446 changes (14 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.6 % | 218 | 37.0 | 50.5 | 0 | - |
| choppy | 21.8 % | 268 | 20.0 | 24.5 | 135 | -1.403 % |
| falling | 41.5 % | 207 | 50.0 | 60.4 | 5577 | 0.012 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 36 of 444 changes (8 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 47.3 % | 229 | 63.0 | 62.1 | 5471 | -0.013 % |
| agitated | 34.1 % | 197 | 42.0 | 52.1 | 0 | - |
| unknown | 18.6 % | 265 | 19.0 | 21.1 | 241 | -0.218 % |

**Regime**: false changes 73 of 793 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.5 % | 128 | 22.0 | 31.8 | 0 | - |
| rising agitated | 16.5 % | 126 | 29.0 | 39.4 | 0 | - |
| choppy calm | 10.5 % | 157 | 19.0 | 20.0 | 116 | -1.386 % |
| choppy agitated | 7.1 % | 104 | 19.0 | 20.4 | 0 | - |
| falling calm | 23.3 % | 160 | 27.5 | 43.8 | 5355 | 0.017 % |
| falling agitated | 10.5 % | 100 | 31.0 | 31.7 | 0 | - |
| unknown | 18.6 % | 265 | 19.0 | 21.1 | 241 | -0.218 % |
