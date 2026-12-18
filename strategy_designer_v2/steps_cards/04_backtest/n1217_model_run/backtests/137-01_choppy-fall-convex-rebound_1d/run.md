# Backtest of 137-01_choppy-fall-convex-rebound_1d

- Plan: `../../../../03_test_plan/n1217_model_run/plans/137-01_choppy-fall-convex-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 14 | 0.050309 | 3.358 |
| w8 | 9 | -0.006125 | -3.43 |
| w9 | 22 | -0.006142 | -3.804 |
| w10 | 0 | None | 0.0 |
| w11 | 14 | 0.063968 | 2.683 |
| w12 | 0 | None | 0.0 |
| w13 | 16 | 0.026026 | -0.745 |
| w14 | 5 | 0.035739 | 0.408 |
| w15 | 3 | 0.265711 | 9.657 |
| w16 | 7 | -0.005073 | 2.526 |
| w17 | 11 | 0.121633 | 10.584 |
| w18 | 26 | 0.040704 | -1.507 |
| w19 | 5 | 0.015758 | 0.135 |
| w21 | 5 | -0.02273 | 1.078 |
| w22 | 27 | 0.124587 | 20.893 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | 0.038461 | 8.329 |
| w25 | 25 | -0.000822 | -0.473 |
| w26 | 9 | -0.046947 | -3.532 |
| w27 | 20 | -0.052012 | 2.565 |
| w28 | 2 | 0.231036 | 9.204 |
| w29 | 10 | -0.035515 | -4.129 |
| w30 | 13 | 0.064063 | 1.836 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.002615 | 0.302 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.081939 | 2.749 |
| w14 | 6 | -0.011082 | 0.553 |
| w15 | 2 | 0.229807 | 13.543 |
| w16 | 5 | -0.056622 | -1.851 |
| w17 | 16 | 0.019725 | 7.037 |
| w18 | 7 | 7e-05 | 0.454 |
| w19 | 26 | 0.16537 | 7.799 |
| w20 | 0 | None | 0.0 |
| w21 | 15 | 0.058846 | 0.557 |
| w22 | 27 | 0.089828 | 8.099 |
| w23 | 6 | 0.05419 | -0.731 |
| w24 | 7 | -0.040352 | -4.079 |
| w25 | 6 | -0.173149 | -11.081 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.188277 | 5.193 |
| w28 | 8 | -0.112784 | -9.911 |
| w29 | 16 | -0.053781 | -9.17 |
| w30 | 12 | 0.053244 | -0.567 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | -0.167855 | -15.171 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 14 | 0.115422 | 12.11 |
| w7 | 18 | 0.166433 | 11.054 |
| w8 | 5 | 0.209701 | 8.84 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 15 | 0.093087 | 6.963 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.053798 | 5.727 |
| w14 | 9 | 0.077085 | 6.837 |
| w15 | 27 | 0.160749 | 18.633 |
| w16 | 6 | 0.048747 | 5.766 |
| w17 | 14 | 0.156928 | 15.445 |
| w18 | 18 | 0.052184 | 7.462 |
| w19 | 15 | -0.112166 | -12.43 |
| w20 | 6 | 0.069847 | 2.633 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.174385 | 16.86 |
| w25 | 20 | 0.123716 | 9.536 |
| w26 | 16 | -0.111121 | -11.536 |
| w27 | 14 | -0.033174 | -1.001 |
| w28 | 6 | -0.010788 | -2.913 |
| w29 | 39 | 0.038157 | 4.674 |
| w30 | 0 | -0.014205 | 0.0 |
| w31 | 17 | -0.021811 | -5.042 |
| w32 | 16 | 0.204663 | 17.081 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | 0.171842 | 2.128 |
| w23 | 24 | 0.144538 | 12.123 |
| w24 | 7 | 0.292403 | 24.557 |
| w25 | 11 | 0.117243 | 9.517 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.012739 | 0.17 |
| w28 | 10 | -0.01612 | -2.597 |
| w29 | 14 | -0.08636 | -7.082 |
| w30 | 7 | 0.026431 | 0.354 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | -0.034852 | -4.148 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | 0.052996 | 2.286 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.036381 | 2.07 |
| w23 | 13 | -0.092095 | -9.663 |
| w24 | 5 | 0.078612 | 7.511 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.07728 | 3.257 |
| w27 | 6 | 0.116515 | 4.267 |
| w28 | 9 | -0.074438 | -6.46 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | 0.034872 | -2.726 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 16 | -0.05522 | -4.447 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.081886 | 6.589 |
| w18 | 14 | -0.003633 | -1.209 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | -0.019225 | -2.171 |
| w22 | 24 | 0.009785 | 1.221 |
| w23 | 18 | -0.134869 | -16.655 |
| w24 | 9 | 0.084785 | 8.48 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.119368 | -15.683 |
| w27 | 5 | 0.030045 | 4.917 |
| w28 | 7 | -0.015822 | -2.068 |
| w29 | 12 | 0.031639 | 2.933 |
| w30 | 7 | -0.030461 | -2.177 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.015061 | -0.26 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 13 | 0.059842 | 7.484 |
| w18 | 13 | 0.024938 | 0.784 |
| w19 | 0 | -0.033018 | 0.0 |
| w20 | 25 | 0.202503 | 33.049 |
| w21 | 0 | -0.067951 | 0.0 |
| w22 | 16 | 0.194005 | 19.963 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.083158 | 3.288 |
| w26 | 21 | 0.103083 | 13.549 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.181467 | 6.914 |
| w31 | 16 | -0.024029 | -5.554 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 4 | -0.027201 | -2.353 |
| w24 | 6 | 0.011504 | 1.99 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.08078 | -13.919 |
| w27 | 9 | 0.02305 | 1.383 |
| w28 | 15 | -0.073439 | -12.156 |
| w29 | 18 | 0.020328 | 1.033 |
| w30 | 19 | -0.118635 | -12.836 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | 0.004717 | 8.701 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | 0.284678 | 22.746 |
| w2 | 12 | 0.138985 | 10.855 |
| w3 | 19 | 0.111727 | 15.818 |
| w4 | 34 | -0.067585 | -3.217 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 11 | 0.053968 | 4.723 |
| w8 | 10 | 0.027301 | -1.047 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | 0.120893 | 6.176 |
| w11 | 7 | -0.036918 | -2.803 |
| w12 | 0 | None | 0.0 |
| w13 | 14 | 0.140795 | 7.043 |
| w14 | 4 | 0.075055 | 4.949 |
| w15 | 18 | 0.131745 | 23.887 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.067267 | 3.801 |
| w18 | 22 | -0.065966 | -10.137 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | 0.083776 | 4.719 |
| w22 | 5 | 0.183435 | 8.896 |
| w23 | 21 | -0.082734 | -11.782 |
| w24 | 9 | 0.010971 | 0.283 |
| w25 | 16 | 0.056985 | 4.738 |
| w26 | 5 | 0.019984 | -1.336 |
| w27 | 14 | -0.041792 | -2.698 |
| w28 | 6 | 0.036019 | 0.916 |
| w29 | 14 | 0.08229 | 7.541 |
| w30 | 20 | -0.081715 | -7.162 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.032369 | 1.126 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.11845 | -9.949 |
| w19 | 5 | 0.04902 | 1.792 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.029097 | -6.157 |
| w22 | 24 | 0.1229 | 13.501 |
| w23 | 22 | -0.132746 | -15.521 |
| w24 | 10 | -0.071241 | -3.815 |
| w25 | 4 | 0.133413 | 4.308 |
| w26 | 30 | -0.058341 | -2.51 |
| w27 | 1 | 0.157501 | 5.703 |
| w28 | 10 | 0.155675 | 8.597 |
| w29 | 13 | 0.097913 | 8.957 |
| w30 | 9 | 0.00424 | -2.386 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.049577 | -0.838 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 13 | 0.145044 | 7.082 |
| w14 | 2 | -0.007724 | 0.292 |
| w15 | 11 | 0.104593 | 12.002 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.037483 | 4.354 |
| w18 | 12 | -0.092336 | -16.714 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | 0.117124 | 14.825 |
| w23 | 13 | -0.09237 | -11.793 |
| w24 | 3 | -0.003919 | 1.527 |
| w25 | 6 | 0.100271 | 3.461 |
| w26 | 3 | -0.024576 | -1.492 |
| w27 | 3 | 0.007443 | 0.82 |
| w28 | 17 | 0.096723 | 6.518 |
| w29 | 24 | -0.020242 | -1.91 |
| w30 | 5 | -0.052624 | -3.534 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.030627 | 0.534 |

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 17 | 0.173994 | 11.406 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | 0.045429 | 1.806 |
| w11 | 0 | None | 0.0 |
| w12 | 17 | 0.077716 | 5.829 |
| w13 | 15 | 0.131648 | 11.584 |
| w14 | 5 | -0.116013 | -2.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 14 | 0.241636 | 21.786 |
| w18 | 15 | 0.010315 | -0.781 |
| w19 | 6 | -0.002136 | -0.786 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.055144 | 4.387 |
| w23 | 6 | -0.120698 | -7.889 |
| w24 | 5 | 0.077142 | 4.823 |
| w25 | 0 | None | 0.0 |
| w26 | 19 | -0.04304 | -6.388 |
| w27 | 16 | -0.109182 | -6.399 |
| w28 | 13 | 0.172795 | 12.596 |
| w29 | 2 | -0.02318 | -0.277 |
| w30 | 17 | -0.092456 | -12.039 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.035766 | 0.64 |


## The regime (common/regime.md, A regime's measures)

29578 coin-days, 2271 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 76 of 468 changes (16 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 34.0 % | 209 | 37.0 | 48.1 | 0 | - |
| choppy | 23.4 % | 282 | 21.5 | 24.5 | 2271 | 0.203 % |
| falling | 42.6 % | 220 | 47.0 | 57.3 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 39 of 411 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 45.1 % | 218 | 63.0 | 61.3 | 1066 | 0.176 % |
| agitated | 31.1 % | 177 | 41.0 | 52.0 | 656 | 0.274 % |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 549 | 0.172 % |

**Regime**: false changes 82 of 752 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 10.5 % | 107 | 20.0 | 29.0 | 0 | - |
| rising agitated | 15.9 % | 115 | 28.0 | 40.8 | 0 | - |
| choppy calm | 11.1 % | 154 | 19.0 | 21.2 | 1066 | 0.176 % |
| choppy agitated | 6.6 % | 102 | 19.0 | 19.2 | 656 | 0.274 % |
| falling calm | 23.6 % | 170 | 27.5 | 41.0 | 0 | - |
| falling agitated | 8.6 % | 88 | 23.5 | 29.0 | 0 | - |
| unknown | 23.7 % | 259 | 19.0 | 27.1 | 549 | 0.172 % |
