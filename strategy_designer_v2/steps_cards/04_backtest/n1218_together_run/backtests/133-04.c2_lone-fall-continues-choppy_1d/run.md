# Backtest of 133-04.c2_lone-fall-continues-choppy_1d

- Plan: `../../../../03_test_plan/n1218_together_run/plans/133-04.c2_lone-fall-continues-choppy_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 3 | -0.038668 | -2.024 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | -0.077094 | -0.459 |
| w8 | 0 | 0.010762 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | -0.022081 | -0.503 |
| w11 | 2 | -0.06016 | -0.403 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.13155 | -4.613 |
| w14 | 1 | 0.056459 | 2.003 |
| w15 | 6 | 0.04434 | 0.88 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.039868 | 1.189 |
| w18 | 5 | -0.212798 | -6.078 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.012854 | -1.872 |
| w22 | 6 | -0.010519 | -2.827 |
| w23 | 6 | -0.03537 | -5.765 |
| w24 | 4 | -0.079446 | -6.98 |
| w25 | 9 | 0.027755 | -0.153 |
| w26 | 2 | -0.060556 | -2.179 |
| w27 | 4 | -0.135877 | -8.442 |
| w28 | 4 | 0.024409 | 0.401 |
| w29 | 7 | -0.078522 | 1.226 |
| w30 | 1 | 0.002651 | 0.838 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.128223 | 1.697 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.029055 | 0.89 |
| w18 | 7 | -0.058628 | -0.32 |
| w19 | 1 | 0.02035 | 3.504 |
| w20 | 9 | -0.030027 | 0.119 |
| w21 | 3 | -0.041879 | -0.597 |
| w22 | 2 | -0.011279 | -0.165 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.019422 | -0.819 |
| w26 | 12 | 0.016593 | -9.264 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.005343 | 0.768 |
| w31 | 9 | -0.101128 | -2.746 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.024972 | 1.016 |
| w8 | 1 | 0.062341 | 1.599 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.039477 | -2.562 |
| w11 | 0 | None | 0.0 |
| w12 | 12 | -0.108605 | -2.158 |
| w13 | 4 | 0.083079 | 2.629 |
| w14 | 1 | 0.09801 | 1.151 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.079141 | -2.8 |
| w18 | 11 | -0.033384 | 4.534 |
| w19 | 1 | -0.032858 | -0.208 |
| w20 | 5 | -0.166128 | -3.212 |
| w21 | 4 | -0.034367 | 0.328 |
| w22 | 9 | -0.018528 | -8.46 |
| w23 | 18 | -0.057247 | 0.253 |
| w24 | 11 | 0.042116 | -8.732 |
| w25 | 6 | -0.020418 | -0.817 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.004201 | -0.661 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.076027 | 6.021 |
| w30 | 8 | 0.005899 | -3.603 |
| w31 | 10 | 0.035894 | -0.662 |
| w32 | 9 | 0.010628 | -10.865 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.100333 | -4.848 |
| w23 | 15 | -0.126177 | -5.806 |
| w24 | 11 | -0.225834 | -19.823 |
| w25 | 7 | -0.016361 | -1.454 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.100369 | 1.335 |
| w29 | 4 | -0.041719 | 0.98 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.124224 | 12.724 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 9 | -0.035983 | -0.677 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.123893 | -2.342 |
| w23 | 6 | 0.019445 | -0.553 |
| w24 | 4 | 0.064108 | -3.081 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.016986 | -1.808 |
| w27 | 4 | -0.253158 | -3.724 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.072404 | -0.792 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 10 | 0.008521 | -2.106 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.008269 | -4.532 |
| w18 | 6 | 0.025517 | 1.166 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | 0.10938 | 5.2 |
| w22 | 6 | 0.090805 | 0.955 |
| w23 | 7 | -0.139931 | -0.596 |
| w24 | 5 | 0.122882 | 1.932 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.001565 | 1.52 |
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.035183 | 0.209 |
| w29 | 4 | -0.065059 | 2.044 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.159337 | 0.225 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 8 | 0.014149 | 11.716 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.076389 | 2.336 |
| w26 | 2 | -0.065479 | 0.286 |
| w27 | 5 | 0.000131 | -2.96 |
| w28 | 2 | 0.049025 | -1.052 |
| w29 | 2 | -0.137561 | -3.038 |
| w30 | 4 | 0.026914 | 4.101 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.147225 | -6.69 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.002188 | -0.045 |
| w23 | 4 | -0.032824 | 2.011 |
| w24 | 1 | 0.183741 | 0.156 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.048805 | 1.511 |
| w27 | 4 | -0.081211 | -1.768 |
| w28 | 2 | -0.043453 | 1.473 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.021513 | -0.115 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | -0.147388 | 0.055 |
| w18 | 7 | -0.077567 | -6.037 |
| w19 | 5 | -0.096011 | -2.707 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.017973 | -1.668 |
| w23 | 4 | 0.187975 | -0.359 |
| w24 | 7 | -0.058036 | -6.971 |
| w25 | 7 | -0.126329 | -8.089 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.117746 | -12.948 |
| w28 | 8 | -0.122902 | -1.546 |
| w29 | 5 | 0.013835 | 1.356 |
| w30 | 1 | 0.031939 | 6.869 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.042076 | -15.126 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 5 | -0.080183 | 3.116 |
| w19 | 2 | 0.108389 | 2.944 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.044117 | -1.271 |
| w22 | 7 | 0.272687 | 4.57 |
| w23 | 4 | -0.054988 | -2.18 |
| w24 | 4 | -0.125194 | -6.13 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.126141 | 2.643 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | -0.11532 | 1.23 |
| w29 | 1 | 0.10636 | 1.179 |
| w30 | 2 | -0.069771 | 0.327 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 1 | 0.079526 | 2.174 |
| w24 | 5 | 0.009617 | -6.288 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.014334 | -0.589 |
| w27 | 6 | -0.175921 | -6.528 |
| w28 | 4 | 0.007987 | 3.943 |
| w29 | 2 | -0.134214 | 0.364 |
| w30 | 1 | 0.022913 | 1.055 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.223586 | -18.497 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 1 | 0.05557 | 0.956 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.077304 | 1.807 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.03408 | -2.741 |
| w13 | 2 | -0.010567 | -0.664 |
| w14 | 2 | -0.016442 | -1.65 |
| w15 | 16 | -0.06171 | -19.644 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.035819 | 2.8 |
| w18 | 7 | -0.000342 | -1.692 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.112061 | 0.578 |
| w23 | 6 | 0.066773 | 0.372 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.028231 | 0.637 |
| w26 | 11 | -0.061586 | 4.755 |
| w27 | 2 | -0.085606 | -1.003 |
| w28 | 7 | -0.000176 | -0.777 |
| w29 | 12 | -0.054953 | -3.405 |
| w30 | 5 | -0.049393 | 1.316 |
| w31 | 5 | 0.0809 | 1.575 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

25689 coin-days, 1197 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 50 of 392 changes (13 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 31.8 % | 174 | 35.0 | 46.9 | 28 | -0.145 % |
| choppy | 23.9 % | 236 | 23.0 | 26.1 | 1157 | -0.137 % |
| falling | 44.3 % | 193 | 58.0 | 58.9 | 12 | 0.489 % |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 32 of 356 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 44.3 % | 185 | 64.0 | 61.5 | 577 | -0.255 % |
| agitated | 29.6 % | 157 | 40.0 | 48.4 | 266 | 0.005 % |
| unknown | 26.1 % | 225 | 19.0 | 29.8 | 354 | -0.031 % |

**Regime**: false changes 58 of 644 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 9.9 % | 101 | 18.0 | 25.1 | 14 | -0.493 % |
| rising agitated | 13.3 % | 90 | 28.0 | 37.8 | 2 | 0.019 % |
| choppy calm | 11.7 % | 140 | 19.0 | 21.5 | 561 | -0.256 % |
| choppy agitated | 5.6 % | 80 | 18.0 | 17.9 | 261 | -0.000 % |
| falling calm | 22.7 % | 134 | 29.5 | 43.5 | 2 | 1.635 % |
| falling agitated | 10.7 % | 85 | 29.0 | 32.4 | 3 | 0.405 % |
| unknown | 26.1 % | 225 | 19.0 | 29.8 | 354 | -0.031 % |
