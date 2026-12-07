# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | 0.147008 | 7.922 |
| w2 | 9 | 0.079798 | 5.607 |
| w3 | 0 | None | 0.0 |
| w4 | 15 | -0.121739 | -21.998 |
| w5 | 24 | 0.092725 | 26.03 |
| w6 | 20 | 9.9e-05 | 4.321 |
| w7 | 26 | 0.012032 | -2.579 |
| w8 | 0 | None | 0.0 |
| w9 | 6 | -0.003875 | -2.708 |
| w10 | 0 | None | 0.0 |
| w11 | 25 | -0.02909 | 2.13 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.328342 | 22.965 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.024415 | 6.523 |
| w16 | 23 | 0.025027 | 7.595 |
| w17 | 27 | 0.145995 | 18.481 |
| w18 | 0 | None | 0.0 |
| w19 | 6 | 0.044658 | 1.515 |
| w20 | 13 | 0.159454 | 10.531 |
| w21 | 9 | 0.22877 | 12.844 |
| w22 | 3 | 0.080841 | 4.201 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.05864 | 1.976 |
| w25 | 29 | 0.095452 | 21.607 |
| w26 | 16 | 0.141621 | 12.735 |
| w27 | 5 | 0.062319 | 5.055 |
| w28 | 15 | 0.147352 | 12.703 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.09108 | -7.484 |
| w31 | 19 | -0.076088 | -21.037 |
| w32 | 6 | 0.0001 | -0.523 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 5 | -0.083384 | -3.034 |
| w4 | 27 | -0.014894 | 0.398 |
| w5 | 29 | 0.004901 | 8.475 |
| w6 | 17 | 0.073921 | 11.139 |
| w7 | 2 | 0.022242 | 0.378 |
| w8 | 0 | None | 0.0 |
| w9 | 1 | 0.021154 | 0.474 |
| w10 | 19 | 0.034258 | 7.834 |
| w11 | 9 | 0.169271 | 14.157 |
| w12 | 0 | None | 0.0 |
| w13 | 16 | 0.043285 | -5.183 |
| w14 | 0 | None | 0.0 |
| w15 | 22 | 0.092205 | 17.572 |
| w16 | 16 | 0.069346 | 8.886 |
| w17 | 18 | 0.16018 | 14.815 |
| w18 | 6 | 0.025328 | 1.169 |
| w19 | 0 | None | 0.0 |
| w20 | 14 | 0.121154 | 8.925 |
| w21 | 8 | 0.315312 | 21.323 |
| w22 | 4 | 0.11901 | 5.645 |
| w23 | 12 | 0.026379 | 0.42 |
| w24 | 0 | None | 0.0 |
| w25 | 22 | 0.127819 | 22.034 |
| w26 | 6 | 0.051931 | 0.996 |
| w27 | 18 | 0.033612 | 8.533 |
| w28 | 15 | -0.116227 | -14.774 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | -0.099161 | -11.057 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 385 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 3 | 0.067385 | 2.814 |
| w10 | 0 | None | 0.0 |
| w11 | 9 | -0.003728 | -1.383 |
| w12 | 0 | None | 0.0 |
| w13 | 20 | 0.041888 | -5.102 |
| w14 | 0 | None | 0.0 |
| w15 | 24 | -0.067019 | -8.334 |
| w16 | 24 | -0.003546 | 11.022 |
| w17 | 11 | 0.066905 | 4.019 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.160651 | 0.0 |
| w22 | 0 | 0.151928 | 0.0 |
| w23 | 5 | -0.018057 | -0.502 |
| w24 | 1 | 0.197334 | 7.655 |
| w25 | 22 | 0.069182 | 4.692 |
| w26 | 15 | -0.080899 | -9.032 |
| w27 | 14 | -0.03272 | 3.168 |
| w28 | 15 | 0.078691 | 7.242 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | 0.349363 | 18.748 |
| w32 | 5 | -0.004122 | -0.455 |

- BCHUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 10 | 0.104023 | 4.246 |
| w10 | 11 | 0.030379 | 1.84 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | 0.072712 | 3.21 |
| w13 | 18 | 0.169271 | 13.584 |
| w14 | 0 | None | 0.0 |
| w15 | 14 | -0.025993 | -5.647 |
| w16 | 28 | 0.055448 | 13.78 |
| w17 | 21 | 0.324971 | 39.019 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 30 | 0.225814 | 22.303 |
| w21 | 9 | 0.303297 | 20.535 |
| w22 | 0 | None | 0.0 |
| w23 | 13 | 0.091593 | 9.449 |
| w24 | 10 | 0.180942 | 10.243 |
| w25 | 34 | 0.036744 | 1.402 |
| w26 | 4 | 0.13928 | 5.112 |
| w27 | 3 | 0.111681 | 5.431 |
| w28 | 12 | -0.05906 | -6.759 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.113755 | 5.802 |
| w31 | 7 | 0.33247 | 19.329 |
| w32 | 18 | 0.044835 | -1.132 |

- ETHUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 11 | 0.085266 | 7.996 |
| w5 | 22 | 0.0052 | 6.393 |
| w6 | 10 | 0.158468 | 11.728 |
| w7 | 14 | -0.097858 | -9.949 |
| w8 | 0 | None | 0.0 |
| w9 | 16 | 0.101175 | 5.279 |
| w10 | 9 | 0.154348 | 8.885 |
| w11 | 1 | 0.121535 | 5.123 |
| w12 | 2 | -0.006329 | -0.527 |
| w13 | 21 | 0.050466 | 1.699 |
| w14 | 0 | None | 0.0 |
| w15 | 10 | 0.111102 | 14.975 |
| w16 | 12 | 0.153982 | 17.635 |
| w17 | 21 | 0.086517 | 13.166 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 26 | 0.180524 | 22.577 |
| w21 | 8 | -0.000219 | -3.884 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.153102 | 10.197 |
| w25 | 29 | -0.055077 | -6.832 |
| w26 | 21 | 0.197531 | 20.949 |
| w27 | 9 | -0.023422 | -0.762 |
| w28 | 20 | 0.140319 | 9.01 |
| w29 | 11 | 0.070432 | 12.357 |
| w30 | 6 | -0.062507 | -3.738 |
| w31 | 8 | 0.159048 | 11.923 |
| w32 | 3 | 0.058811 | 2.336 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 12 | 0.202097 | 17.56 |
| w14 | 6 | 0.158336 | 11.316 |
| w15 | 18 | 0.057765 | 8.156 |
| w16 | 18 | 0.13026 | 23.319 |
| w17 | 10 | 0.070271 | 8.279 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 17 | 0.099088 | 8.018 |
| w21 | 5 | -0.080091 | -3.337 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | 0.004381 | -1.379 |
| w24 | 10 | 0.058099 | 6.168 |
| w25 | 36 | 0.122555 | 7.322 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.066267 | -1.285 |
| w28 | 15 | 0.018391 | 0.229 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | -0.021373 | -5.911 |
| w31 | 12 | 0.18922 | 10.643 |
| w32 | 7 | -0.049637 | -5.784 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 13 | 0.001512 | -2.414 |
| w16 | 23 | 0.147979 | 27.665 |
| w17 | 13 | 0.074208 | 6.641 |
| w18 | 13 | 0.242476 | 22.832 |
| w19 | 0 | None | 0.0 |
| w20 | 9 | 0.013058 | -1.21 |
| w21 | 10 | 0.190089 | 11.344 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.01943 | 1.786 |
| w25 | 35 | -0.057075 | -19.893 |
| w26 | 1 | 0.052302 | 0.288 |
| w27 | 23 | -0.047793 | -4.112 |
| w28 | 20 | 0.055178 | 0.328 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.006002 | -6.996 |
| w31 | 2 | -0.026189 | -1.464 |
| w32 | 7 | -0.113074 | -9.425 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | 0.237713 | 17.578 |
| w18 | 13 | -0.063351 | -3.194 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | 0.03946 | -0.142 |
| w21 | 13 | -0.066969 | -10.639 |
| w22 | 2 | 0.097854 | 4.094 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.082381 | 9.036 |
| w25 | 38 | -0.05409 | -18.673 |
| w26 | 0 | None | 0.0 |
| w27 | 19 | 0.045332 | 12.523 |
| w28 | 18 | -0.015369 | -5.769 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | 0.118984 | 9.287 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 20 | 0.289154 | 24.297 |
| w18 | 5 | -0.018867 | -1.286 |
| w19 | 0 | None | 0.0 |
| w20 | 14 | 0.21321 | 13.496 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | 0.264206 | 14.451 |
| w23 | 5 | -0.096498 | -5.308 |
| w24 | 2 | -0.038236 | -1.094 |
| w25 | 7 | 0.204563 | 14.519 |
| w26 | 4 | -0.026312 | -0.875 |
| w27 | 20 | -0.048123 | -4.308 |
| w28 | 8 | -0.093644 | -4.944 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 11 | 0.108688 | 6.13 |
| w21 | 5 | -0.004885 | -2.319 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.178529 | 22.005 |
| w25 | 36 | -0.008469 | -12.642 |
| w26 | 0 | None | 0.0 |
| w27 | 19 | -0.012423 | 3.603 |
| w28 | 13 | -0.011808 | -5.544 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | -0.114522 | -14.965 |
| w31 | 17 | 0.061039 | 2.02 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.068822 | -0.026 |
| w25 | 34 | 0.10277 | 9.072 |
| w26 | 1 | -0.011691 | -0.416 |
| w27 | 18 | -0.068095 | -2.673 |
| w28 | 15 | 0.040757 | -0.449 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.037583 | -4.742 |
| w31 | 5 | -0.04908 | -1.869 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | 0.203515 | 24.298 |
| w25 | 34 | 0.099309 | 20.521 |
| w26 | 0 | -0.010945 | 0.0 |
| w27 | 3 | -0.024114 | -1.115 |
| w28 | 11 | -0.005449 | -4.739 |
| w29 | 9 | -0.02816 | -2.588 |
| w30 | 15 | -0.178081 | -21.348 |
| w31 | 7 | -0.068203 | -3.033 |
| w32 | 13 | -0.107671 | -9.041 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | 0.021385 | 0.366 |
| w28 | 16 | -0.040389 | -6.304 |
| w29 | 1 | -0.025666 | -0.317 |
| w30 | 11 | -0.043226 | -7.625 |
| w31 | 11 | 0.007837 | -1.29 |
| w32 | 8 | -0.06976 | -6.135 |

- ZECUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 13 | 0.002042 | -1.331 |
| w8 | 0 | None | 0.0 |
| w9 | 5 | 0.002848 | -3.274 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.097748 | 4.782 |
| w12 | 4 | 0.127903 | 5.637 |
| w13 | 23 | 0.026934 | 5.976 |
| w14 | 4 | -0.005795 | 0.33 |
| w15 | 15 | 0.028648 | 0.457 |
| w16 | 23 | 0.007585 | 11.614 |
| w17 | 24 | 0.219063 | 27.483 |
| w18 | 11 | -0.021912 | -1.147 |
| w19 | 0 | 0.195876 | 0.0 |
| w20 | 9 | 0.130442 | 8.998 |
| w21 | 6 | 0.032599 | 0.38 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.225465 | 17.328 |
| w24 | 1 | -0.001902 | -0.066 |
| w25 | 34 | 0.03817 | -4.69 |
| w26 | 7 | 0.068564 | 3.814 |
| w27 | 22 | -0.023523 | 3.726 |
| w28 | 18 | 0.07343 | 4.76 |
| w29 | 2 | 0.08338 | 3.084 |
| w30 | 30 | -0.04852 | 9.911 |
| w31 | 6 | -0.024949 | -1.957 |
| w32 | 10 | -0.099089 | -4.749 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 6 | -0.028546 | -5.883 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.015796 | 0.597 |
| w12 | 0 | None | 0.0 |
| w13 | 24 | 0.02164 | -8.311 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.170449 | 11.726 |
| w16 | 31 | -0.011964 | 12.384 |
| w17 | 25 | 0.23328 | 37.856 |
| w18 | 0 | None | 0.0 |
| w19 | 6 | 0.014589 | 0.445 |
| w20 | 17 | 0.107122 | 5.15 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 42 | 0.226119 | 39.876 |
| w26 | 10 | 0.024663 | 2.386 |
| w27 | 10 | 0.065394 | 4.839 |
| w28 | 2 | 0.043485 | 1.201 |
| w29 | 16 | -0.211748 | -22.729 |
| w30 | 19 | -0.031417 | -1.244 |
| w31 | 19 | 0.022689 | -1.345 |
| w32 | 10 | -0.132944 | -7.011 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 21 | -0.0717 | -11.859 |
| w21 | 12 | 0.269463 | 15.687 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 22 | 0.106865 | 7.145 |
| w26 | 26 | 0.248772 | 24.006 |
| w27 | 18 | 0.016073 | 8.33 |
| w28 | 17 | -0.078314 | -9.385 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.071678 | 2.096 |
| w31 | 2 | 0.046654 | 0.853 |
| w32 | 5 | 0.067082 | 4.483 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 24 | 0.194632 | 23.391 |
| w21 | 7 | 0.138968 | 7.16 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | 0.209851 | 14.333 |
| w24 | 3 | -0.03803 | -0.613 |
| w25 | 28 | 0.008439 | -6.114 |
| w26 | 7 | 0.07903 | 6.662 |
| w27 | 29 | 0.068744 | 22.606 |
| w28 | 17 | 0.11994 | 8.499 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.035655 | 0.654 |
| w31 | 12 | 0.204504 | 15.056 |
| w32 | 4 | 0.059265 | 2.777 |

- INJUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | -0.014804 | -5.168 |
| w22 | 20 | -0.023795 | 5.215 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.053912 | 4.709 |
| w25 | 22 | 0.141737 | 6.403 |
| w26 | 7 | 0.074647 | 2.827 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | 0.036763 | -1.529 |
| w29 | 3 | 0.042721 | 2.561 |
| w30 | 16 | -0.075026 | -14.507 |
| w31 | 1 | -0.015257 | -1.337 |
| w32 | 13 | -0.075252 | -7.067 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 24 | -0.069584 | -15.288 |
| w26 | 21 | -0.006248 | -6.017 |
| w27 | 12 | 0.016467 | 1.993 |
| w28 | 15 | -0.093775 | -11.618 |
| w29 | 2 | 0.03884 | 1.944 |
| w30 | 8 | 0.032658 | -0.088 |
| w31 | 11 | -0.059015 | -6.916 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | 0.199102 | 11.758 |
| w32 | 16 | 0.028614 | 3.85 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 19 | -0.028386 | -9.407 |
| w21 | 6 | 0.169097 | 8.444 |
| w22 | 18 | 0.035383 | 5.072 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.062335 | 2.748 |
| w25 | 33 | -0.038667 | -13.402 |
| w26 | 5 | 0.127881 | 6.955 |
| w27 | 15 | -0.094052 | -6.742 |
| w28 | 12 | -0.00835 | -4.144 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | -0.093385 | -10.791 |
| w31 | 10 | 0.030921 | -0.638 |
| w32 | 12 | 0.048634 | 0.806 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.056936 | 1.393 |
| w21 | 8 | 0.177669 | 8.939 |
| w22 | 7 | -0.018514 | -0.948 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.139401 | 11.129 |
| w25 | 38 | 0.066497 | 11.605 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.015677 | 2.569 |
| w28 | 5 | 0.069586 | 1.839 |
| w29 | 3 | -0.007574 | -0.849 |
| w30 | 11 | -0.069503 | -9.845 |
| w31 | 7 | 0.000753 | -1.514 |
| w32 | 5 | -0.045486 | -3.152 |

- TAOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 6 | 0.002841 | -0.87 |
| w31 | 10 | 0.028038 | 2.269 |
| w32 | 8 | -0.130529 | -5.142 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 27 | 0.176148 | 13.396 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 16 | 0.269779 | 25.493 |
| w21 | 14 | -0.008207 | -2.557 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.171685 | 6.707 |
| w25 | 29 | -0.053091 | -6.952 |
| w26 | 15 | 0.140563 | 9.153 |
| w27 | 7 | 0.041844 | 3.715 |
| w28 | 12 | -0.005359 | -4.291 |
| w29 | 10 | -0.010912 | 0.232 |
| w30 | 8 | -0.019722 | -3.649 |
| w31 | 12 | -0.049299 | -3.288 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 8 | -0.014628 | -0.071 |
| w28 | 4 | -0.009603 | -1.607 |
| w29 | 5 | -0.006511 | -0.409 |
| w30 | 5 | -0.041368 | -4.678 |
| w31 | 17 | -0.08215 | -7.289 |
| w32 | 7 | 0.031801 | 0.804 |

