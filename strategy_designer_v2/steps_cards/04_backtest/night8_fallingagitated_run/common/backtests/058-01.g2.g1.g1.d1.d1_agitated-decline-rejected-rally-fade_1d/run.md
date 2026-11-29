# Backtest of 058-01.g2.g1.g1.d1.d1_agitated-decline-rejected-rally-fade_1d

- Plan: `../../../../../03_test_plan/night8_fallingagitated_run/plans/058-01.g2.g1.g1.d1.d1_agitated-decline-rejected-rally-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.082596 | -0.993 |
| w2 | 4 | 0.054709 | 0.628 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 9 | 0.140725 | 4.287 |
| w8 | 0 | None | 0.0 |
| w9 | 13 | 0.213351 | 13.44 |
| w10 | 7 | 0.10362 | 2.918 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | -0.085266 | -1.418 |
| w13 | 10 | 0.141984 | 5.068 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 18 | 0.132254 | 6.318 |
| w18 | 1 | -0.025499 | -0.128 |
| w19 | 1 | 0.131334 | 0.767 |
| w20 | 10 | 0.122934 | 11.672 |
| w21 | 5 | -0.010684 | -0.055 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.048728 | -3.013 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.011327 | -0.355 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.024428 | 0.047 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.000702 | 0.154 |
| w31 | 15 | 0.064947 | 3.147 |
| w32 | 7 | 0.024126 | 0.632 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | -0.037776 | -0.569 |
| w8 | 0 | None | 0.0 |
| w9 | 13 | 0.140018 | 10.684 |
| w10 | 4 | 0.036018 | -0.118 |
| w11 | 4 | 0.031386 | 0.933 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.167177 | 3.53 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | -0.009055 | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | -0.043223 | -1.561 |
| w18 | 0 | -0.035714 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | 0.173987 | 11.89 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.019468 | -0.534 |
| w24 | 1 | -0.135216 | -2.985 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.051233 | 1.245 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.090233 | 3.901 |
| w29 | 1 | 0.031273 | 0.289 |
| w30 | 8 | -0.049235 | -0.728 |
| w31 | 5 | 0.003955 | 0.115 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 3 | 0.084069 | 1.321 |
| w13 | 13 | 0.211216 | 6.44 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 5 | -0.033904 | -1.741 |
| w17 | 7 | -0.002651 | 0.012 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.0449 | 0.276 |
| w21 | 0 | 0.023174 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.013003 | -0.345 |
| w25 | 1 | -0.003383 | -0.3 |
| w26 | 3 | 0.067003 | 1.449 |
| w27 | 1 | 0.077992 | 0.185 |
| w28 | 8 | 0.069128 | 1.558 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.045419 | 1.09 |
| w31 | 8 | 0.067585 | 1.932 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | 0.127457 | 5.583 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.006355 | -0.062 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.011187 | -0.812 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 13 | 0.190298 | 13.771 |
| w21 | 4 | -0.004926 | -0.137 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.095706 | 1.823 |
| w24 | 5 | -0.013967 | -2.011 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.026206 | -0.085 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.084607 | -1.724 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.02916 | -0.592 |
| w31 | 5 | 0.018345 | 0.051 |
| w32 | 7 | 0.010801 | 1.533 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 22 | 0.097761 | 10.497 |
| w10 | 5 | 0.156517 | 2.051 |
| w11 | 3 | -0.000169 | -0.144 |
| w12 | 3 | 0.040208 | 0.784 |
| w13 | 8 | 0.106414 | 1.886 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | -0.029217 | -0.365 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.015638 | 0.087 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | -0.075757 | -1.017 |
| w20 | 9 | 0.007418 | 0.941 |
| w21 | 5 | 0.009861 | 0.336 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | 0.106334 | 3.947 |
| w27 | 6 | 0.000479 | -0.761 |
| w28 | 21 | 0.068113 | 4.947 |
| w29 | 2 | 0.020045 | -0.064 |
| w30 | 7 | -0.069336 | -1.353 |
| w31 | 9 | 0.051358 | 2.289 |
| w32 | 3 | -0.094353 | -1.975 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.065391 | 0.347 |
| w19 | 3 | 0.084373 | 2.97 |
| w20 | 9 | 0.140723 | 11.202 |
| w21 | 5 | -0.046709 | -0.615 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.118327 | 4.664 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.051698 | 0.467 |
| w26 | 8 | -0.026586 | -2.092 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | -0.214687 | -19.99 |
| w29 | 2 | 0.086438 | 2.599 |
| w30 | 10 | -0.059004 | -0.567 |
| w31 | 8 | 0.129924 | 4.904 |
| w32 | 8 | -0.101513 | -4.091 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | -0.080928 | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.038231 | 0.79 |
| w21 | 4 | 0.009264 | 0.131 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.066392 | 0.378 |
| w26 | 14 | -0.056759 | -2.72 |
| w27 | 7 | 0.032285 | -0.242 |
| w28 | 12 | -0.015123 | -1.89 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.031608 | 0.546 |
| w31 | 5 | 0.038225 | 0.302 |
| w32 | 1 | -0.041246 | -0.368 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | 0.250014 | 14.519 |
| w21 | 1 | 0.036202 | 0.237 |
| w22 | 4 | -0.110388 | -1.804 |
| w23 | 5 | 0.005754 | -0.096 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.057269 | 0.754 |
| w26 | 8 | -0.003161 | -2.078 |
| w27 | 0 | None | 0.0 |
| w28 | 19 | 0.003631 | -0.012 |
| w29 | 1 | 0.002482 | -0.043 |
| w30 | 1 | 0.029002 | 0.378 |
| w31 | 6 | 0.086849 | 2.172 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.071709 | -1.743 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.073334 | 1.172 |
| w26 | 1 | -0.07441 | -1.09 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.044514 | 0.598 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.003347 | 0.092 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | 0.055613 | 0.0 |
| w26 | 10 | -0.204057 | -12.088 |
| w27 | 0 | 0.070413 | 0.0 |
| w28 | 14 | -0.022888 | -1.843 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.03829 | 1.248 |
| w31 | 12 | -0.047805 | -2.574 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 11 | -0.02865 | -1.994 |
| w27 | 1 | 0.053125 | 0.452 |
| w28 | 21 | -0.011035 | 0.543 |
| w29 | 1 | 0.040983 | 0.167 |
| w30 | 6 | -0.057502 | -1.83 |
| w31 | 6 | 0.020699 | 0.844 |
| w32 | 2 | -0.13761 | -3.279 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | 0.126555 | 0.0 |
| w28 | 19 | 0.037582 | 2.285 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.067446 | -2.895 |
| w31 | 7 | -0.072224 | -3.319 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | 0.018267 | 1.233 |
| w31 | 8 | 0.021332 | 1.001 |
| w32 | 1 | -0.128866 | -0.788 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 4 | 0.155119 | 1.627 |
| w11 | 3 | 0.103435 | 4.458 |
| w12 | 9 | 0.063816 | 3.083 |
| w13 | 10 | 0.039037 | 0.554 |
| w14 | 1 | -0.015115 | -0.081 |
| w15 | 1 | -0.128208 | -2.402 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.03427 | 0.242 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 13 | 0.300583 | 18.733 |
| w21 | 4 | -0.043982 | -0.564 |
| w22 | 2 | -0.003981 | -0.156 |
| w23 | 4 | -0.28502 | -10.322 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.045309 | -3.108 |
| w26 | 1 | -0.013871 | -0.258 |
| w27 | 1 | -0.022999 | -1.659 |
| w28 | 15 | -0.209436 | -12.021 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 14 | -0.177528 | -9.578 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 3 | 0.009172 | -0.105 |
| w12 | 2 | 0.057307 | 1.52 |
| w13 | 10 | 0.164795 | 4.332 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | -0.008834 | -0.424 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | 0.118028 | 4.379 |
| w20 | 9 | -0.045607 | -2.07 |
| w21 | 1 | 0.020986 | 0.088 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.099555 | -1.806 |
| w25 | 10 | -0.011739 | -1.557 |
| w26 | 2 | 0.007985 | -0.154 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.242733 | -10.916 |
| w30 | 2 | 0.016031 | -0.325 |
| w31 | 6 | -0.096518 | -2.404 |
| w32 | 3 | 0.041149 | -0.093 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.044648 | -0.57 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.101441 | 2.844 |
| w26 | 13 | 0.144454 | 9.463 |
| w27 | 0 | None | 0.0 |
| w28 | 14 | -0.014552 | -1.77 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.059277 | -2.971 |
| w31 | 4 | -0.024674 | 0.446 |
| w32 | 3 | 0.063857 | 0.581 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | 0.030727 | 0.0 |
| w26 | 4 | -0.032342 | -3.437 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | -0.09701 | -4.627 |
| w29 | 2 | -0.004436 | -0.473 |
| w30 | 9 | 0.105186 | 3.551 |
| w31 | 9 | -0.116128 | -4.15 |
| w32 | 2 | -0.076733 | -1.225 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 6 | 0.086278 | 1.301 |
| w26 | 9 | 0.057125 | 1.274 |
| w27 | 2 | 0.113192 | 0.808 |
| w28 | 17 | -0.036916 | -2.833 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.06878 | 3.316 |
| w31 | 4 | 0.065549 | 1.018 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.117689 | 1.92 |
| w28 | 8 | 0.091028 | 2.592 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.030693 | -0.145 |
| w31 | 6 | 0.059972 | 1.784 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | -0.049497 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.059895 | 0.464 |
| w26 | 8 | 0.075204 | 1.9 |
| w27 | 1 | 0.022859 | 0.165 |
| w28 | 12 | -0.060065 | -2.164 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.051378 | -2.413 |
| w31 | 12 | 0.010235 | 0.795 |
| w32 | 7 | -0.018059 | -1.091 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.004946 | -1.212 |
| w27 | 0 | 0.12984 | 0.0 |
| w28 | 10 | -0.006072 | -0.136 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.06126 | 3.053 |
| w31 | 4 | 0.033452 | 0.621 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | 0.044202 | 2.734 |
| w21 | 0 | 0.006136 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | -0.011868 | -0.754 |
| w27 | 1 | 0.012317 | -0.106 |
| w28 | 19 | -0.057766 | -2.109 |
| w29 | 1 | -0.004611 | -0.097 |
| w30 | 5 | -0.042642 | -0.461 |
| w31 | 7 | 0.150037 | 5.673 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | -0.172497 | -7.821 |
| w31 | 5 | 0.070336 | 1.523 |
| w32 | 0 | None | 0.0 |

