# Backtest of 135-01_rising-market-shock-next-rise_1d

- Plan: `../../../../../03_test_plan/n1217_model_run/plans/135-01_rising-market-shock-next-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 83 | 0.04118 | 2.944 |
| w2 | 81 | 0.000618 | 22.008 |
| w3 | 88 | 0.040223 | 48.123 |
| w4 | 77 | -0.060484 | 0.967 |
| w5 | 67 | 0.042555 | 58.578 |
| w6 | 79 | -0.056998 | 36.277 |
| w7 | 31 | -0.274511 | -18.78 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.080565 | -2.232 |
| w11 | 78 | -0.088223 | 23.31 |
| w12 | 15 | -0.076332 | -10.053 |
| w13 | 4 | -0.102955 | -8.575 |
| w14 | 61 | 0.012052 | 15.62 |
| w15 | 87 | -0.075922 | 43.163 |
| w16 | 77 | 0.055668 | 34.569 |
| w17 | 14 | -0.062181 | -4.912 |
| w18 | 37 | -0.160313 | -15.829 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 55 | -0.078971 | 8.643 |
| w23 | 57 | 0.031976 | -5.167 |
| w24 | 39 | 0.062115 | 18.519 |
| w25 | 73 | 0.020089 | 19.946 |
| w26 | 38 | -0.052543 | -9.467 |
| w27 | 45 | 0.093369 | 26.166 |
| w28 | 39 | -0.100898 | -13.259 |
| w29 | 71 | -0.114255 | -4.585 |
| w30 | 31 | -0.020649 | -8.78 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.01102 | 0.0 |
| w2 | 53 | -0.130379 | -11.359 |
| w3 | 0 | None | 0.0 |
| w4 | 15 | 0.076316 | 4.956 |
| w5 | 61 | -0.0853 | 24.749 |
| w6 | 80 | 0.107086 | 53.486 |
| w7 | 46 | -0.138487 | -10.941 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 34 | -0.068928 | 0.282 |
| w11 | 66 | 0.137787 | 9.874 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.150914 | -11.146 |
| w14 | 12 | 7.3e-05 | 1.19 |
| w15 | 27 | 0.162039 | 27.78 |
| w16 | 77 | 0.005097 | 16.12 |
| w17 | 14 | -0.061408 | -4.194 |
| w18 | 14 | -0.102803 | -6.98 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 15 | -0.115966 | -5.59 |
| w22 | 61 | -0.137266 | -10.089 |
| w23 | 9 | -0.088975 | -7.899 |
| w24 | 0 | None | 0.0 |
| w25 | 29 | -0.123974 | -8.425 |
| w26 | 25 | 0.003965 | -3.624 |
| w27 | 29 | -0.010241 | 3.699 |
| w28 | 41 | -0.04038 | -7.595 |
| w29 | 20 | -0.018619 | -0.383 |
| w30 | 28 | -0.03683 | -9.204 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 220 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 38 | -0.145651 | -11.82 |
| w8 | 1 | -0.011921 | -0.23 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 26 | -0.04902 | -4.379 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | -0.140288 | -5.076 |
| w14 | 15 | -0.028303 | 0.347 |
| w15 | 62 | 0.047398 | 43.283 |
| w16 | 48 | -0.009048 | 33.688 |
| w17 | 38 | -0.090204 | -6.528 |
| w18 | 23 | -0.163042 | -11.925 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.036985 | 0.0 |
| w22 | 14 | -0.087398 | -3.335 |
| w23 | 65 | -0.018785 | 37.559 |
| w24 | 35 | -0.030611 | -1.381 |
| w25 | 15 | -0.071577 | -6.611 |
| w26 | 6 | -0.031994 | -0.689 |
| w27 | 21 | 0.043443 | 9.497 |
| w28 | 65 | 0.01238 | 4.036 |
| w29 | 42 | 0.046094 | 5.233 |
| w30 | 28 | -0.002453 | -8.012 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.041567 | -0.645 |
| w11 | 72 | 0.005191 | -2.783 |
| w12 | 0 | None | 0.0 |
| w13 | 19 | -0.178148 | -13.415 |
| w14 | 14 | -0.090185 | -5.424 |
| w15 | 14 | -0.089914 | -11.148 |
| w16 | 79 | 0.209562 | 55.698 |
| w17 | 13 | 0.110042 | 11.251 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 37 | -0.200297 | -17.593 |
| w23 | 35 | -0.139387 | -5.284 |
| w24 | 73 | 0.100356 | 15.028 |
| w25 | 54 | 0.112153 | 34.905 |
| w26 | 32 | 0.054167 | -3.29 |
| w27 | 20 | -0.153523 | -7.874 |
| w28 | 19 | -0.107399 | -12.659 |
| w29 | 44 | -0.146345 | -9.711 |
| w30 | 49 | -0.068778 | -8.178 |
| w31 | 14 | 0.022126 | -2.475 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 68 | -0.092008 | -0.159 |
| w3 | 23 | 0.056748 | -6.208 |
| w4 | 43 | 0.15886 | 77.463 |
| w5 | 83 | 0.005464 | 37.613 |
| w6 | 71 | 0.200211 | 56.532 |
| w7 | 42 | -0.196567 | -14.508 |
| w8 | 2 | 0.010384 | -0.076 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.086927 | -3.767 |
| w11 | 61 | 0.012299 | 8.495 |
| w12 | 0 | None | 0.0 |
| w13 | 13 | -0.339451 | -29.34 |
| w14 | 73 | 0.103886 | 41.931 |
| w15 | 79 | 0.086814 | 27.44 |
| w16 | 73 | 0.188469 | 76.158 |
| w17 | 50 | -0.138848 | -9.454 |
| w18 | 76 | 0.087524 | 2.195 |
| w19 | 3 | -0.059478 | -2.965 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 63 | -0.039241 | 9.593 |
| w23 | 72 | 0.023127 | -6.447 |
| w24 | 29 | 0.136281 | 17.477 |
| w25 | 77 | 0.007664 | 13.95 |
| w26 | 38 | 0.004419 | -2.225 |
| w27 | 27 | -0.076617 | -2.622 |
| w28 | 18 | 0.0289 | -3.944 |
| w29 | 20 | 0.015396 | 12.066 |
| w30 | 48 | -0.076014 | -13.315 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 12 | -0.207582 | -18.988 |
| w14 | 70 | 0.130125 | 37.727 |
| w15 | 50 | -0.114184 | -8.618 |
| w16 | 78 | 0.050111 | 52.213 |
| w17 | 62 | 0.093034 | 39.05 |
| w18 | 51 | 0.07206 | -6.362 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.124778 | -5.306 |
| w23 | 22 | 0.035211 | -3.425 |
| w24 | 26 | 0.184753 | 37.221 |
| w25 | 62 | 0.025625 | -7.945 |
| w26 | 0 | None | 0.0 |
| w27 | 24 | -0.124408 | -2.822 |
| w28 | 33 | 0.00453 | -0.548 |
| w29 | 6 | 0.011416 | 0.482 |
| w30 | 30 | -0.002347 | -10.793 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 31 | -0.022949 | -7.987 |
| w14 | 24 | 0.263213 | 45.035 |
| w15 | 72 | 0.017814 | -2.387 |
| w16 | 74 | -0.028496 | 22.486 |
| w17 | 14 | -0.068746 | -6.145 |
| w18 | 57 | 0.056508 | 9.501 |
| w19 | 13 | -0.041227 | -5.233 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | -0.011554 | 0.216 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.049767 | 6.151 |
| w25 | 62 | 0.01671 | -4.958 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.14673 | -7.193 |
| w28 | 19 | -0.076612 | -6.059 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 15 | -0.05849 | -6.081 |
| w16 | 68 | -0.05698 | 17.723 |
| w17 | 9 | -0.004183 | -3.048 |
| w18 | 54 | -0.095938 | -7.119 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 23 | 0.112586 | 15.988 |
| w25 | 61 | 0.047456 | 1.485 |
| w26 | 0 | None | 0.0 |
| w27 | 27 | -0.075324 | -1.193 |
| w28 | 39 | -0.032615 | -10.648 |
| w29 | 9 | -0.065084 | -2.868 |
| w30 | 10 | 0.035162 | -3.089 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 73 | -0.160753 | 25.131 |
| w17 | 34 | 0.009289 | -0.218 |
| w18 | 48 | 0.079081 | 0.234 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.085618 | -4.66 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.108626 | -7.07 |
| w23 | 77 | -0.018453 | 5.954 |
| w24 | 73 | 0.029959 | 29.243 |
| w25 | 63 | -0.034059 | -3.933 |
| w26 | 33 | -0.237807 | -18.689 |
| w27 | 73 | 0.085106 | 101.448 |
| w28 | 76 | -0.071195 | 0.19 |
| w29 | 72 | 0.006939 | 26.864 |
| w30 | 34 | -0.029508 | -10.585 |
| w31 | 21 | -0.056528 | -3.366 |
| w32 | 86 | -0.07564 | -11.688 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | -0.012325 | 0.658 |
| w18 | 26 | -0.107726 | -13.524 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.181847 | -7.019 |
| w23 | 0 | None | 0.0 |
| w24 | 27 | 0.174683 | 23.434 |
| w25 | 62 | 0.092888 | -0.012 |
| w26 | 0 | None | 0.0 |
| w27 | 19 | -0.173482 | -7.485 |
| w28 | 20 | -0.068354 | -6.809 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.166011 | -10.649 |
| w23 | 5 | -0.043904 | -2.46 |
| w24 | 22 | 0.064073 | 13.268 |
| w25 | 77 | 0.05411 | 3.338 |
| w26 | 0 | None | 0.0 |
| w27 | 29 | -0.12714 | -6.483 |
| w28 | 19 | -0.057955 | -6.948 |
| w29 | 5 | -0.011584 | 0.155 |
| w30 | 26 | 0.005361 | -4.162 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 27 | 0.172867 | 27.443 |
| w25 | 83 | -0.059372 | 14.805 |
| w26 | 27 | -0.097535 | -12.141 |
| w27 | 11 | -0.175458 | -9.241 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.021912 | -2.748 |
| w31 | 0 | None | 0.0 |
| w32 | 47 | -0.105705 | -5.765 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 70 | 0.018246 | 9.559 |
| w26 | 0 | -0.030014 | 0.0 |
| w27 | 62 | 0.032931 | 38.143 |
| w28 | 34 | -0.057011 | -6.244 |
| w29 | 30 | -0.056737 | -4.706 |
| w30 | 15 | 0.042484 | -2.07 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 49 | -0.034589 | 12.948 |
| w7 | 27 | -0.174599 | -12.896 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 26 | -0.126152 | -12.453 |
| w12 | 0 | None | 0.0 |
| w13 | 24 | -0.148694 | -9.279 |
| w14 | 56 | 0.019161 | 16.573 |
| w15 | 28 | -0.136039 | -12.32 |
| w16 | 53 | -0.07639 | 25.141 |
| w17 | 14 | -0.102073 | -12.737 |
| w18 | 28 | 0.060853 | 7.538 |
| w19 | 4 | -0.134793 | -6.269 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.107289 | -3.743 |
| w25 | 4 | -0.219535 | -9.999 |
| w26 | 19 | -0.04728 | -0.948 |
| w27 | 47 | -0.008335 | 15.29 |
| w28 | 18 | -0.098545 | -6.795 |
| w29 | 1 | -0.157613 | -4.865 |
| w30 | 76 | -0.038131 | 59.185 |
| w31 | 24 | -0.142067 | -13.349 |
| w32 | 44 | -0.135898 | 0.897 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 84 | 0.059974 | 32.69 |
| w7 | 42 | -0.021977 | -2.336 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 55 | -0.098279 | -9.964 |
| w12 | 0 | None | 0.0 |
| w13 | 16 | -0.211054 | -19.773 |
| w14 | 56 | 0.073344 | 27.844 |
| w15 | 81 | -0.031708 | 10.658 |
| w16 | 70 | 0.044102 | 41.254 |
| w17 | 22 | -0.011398 | 0.727 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.050166 | -1.612 |
| w20 | 1 | -0.098493 | -0.699 |
| w21 | 0 | None | 0.0 |
| w22 | 36 | -0.106091 | -11.275 |
| w23 | 20 | -0.014913 | -4.498 |
| w24 | 38 | 0.011571 | 1.887 |
| w25 | 2 | -0.099924 | -8.424 |
| w26 | 46 | -0.061669 | 3.097 |
| w27 | 30 | -0.077237 | -8.602 |
| w28 | 71 | -0.006832 | 15.574 |
| w29 | 59 | -0.080312 | -8.376 |
| w30 | 42 | -0.168886 | -8.514 |
| w31 | 21 | 0.025084 | 10.341 |
| w32 | 5 | 0.107869 | 9.58 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | -0.093403 | -7.807 |
| w18 | 50 | 0.116337 | 29.023 |
| w19 | 13 | -0.221605 | -14.04 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 32 | -0.166869 | -8.797 |
| w23 | 2 | 0.012121 | -1.345 |
| w24 | 0 | None | 0.0 |
| w25 | 23 | -0.066894 | -8.738 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.072227 | -0.496 |
| w28 | 19 | -0.129502 | -10.575 |
| w29 | 38 | -0.047569 | -4.485 |
| w30 | 8 | -0.039968 | -6.339 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.139713 | 4.048 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.150512 | -9.892 |
| w23 | 0 | None | 0.0 |
| w24 | 34 | -0.06479 | 3.569 |
| w25 | 68 | 0.057349 | 3.939 |
| w26 | 0 | None | 0.0 |
| w27 | 68 | -0.064151 | 22.477 |
| w28 | 31 | -0.054573 | -10.303 |
| w29 | 35 | -0.105862 | -2.862 |
| w30 | 23 | -0.052965 | -11.799 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 49 | -0.188024 | 4.137 |
| w23 | 73 | -0.069658 | -9.849 |
| w24 | 63 | 0.071494 | 65.795 |
| w25 | 56 | 0.047203 | -7.281 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.084818 | -4.714 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.086041 | -4.018 |
| w30 | 16 | 0.033326 | -3.376 |
| w31 | 0 | None | 0.0 |
| w32 | 55 | -0.182176 | -14.206 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 59 | -0.031819 | 6.806 |
| w23 | 8 | -0.056498 | -2.912 |
| w24 | 27 | 0.038943 | 6.311 |
| w25 | 51 | -0.059069 | -15.183 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | -0.125142 | -5.645 |
| w28 | 32 | 0.058308 | -2.806 |
| w29 | 5 | -0.013073 | -0.31 |
| w30 | 20 | 0.036141 | -2.711 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 29 | -0.085392 | -13.188 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | 0.01829 | 4.363 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.132487 | -5.227 |
| w23 | 4 | -0.006465 | -0.718 |
| w24 | 26 | 0.077121 | 12.149 |
| w25 | 56 | -0.084226 | -10.589 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | -0.152498 | -6.764 |
| w28 | 18 | -0.008984 | -3.993 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 14 | -0.041309 | -4.458 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 43 | -0.130167 | -4.377 |
| w23 | 24 | -0.040883 | -8.681 |
| w24 | 32 | 0.034462 | 9.484 |
| w25 | 75 | -0.048919 | 8.091 |
| w26 | 28 | 0.091118 | 1.492 |
| w27 | 16 | -0.216386 | -12.396 |
| w28 | 12 | 0.020012 | -2.379 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 3 | -0.215517 | -8.484 |
| w30 | 4 | -0.137919 | -5.724 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 30 | 0.00158 | 5.088 |
| w16 | 65 | 0.163918 | 263.018 |
| w17 | 63 | 0.048184 | 1.201 |
| w18 | 8 | -0.12142 | -5.15 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.085793 | -4.157 |
| w22 | 19 | -0.116709 | -10.06 |
| w23 | 0 | None | 0.0 |
| w24 | 24 | -0.072651 | -3.109 |
| w25 | 79 | -0.068256 | 10.509 |
| w26 | 32 | 0.026438 | -2.56 |
| w27 | 40 | 0.064238 | 26.829 |
| w28 | 41 | -0.01697 | -9.572 |
| w29 | 5 | -0.022535 | -0.509 |
| w30 | 24 | -0.013838 | -9.136 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 45 | -0.12002 | -0.358 |
| w26 | 58 | 0.033682 | 3.459 |
| w27 | 22 | -0.124201 | -2.877 |
| w28 | 12 | -0.009447 | -5.381 |
| w29 | 3 | -0.089044 | -3.349 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

