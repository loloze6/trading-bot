# Backtest of 074-01.b1.d3.d2_agitated-deep-run-fade_1d

- Plan: `../../../../../03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d3.d2_agitated-deep-run-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 1 | -0.006765 | -0.129 |
| w2 | 2 | 0.048753 | 1.101 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | 0.173727 | 11.863 |
| w8 | 0 | None | 0.0 |
| w9 | 4 | 0.083484 | 6.459 |
| w10 | 0 | 0.119954 | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.065017 | -3.829 |
| w13 | 3 | -0.047537 | -0.914 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.203467 | 14.574 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.127084 | 7.975 |
| w20 | 5 | 0.067253 | 8.723 |
| w21 | 7 | -0.020771 | -1.599 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.048728 | -3.129 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.047892 | 2.212 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.017434 | 0.362 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.000339 | 0.738 |
| w31 | 9 | 0.031231 | 5.303 |
| w32 | 4 | -0.013498 | -1.977 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.009879 | 0.28 |
| w8 | 0 | None | 0.0 |
| w9 | 8 | 0.100416 | 7.588 |
| w10 | 1 | 0.122608 | 2.572 |
| w11 | 2 | -0.075424 | -3.814 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.127856 | 4.912 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.029481 | -1.025 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.0082 | 3.49 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.060481 | -2.843 |
| w24 | 1 | -0.135216 | -4.58 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.135191 | 10.546 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.05251 | 3.998 |
| w29 | 1 | 0.031273 | 0.089 |
| w30 | 9 | -0.074554 | -6.155 |
| w31 | 5 | -0.028663 | -1.251 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | 0.086999 | 0.0 |
| w13 | 5 | 0.099506 | 4.98 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 1 | -0.029333 | -0.391 |
| w17 | 5 | 0.051041 | 1.913 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | 0.0449 | 0.0 |
| w21 | 0 | 0.00473 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.013003 | -0.86 |
| w25 | 2 | -0.012694 | -1.195 |
| w26 | 1 | 0.098439 | 1.549 |
| w27 | 1 | 0.112248 | 7.981 |
| w28 | 4 | 0.076065 | 3.327 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.017672 | 1.22 |
| w31 | 5 | 0.050008 | 1.889 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | 0.082224 | 2.652 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.018663 | 0.4 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.125839 | 15.325 |
| w21 | 4 | -0.027966 | -1.734 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.068703 | 0.489 |
| w24 | 4 | 0.064648 | 1.203 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.048 | 3.349 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.10051 | -6.495 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.087131 | 3.793 |
| w31 | 3 | 0.056593 | 2.235 |
| w32 | 3 | 0.254649 | 21.488 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 12 | 0.166114 | 27.287 |
| w10 | 2 | 0.088181 | 2.046 |
| w11 | 1 | -0.02011 | -0.421 |
| w12 | 2 | 0.062817 | 2.692 |
| w13 | 4 | -0.066481 | -2.148 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | -0.029217 | -0.364 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.028764 | 0.831 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.079625 | -5.747 |
| w20 | 7 | 0.01558 | 1.971 |
| w21 | 5 | -0.051045 | -2.995 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.050954 | 5.974 |
| w27 | 3 | -0.017228 | -1.531 |
| w28 | 8 | 0.227644 | 26.582 |
| w29 | 0 | 0.021934 | 0.0 |
| w30 | 4 | -0.015093 | -0.408 |
| w31 | 6 | 0.027798 | 3.022 |
| w32 | 2 | -0.006775 | -0.773 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.065391 | 1.748 |
| w19 | 2 | 0.099419 | 3.612 |
| w20 | 6 | 0.023972 | 3.722 |
| w21 | 5 | 0.014294 | 0.933 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.04747 | 1.825 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.029042 | 1.567 |
| w26 | 9 | 0.137186 | 12.313 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.09745 | -22.652 |
| w29 | 1 | 0.028957 | 0.162 |
| w30 | 7 | -0.046471 | -2.394 |
| w31 | 5 | 0.044744 | 1.862 |
| w32 | 4 | 0.004185 | -0.713 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | -0.080928 | -4.254 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.048241 | -3.119 |
| w21 | 5 | -0.00814 | -1.19 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.072943 | 3.18 |
| w26 | 10 | -0.037291 | -4.073 |
| w27 | 3 | -0.071344 | -7.276 |
| w28 | 9 | -0.050582 | -7.069 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.125722 | -10.443 |
| w31 | 1 | -0.006395 | -0.449 |
| w32 | 1 | -0.040345 | -1.642 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.195545 | 11.927 |
| w21 | 3 | 0.053931 | 2.814 |
| w22 | 2 | 0.053927 | 0.81 |
| w23 | 3 | 0.088101 | 4.271 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.179623 | 15.561 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.026958 | -3.971 |
| w29 | 1 | 0.002482 | -0.223 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | 0.034843 | 0.907 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.028226 | 1.369 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.03652 | 0.801 |
| w26 | 1 | -0.07441 | -2.036 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.033768 | -3.233 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.050033 | 2.355 |
| w26 | 12 | -0.184189 | -19.064 |
| w27 | 1 | 0.070413 | 0.979 |
| w28 | 10 | 0.059002 | 5.119 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.068883 | -6.729 |
| w31 | 11 | -0.117392 | -10.795 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 11 | 0.072769 | 6.537 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | 0.069474 | 7.837 |
| w29 | 1 | 0.040983 | 0.261 |
| w30 | 4 | -0.012957 | -0.27 |
| w31 | 5 | -0.035568 | -2.136 |
| w32 | 2 | 0.068784 | 2.991 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | 0.126555 | 4.981 |
| w28 | 8 | 0.023554 | 3.373 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.125126 | -15.153 |
| w31 | 6 | -0.047347 | -2.535 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 10 | -0.059832 | -3.471 |
| w31 | 5 | -0.018302 | -0.674 |
| w32 | 1 | -0.128866 | -4.886 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | 0.086455 | 0.0 |
| w11 | 3 | 0.089333 | 2.885 |
| w12 | 6 | 0.10635 | 7.255 |
| w13 | 4 | 0.116862 | 5.422 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.051212 | 1.184 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.146219 | 5.994 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | 0.361371 | 31.582 |
| w21 | 4 | -0.092198 | -3.869 |
| w22 | 2 | 0.016153 | 0.095 |
| w23 | 1 | -0.370947 | -3.865 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.102103 | -10.621 |
| w26 | 5 | 0.067598 | 4.165 |
| w27 | 1 | 0.02023 | 0.097 |
| w28 | 7 | 0.02199 | 1.765 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | -0.17146 | -17.477 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 1 | 0.030433 | 0.098 |
| w12 | 1 | 0.09161 | 3.409 |
| w13 | 4 | 0.037272 | 0.849 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.046192 | -2.119 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | 0.130496 | 9.082 |
| w20 | 6 | -0.038076 | -4.264 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.082713 | -1.28 |
| w25 | 7 | -0.014788 | -0.496 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.31311 | -23.321 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.034585 | 0.154 |
| w32 | 2 | 0.030142 | -0.174 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.044648 | -0.332 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.044769 | 1.367 |
| w26 | 10 | 0.125715 | 17.749 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.021829 | -3.512 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.11807 | -7.917 |
| w31 | 2 | -0.243778 | -5.713 |
| w32 | 2 | 0.013295 | -0.555 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.005994 | -0.388 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.096389 | 9.26 |
| w29 | 1 | -0.006165 | -0.154 |
| w30 | 8 | -0.014317 | -0.101 |
| w31 | 5 | -0.071721 | -4.569 |
| w32 | 2 | -0.033472 | -1.273 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 2 | 0.10331 | 4.328 |
| w26 | 7 | 0.120393 | 9.364 |
| w27 | 1 | 0.134121 | 4.921 |
| w28 | 9 | -0.04841 | -7.147 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.027488 | -0.729 |
| w31 | 3 | 0.032351 | 1.088 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | 0.111624 | 0.953 |
| w28 | 5 | 0.073907 | 5.152 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.092354 | -5.55 |
| w31 | 4 | -0.018433 | -1.146 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | -0.049497 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.024086 | 0.385 |
| w26 | 6 | 0.186045 | 14.644 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.06204 | -5.455 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.189451 | -29.969 |
| w31 | 9 | 0.088806 | 4.789 |
| w32 | 5 | 0.034139 | 1.106 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.091209 | 8.663 |
| w27 | 1 | 0.12984 | 1.435 |
| w28 | 7 | -0.043615 | -4.034 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.113855 | -10.348 |
| w31 | 5 | 0.032351 | 0.952 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | -0.019083 | -0.53 |
| w21 | 1 | 0.006136 | 0.036 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.078769 | -9.298 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.017654 | 3.57 |
| w29 | 1 | -0.004611 | -0.189 |
| w30 | 4 | -0.021078 | -0.69 |
| w31 | 5 | 0.030043 | 1.189 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 6 | -0.16258 | -11.953 |
| w31 | 2 | 0.01879 | 0.299 |
| w32 | 0 | None | 0.0 |

