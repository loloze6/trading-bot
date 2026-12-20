# Backtest of 138-01.e1.e2_choppy-fall-times-volume-rebound_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/138-01.e1.e2_choppy-fall-times-volume-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 17 | 0.045819 | 2.522 |
| w8 | 10 | 0.037518 | 0.031 |
| w9 | 20 | 0.00857 | -1.336 |
| w10 | 0 | None | 0.0 |
| w11 | 17 | 0.013701 | -0.145 |
| w12 | 0 | None | 0.0 |
| w13 | 14 | 0.027327 | -2.444 |
| w14 | 6 | 0.155365 | 6.579 |
| w15 | 6 | 0.218991 | 8.272 |
| w16 | 4 | -0.015099 | 1.407 |
| w17 | 13 | 0.126785 | 13.659 |
| w18 | 30 | 0.087501 | 5.883 |
| w19 | 5 | 0.026593 | 0.678 |
| w21 | 6 | -0.012656 | 1.791 |
| w22 | 30 | 0.142597 | 27.68 |
| w23 | 0 | None | 0.0 |
| w24 | 24 | 0.0514 | 8.834 |
| w25 | 31 | 0.008605 | 1.818 |
| w26 | 9 | -0.002823 | -0.381 |
| w27 | 26 | -0.022606 | 12.315 |
| w28 | 3 | 0.2254 | 9.319 |
| w29 | 13 | -0.042553 | -3.682 |
| w30 | 14 | 0.044473 | 0.263 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.020866 | -0.624 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.112769 | 6.486 |
| w14 | 4 | 0.001209 | 1.884 |
| w15 | 2 | 0.291546 | 18.865 |
| w16 | 5 | -0.049208 | -2.514 |
| w17 | 18 | 0.018706 | 2.666 |
| w18 | 8 | 0.01405 | 1.333 |
| w19 | 29 | 0.18571 | 11.397 |
| w20 | 0 | None | 0.0 |
| w21 | 18 | 0.019752 | -3.864 |
| w22 | 28 | 0.093078 | 8.929 |
| w23 | 7 | 0.05632 | -0.45 |
| w24 | 10 | 0.011961 | 0.717 |
| w25 | 5 | -0.166084 | -11.332 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.21877 | 12.699 |
| w28 | 11 | -0.005096 | -2.592 |
| w29 | 17 | -0.062645 | -11.367 |
| w30 | 13 | 0.044476 | -2.132 |
| w31 | 0 | None | 0.0 |
| w32 | 19 | -0.204528 | -23.57 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 15 | 0.113596 | 14.004 |
| w7 | 19 | 0.158677 | 9.93 |
| w8 | 8 | 0.172882 | 6.564 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 19 | 0.125545 | 10.613 |
| w12 | 0 | None | 0.0 |
| w13 | 15 | 0.025075 | 3.527 |
| w14 | 8 | 0.03877 | 4.207 |
| w15 | 29 | 0.148688 | 17.799 |
| w16 | 5 | 0.087258 | 8.186 |
| w17 | 16 | 0.164862 | 18.5 |
| w18 | 18 | 0.016839 | 2.708 |
| w19 | 19 | -0.075558 | -11.716 |
| w20 | 5 | 0.066714 | 2.726 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | 0.192598 | 19.379 |
| w25 | 26 | 0.051142 | -0.679 |
| w26 | 19 | -0.080049 | -8.712 |
| w27 | 20 | -0.052736 | -3.361 |
| w28 | 8 | -0.017573 | -3.058 |
| w29 | 42 | 0.036115 | 4.872 |
| w30 | 0 | -0.014205 | 0.0 |
| w31 | 21 | 0.004053 | -2.831 |
| w32 | 14 | 0.227939 | 17.476 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.179325 | 2.835 |
| w23 | 25 | 0.138152 | 10.051 |
| w24 | 11 | 0.181013 | 17.745 |
| w25 | 12 | 0.064761 | 3.028 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.034159 | 1.369 |
| w28 | 11 | -0.008094 | -2.146 |
| w29 | 11 | -0.077179 | -5.335 |
| w30 | 8 | 0.084862 | 4.101 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.007086 | -1.663 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 14 | 0.000485 | -2.235 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.083995 | 8.659 |
| w23 | 16 | -0.069225 | -8.968 |
| w24 | 7 | 0.075922 | 7.632 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.088175 | 5.045 |
| w27 | 7 | 0.00635 | -0.141 |
| w28 | 8 | -0.065939 | -5.422 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | 0.076072 | 1.64 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 16 | -0.014192 | 2.429 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.120638 | 11.507 |
| w18 | 12 | 0.002114 | -0.624 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | 0.030936 | 2.022 |
| w22 | 26 | 0.071776 | 9.366 |
| w23 | 16 | -0.135368 | -15.429 |
| w24 | 10 | 0.076623 | 9.705 |
| w25 | 0 | None | 0.0 |
| w26 | 23 | -0.092549 | -13.095 |
| w27 | 6 | 0.017908 | 5.184 |
| w28 | 8 | 0.0218 | -0.447 |
| w29 | 17 | 0.005178 | 1.251 |
| w30 | 6 | 0.054419 | 1.356 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.017616 | -0.155 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.089527 | 6.942 |
| w18 | 15 | 0.026646 | 0.816 |
| w19 | 1 | -0.033018 | -0.21 |
| w20 | 25 | 0.198684 | 24.876 |
| w21 | 1 | -0.069065 | 0.125 |
| w22 | 17 | 0.210662 | 23.709 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.071398 | 3.225 |
| w26 | 25 | 0.089409 | 13.735 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.153853 | 6.094 |
| w31 | 20 | -0.072091 | -7.198 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 4 | -0.028961 | -0.846 |
| w24 | 8 | 0.015748 | 4.543 |
| w25 | 0 | None | 0.0 |
| w26 | 26 | -0.055101 | -11.8 |
| w27 | 9 | -0.000794 | -0.462 |
| w28 | 17 | -0.043498 | -9.664 |
| w29 | 20 | -0.001262 | -1.625 |
| w30 | 24 | -0.052687 | -7.26 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | 0.013097 | 12.635 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | 0.232829 | 25.833 |
| w2 | 10 | 0.047558 | 2.152 |
| w3 | 20 | 0.074852 | 13.01 |
| w4 | 33 | -0.086023 | -8.768 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 14 | 0.047584 | 4.326 |
| w8 | 12 | 0.035846 | -0.729 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.106488 | 5.32 |
| w11 | 6 | -0.037542 | -2.784 |
| w12 | 0 | None | 0.0 |
| w13 | 12 | 0.131938 | 8.737 |
| w14 | 5 | 0.101167 | 5.52 |
| w15 | 20 | 0.09916 | 24.467 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.115992 | 6.46 |
| w18 | 26 | -0.08472 | -13.541 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | 0.052185 | 0.235 |
| w22 | 8 | 0.263692 | 18.314 |
| w23 | 27 | -0.074269 | -9.778 |
| w24 | 10 | 0.034204 | 2.01 |
| w25 | 17 | -0.00463 | -3.35 |
| w26 | 7 | 0.03201 | -0.06 |
| w27 | 15 | -0.024631 | -1.239 |
| w28 | 6 | 0.030264 | 0.688 |
| w29 | 14 | 0.086871 | 8.562 |
| w30 | 18 | -0.014498 | -3.031 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.025167 | -1.841 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | -0.089029 | -10.029 |
| w19 | 6 | 0.07149 | 3.785 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.035274 | -6.419 |
| w22 | 25 | 0.115323 | 15.286 |
| w23 | 19 | -0.10707 | -12.82 |
| w24 | 13 | -0.059981 | -3.444 |
| w25 | 3 | 0.128761 | 4.341 |
| w26 | 30 | -0.140768 | -12.393 |
| w27 | 1 | 0.157501 | 5.102 |
| w28 | 11 | 0.12459 | 6.925 |
| w29 | 18 | 0.144552 | 12.898 |
| w30 | 9 | 0.014058 | -2.517 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.047627 | -1.225 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 14 | 0.045648 | -1.647 |
| w14 | 2 | -0.008762 | 0.311 |
| w15 | 14 | 0.077465 | 10.398 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.038423 | 4.199 |
| w18 | 10 | -0.055706 | -13.004 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | 0.097382 | 14.824 |
| w23 | 13 | -0.087253 | -12.236 |
| w24 | 4 | -0.014384 | 1.213 |
| w25 | 7 | 0.070663 | 2.232 |
| w26 | 3 | -0.000399 | -0.823 |
| w27 | 3 | -0.009171 | 0.387 |
| w28 | 18 | 0.099126 | 6.566 |
| w29 | 27 | 0.010895 | 1.158 |
| w30 | 7 | 0.023895 | -1.136 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.017396 | 0.018 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 20 | 0.190716 | 15.122 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.074195 | 2.554 |
| w11 | 0 | None | 0.0 |
| w12 | 18 | 0.072269 | 4.692 |
| w13 | 19 | 0.155392 | 14.382 |
| w14 | 4 | -0.097073 | -1.298 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 19 | 0.262733 | 28.651 |
| w18 | 17 | 0.062876 | 4.348 |
| w19 | 5 | -0.02851 | -3.208 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.059629 | 5.853 |
| w23 | 7 | -0.125068 | -9.169 |
| w24 | 8 | 0.052591 | 4.814 |
| w25 | 0 | None | 0.0 |
| w26 | 22 | -0.009643 | -4.217 |
| w27 | 19 | -0.100922 | -4.706 |
| w28 | 15 | 0.202452 | 14.574 |
| w29 | 2 | -0.01408 | -0.237 |
| w30 | 16 | -0.127719 | -16.716 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.045819 | 1.509 |


## The regime (common/regime.md, A regime's measures)

29578 coin-days, 2564 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 468 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.0 % | 209 | 37.0 | 48.1 | 0 | - |
| choppy | 23.4 % | 282 | 21.5 | 24.5 | 2564 | 0.218 % |
| falling | 42.6 % | 220 | 47.0 | 57.3 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 218 | 63.0 | 61.3 | 1216 | 0.183 % |
| agitated | 31.1 % | 177 | 41.0 | 52.0 | 735 | 0.249 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 613 | 0.252 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 0 | - |
| rising agitated | 15.9 % | 115 | 28.0 | 40.8 | 0 | - |
| choppy calm | 11.1 % | 154 | 19.0 | 21.2 | 1216 | 0.183 % |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 735 | 0.249 % |
| falling calm | 23.6 % | 170 | 27.5 | 41.0 | 0 | - |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 0 | - |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 613 | 0.252 % |
