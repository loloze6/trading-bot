# Backtest of 058-01.g2.g1.g1.d1_agitated-decline-first-up-day-fade_1d

- Plan: `../../../../../03_test_plan/night8_fallingagitated_run/plans/058-01.g2.g1.g1.d1_agitated-decline-first-up-day-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.090638 | -2.203 |
| w2 | 6 | 0.061081 | 1.332 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 13 | 0.076226 | 5.073 |
| w8 | 0 | None | 0.0 |
| w9 | 14 | 0.221914 | 23.586 |
| w10 | 8 | 0.106256 | 2.725 |
| w11 | 0 | None | 0.0 |
| w12 | 7 | -0.143673 | -6.168 |
| w13 | 14 | 0.143273 | 7.3 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | 0.093747 | 8.631 |
| w18 | 1 | -0.025499 | -0.483 |
| w19 | 2 | 0.127213 | 1.244 |
| w20 | 17 | 0.145563 | 17.09 |
| w21 | 14 | 0.015088 | 0.474 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.048728 | -3.138 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.029735 | 1.236 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | 0.051011 | 1.942 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.00595 | 0.497 |
| w31 | 16 | 0.11167 | 11.164 |
| w32 | 8 | -0.007047 | -1.565 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | -0.042593 | -1.467 |
| w8 | 0 | None | 0.0 |
| w9 | 15 | 0.114786 | 12.958 |
| w10 | 5 | 0.017526 | -1.04 |
| w11 | 5 | 0.027419 | 0.74 |
| w12 | 0 | None | 0.0 |
| w13 | 12 | 0.153585 | 7.261 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | -0.009055 | -0.146 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.012556 | -0.841 |
| w18 | 1 | -0.035714 | -0.421 |
| w19 | 0 | None | 0.0 |
| w20 | 20 | 0.125789 | 14.925 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.023737 | -0.965 |
| w24 | 1 | -0.135216 | -2.818 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.105558 | 8.606 |
| w27 | 0 | None | 0.0 |
| w28 | 14 | 0.072583 | 4.676 |
| w29 | 1 | 0.031273 | 0.572 |
| w30 | 12 | -0.050921 | -2.141 |
| w31 | 6 | 0.001446 | 0.126 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 4 | 0.101681 | 4.284 |
| w13 | 17 | 0.213507 | 12.28 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 6 | -0.01485 | -2.071 |
| w17 | 9 | 0.025979 | 1.06 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.0449 | 1.067 |
| w21 | 0 | -6.7e-05 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.013003 | -0.427 |
| w25 | 2 | 0.017067 | -0.024 |
| w26 | 5 | 0.04571 | 0.758 |
| w27 | 2 | 0.108331 | 2.25 |
| w28 | 10 | 0.069459 | 2.834 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.083625 | 4.238 |
| w31 | 9 | 0.067021 | 3.323 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 13 | 0.126832 | 5.955 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.007727 | -0.137 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.012871 | 0.087 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 25 | 0.278039 | 32.259 |
| w21 | 7 | -0.06026 | -3.856 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.097161 | 5.755 |
| w24 | 6 | -0.014486 | -2.427 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.081336 | 4.413 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.060361 | -3.504 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.017175 | 0.451 |
| w31 | 6 | 0.027871 | 0.367 |
| w32 | 9 | 0.036284 | 4.365 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 26 | 0.120444 | 20.83 |
| w10 | 6 | 0.048862 | 0.733 |
| w11 | 5 | 0.002503 | -0.351 |
| w12 | 5 | 0.077932 | 3.397 |
| w13 | 13 | 0.09674 | 2.996 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | -0.029217 | -0.234 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.002578 | -0.633 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.03026 | -1.098 |
| w20 | 20 | 0.042231 | 7.392 |
| w21 | 7 | 0.018391 | 1.054 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.104787 | 8.176 |
| w27 | 6 | 0.043234 | 0.659 |
| w28 | 21 | 0.221412 | 28.913 |
| w29 | 2 | 0.022981 | -0.066 |
| w30 | 7 | -0.075971 | -3.952 |
| w31 | 10 | 0.063441 | 6.129 |
| w32 | 4 | -0.062197 | -2.808 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.065391 | 0.806 |
| w19 | 7 | 0.002821 | 0.172 |
| w20 | 16 | 0.104841 | 9.801 |
| w21 | 7 | 0.006131 | 0.481 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | 0.143234 | 5.31 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.034222 | 0.801 |
| w26 | 13 | 0.073639 | 6.155 |
| w27 | 0 | None | 0.0 |
| w28 | 17 | -0.170146 | -26.321 |
| w29 | 2 | 0.082547 | 1.917 |
| w30 | 10 | -0.076699 | -3.009 |
| w31 | 8 | 0.119558 | 7.754 |
| w32 | 8 | -0.09459 | -6.431 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.117693 | -4.003 |
| w19 | 0 | None | 0.0 |
| w20 | 11 | 0.038959 | 0.931 |
| w21 | 9 | 0.018624 | 0.062 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.061297 | 1.229 |
| w26 | 20 | -0.040173 | -3.986 |
| w27 | 7 | -0.020602 | -4.538 |
| w28 | 19 | 0.105701 | 7.331 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | -0.020345 | -2.608 |
| w31 | 5 | 0.030734 | 0.283 |
| w32 | 2 | -0.040295 | -0.82 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 12 | 0.218367 | 12.713 |
| w21 | 6 | 0.054557 | 1.076 |
| w22 | 7 | -0.078437 | -2.892 |
| w23 | 7 | 0.159527 | 7.495 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.042123 | 0.673 |
| w26 | 12 | 0.068402 | 2.761 |
| w27 | 0 | None | 0.0 |
| w28 | 23 | 0.035616 | 2.186 |
| w29 | 1 | 0.002482 | -0.099 |
| w30 | 1 | 0.029002 | 1.099 |
| w31 | 7 | 0.090163 | 4.305 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 8 | -0.045689 | -1.69 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.011469 | -2.21 |
| w26 | 1 | -0.07441 | -1.864 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.052172 | 1.513 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.04476 | -1.355 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.057403 | 1.033 |
| w26 | 16 | -0.200039 | -18.604 |
| w27 | 1 | 0.070413 | 1.231 |
| w28 | 18 | 0.115117 | 8.165 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | -0.042321 | -2.478 |
| w31 | 14 | -0.103431 | -9.099 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 18 | -0.037508 | -5.293 |
| w27 | 1 | 0.053125 | 1.124 |
| w28 | 24 | 0.155087 | 20.336 |
| w29 | 1 | 0.040983 | 0.417 |
| w30 | 6 | -0.021783 | -0.467 |
| w31 | 7 | 0.021346 | 1.292 |
| w32 | 5 | -0.011938 | -0.733 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | 0.126555 | 1.258 |
| w28 | 21 | 0.099314 | 11.089 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.172939 | -10.006 |
| w31 | 10 | -0.028271 | -2.815 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 13 | -0.041507 | -0.941 |
| w31 | 8 | 0.043845 | 3.25 |
| w32 | 1 | -0.128866 | -2.463 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 7 | 0.147809 | 2.052 |
| w11 | 3 | 0.082248 | 2.756 |
| w12 | 12 | 0.03585 | 2.753 |
| w13 | 15 | 0.004404 | -3.958 |
| w14 | 1 | -0.015115 | -0.164 |
| w15 | 4 | -0.026952 | -0.639 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.081918 | 3.266 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 20 | 0.302472 | 29.127 |
| w21 | 8 | -0.079355 | -2.95 |
| w22 | 4 | 0.101783 | 2.331 |
| w23 | 4 | -0.202762 | -12.634 |
| w24 | 0 | None | 0.0 |
| w25 | 14 | -0.093582 | -9.139 |
| w26 | 6 | -0.095022 | -9.119 |
| w27 | 2 | -0.012201 | -1.44 |
| w28 | 18 | -0.14404 | -12.391 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 18 | -0.139887 | -13.328 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 3 | 0.025396 | 0.272 |
| w12 | 2 | 0.050092 | 1.405 |
| w13 | 14 | 0.121251 | 4.719 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | -0.031455 | -1.219 |
| w18 | 0 | None | 0.0 |
| w19 | 8 | 0.065592 | 2.114 |
| w20 | 14 | -0.054963 | -4.869 |
| w21 | 3 | 0.015862 | 0.046 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.106103 | -3.296 |
| w25 | 12 | -0.017224 | -2.769 |
| w26 | 3 | 0.031122 | 0.009 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.292595 | -18.401 |
| w30 | 4 | 0.039741 | 0.059 |
| w31 | 9 | -0.091367 | -3.875 |
| w32 | 7 | 0.115493 | 1.753 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.044648 | -0.964 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.085404 | 2.477 |
| w26 | 21 | 0.138238 | 14.809 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | 0.049011 | 1.701 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.083938 | -4.776 |
| w31 | 5 | -0.038139 | -1.464 |
| w32 | 4 | 0.034447 | 0.247 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.030727 | 0.33 |
| w26 | 7 | 0.003665 | -3.599 |
| w27 | 0 | None | 0.0 |
| w28 | 20 | -0.069709 | -5.389 |
| w29 | 2 | -0.004077 | -0.645 |
| w30 | 12 | 0.02726 | 3.49 |
| w31 | 11 | -0.060746 | -3.792 |
| w32 | 5 | -0.073963 | -4.787 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 6 | 0.096346 | 3.022 |
| w26 | 14 | 0.038259 | 1.015 |
| w27 | 2 | 0.083137 | 2.066 |
| w28 | 19 | 0.059754 | 5.422 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | -0.011441 | 0.954 |
| w31 | 5 | 0.071593 | 2.718 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.127188 | 4.249 |
| w28 | 10 | 0.153292 | 8.742 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.07634 | -3.557 |
| w31 | 9 | 0.047907 | 2.907 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | -0.049497 | -2.697 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.088304 | 1.158 |
| w26 | 14 | 0.089556 | 6.259 |
| w27 | 1 | 0.022859 | 0.326 |
| w28 | 16 | -0.047509 | -3.571 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.164366 | -11.579 |
| w31 | 15 | 0.013217 | 1.623 |
| w32 | 7 | -0.017926 | -1.494 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | 0.035929 | 2.103 |
| w27 | 1 | 0.12984 | 2.164 |
| w28 | 13 | 0.052315 | 3.678 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | 0.000811 | -0.12 |
| w31 | 7 | 0.069189 | 2.796 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 17 | 0.061056 | 5.279 |
| w21 | 1 | 0.006136 | 0.024 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | -0.081865 | -9.194 |
| w27 | 1 | 0.012317 | -0.285 |
| w28 | 23 | 0.01002 | 2.908 |
| w29 | 1 | -0.004611 | -0.212 |
| w30 | 5 | -0.020494 | -0.363 |
| w31 | 7 | 0.136834 | 8.085 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | -0.125337 | -6.155 |
| w31 | 5 | 0.067596 | 2.768 |
| w32 | 0 | None | 0.0 |

