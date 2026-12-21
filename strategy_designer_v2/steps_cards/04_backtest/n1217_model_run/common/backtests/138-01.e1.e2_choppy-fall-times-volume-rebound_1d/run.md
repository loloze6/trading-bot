# Backtest of 138-01.e1.e2_choppy-fall-times-volume-rebound_1d

- Plan: `../../../../../03_test_plan/n1217_model_run/plans/138-01.e1.e2_choppy-fall-times-volume-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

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

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 13 | 0.104918 | 3.479 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.043083 | 1.176 |
| w11 | 3 | -0.055391 | -3.721 |
| w12 | 14 | -0.168499 | -29.62 |
| w13 | 12 | 0.179344 | 13.345 |
| w14 | 4 | 0.132368 | 6.101 |
| w15 | 30 | 0.048545 | 4.421 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | 0.041932 | 2.732 |
| w18 | 23 | -0.04158 | -11.937 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.109637 | 8.212 |
| w23 | 12 | 0.189238 | 25.967 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.016628 | 1.744 |
| w26 | 25 | 0.02468 | -1.18 |
| w27 | 4 | 0.107314 | 5.111 |
| w28 | 8 | -0.101799 | -9.228 |
| w29 | 15 | 0.113281 | 10.568 |
| w30 | 20 | 0.064382 | 2.492 |
| w31 | 13 | 0.214328 | 14.976 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 1 | 0.25692 | 9.737 |
| w3 | 8 | 0.073746 | 5.191 |
| w4 | 11 | -0.048885 | 2.008 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 12 | 0.038248 | 4.134 |
| w8 | 15 | 0.090816 | 3.419 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.014788 | 1.019 |
| w11 | 8 | -0.030347 | -1.629 |
| w12 | 12 | -0.112608 | -15.77 |
| w13 | 16 | 0.236219 | 18.232 |
| w14 | 3 | -0.034903 | -0.173 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 12 | 0.12579 | 15.575 |
| w18 | 0 | None | 0.0 |
| w19 | 18 | -0.13832 | -20.991 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.102974 | 9.346 |
| w23 | 9 | -9.3e-05 | -1.932 |
| w24 | 10 | 0.084876 | 8.517 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.053116 | -15.891 |
| w27 | 6 | 0.035288 | 1.225 |
| w28 | 7 | 0.077726 | 4.365 |
| w29 | 13 | -0.06999 | -0.531 |
| w30 | 10 | 0.012418 | -1.016 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.077393 | 2.262 |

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

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 32 | 0.063412 | 3.757 |
| w16 | 6 | -0.104869 | -3.669 |
| w17 | 15 | 0.151946 | 14.023 |
| w18 | 10 | 0.380395 | 49.788 |
| w19 | 13 | -0.105054 | -15.261 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | 0.01923 | -3.531 |
| w22 | 17 | -0.126873 | -9.963 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.100963 | 11.215 |
| w25 | 6 | 0.138133 | 5.164 |
| w26 | 10 | 0.21554 | 7.734 |
| w27 | 6 | -0.015675 | -1.096 |
| w28 | 7 | -0.001874 | -2.442 |
| w29 | 11 | 0.080848 | 5.134 |
| w30 | 14 | 0.049857 | -2.78 |
| w31 | 0 | None | 0.0 |
| w32 | 25 | -0.171528 | -19.286 |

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

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 20 | 0.154115 | 19.027 |
| w18 | 33 | 0.064481 | 5.038 |
| w19 | 10 | -0.106969 | -11.746 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 35 | 0.185331 | 21.224 |
| w23 | 9 | 0.060735 | 0.606 |
| w24 | 6 | 0.044267 | 4.105 |
| w25 | 7 | 0.097062 | 2.644 |
| w26 | 20 | 0.002557 | -5.251 |
| w27 | 8 | 0.019307 | 0.775 |
| w28 | 9 | -0.034929 | -4.804 |
| w29 | 9 | 0.074201 | 3.837 |
| w30 | 17 | -0.040057 | -12.016 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.066527 | 6.889 |
| w23 | 9 | 0.048433 | 0.446 |
| w24 | 4 | 0.096118 | 6.143 |
| w25 | 1 | None | -0.029 |
| w26 | 23 | 0.03736 | -0.009 |
| w27 | 6 | -0.020173 | -0.591 |
| w28 | 9 | 0.034362 | 0.766 |
| w29 | 15 | -0.029649 | -3.872 |
| w30 | 6 | 0.034503 | 0.327 |
| w31 | 0 | None | 0.0 |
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

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.044371 | 2.835 |
| w27 | 3 | 0.137333 | 4.319 |
| w28 | 11 | -0.003126 | -0.643 |
| w29 | 28 | 0.067215 | 8.312 |
| w30 | 12 | -0.04958 | -9.719 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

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

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 14 | 0.09496 | 6.631 |
| w8 | 11 | 0.007794 | -2.455 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | -0.036855 | -2.907 |
| w11 | 9 | -0.041511 | -2.782 |
| w12 | 12 | -0.11502 | -12.842 |
| w13 | 20 | 0.152662 | 17.324 |
| w14 | 11 | 0.094946 | 4.527 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 22 | 0.251182 | 35.328 |
| w18 | 32 | 0.003496 | -6.871 |
| w19 | 21 | 0.113694 | 6.542 |
| w20 | 20 | -0.076903 | -13.422 |
| w21 | 6 | 0.019619 | 0.155 |
| w22 | 25 | 0.137155 | 11.84 |
| w23 | 36 | -0.056528 | -21.132 |
| w24 | 16 | 0.031762 | 0.761 |
| w25 | 15 | 0.275878 | 38.808 |
| w26 | 5 | 0.255629 | 13.252 |
| w27 | 20 | 0.009811 | -2.212 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.031814 | 2.107 |
| w30 | 13 | 0.036581 | 4.625 |
| w31 | 20 | 0.069712 | 5.753 |
| w32 | 22 | 0.109024 | 25.705 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 17 | 0.065 | 4.673 |
| w18 | 18 | -0.015758 | 1.218 |
| w19 | 17 | 0.152041 | 7.37 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.179172 | 16.802 |
| w23 | 14 | 0.135068 | 9.06 |
| w24 | 18 | 0.131515 | 13.678 |
| w25 | 20 | 0.132733 | 15.461 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.221765 | 10.382 |
| w28 | 27 | 0.183549 | 18.534 |
| w29 | 22 | -0.089052 | -9.93 |
| w30 | 11 | 0.018204 | -3.925 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.131337 | -11.302 |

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

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.004685 | -4.363 |
| w22 | 9 | 0.017136 | 5.321 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | -0.067183 | -1.314 |
| w25 | 5 | -0.002775 | -2.441 |
| w26 | 3 | 0.022509 | 0.275 |
| w27 | 13 | 0.068917 | 4.875 |
| w28 | 17 | -0.081064 | -14.963 |
| w29 | 14 | -0.066661 | -7.249 |
| w30 | 10 | -0.026567 | -10.489 |
| w31 | 0 | None | 0.0 |
| w32 | 17 | 0.105388 | 7.959 |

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

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 12 | -0.034686 | -4.103 |
| w29 | 17 | 0.02264 | 1.673 |
| w30 | 23 | 0.028648 | -7.415 |
| w31 | 0 | None | 0.0 |
| w32 | 32 | -0.048928 | -2.546 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.101259 | -11.394 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 22 | 0.231528 | 19.576 |
| w23 | 8 | 0.043838 | -0.837 |
| w24 | 8 | 0.032717 | 6.858 |
| w25 | 7 | 0.110246 | 3.563 |
| w26 | 5 | -0.016765 | -1.911 |
| w27 | 9 | 0.033793 | 4.754 |
| w28 | 6 | -0.159844 | -15.626 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.098642 | -1.674 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.101468 | -5.29 |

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

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 44 | 0.125223 | 14.09 |
| w30 | 30 | -0.002677 | -0.638 |
| w31 | 10 | -0.083893 | -6.413 |
| w32 | 30 | -0.052345 | -8.07 |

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

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 220 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 19 | 0.066745 | 11.937 |
| w26 | 10 | 0.147787 | 9.939 |
| w27 | 22 | -0.093518 | -7.764 |
| w28 | 7 | -0.073435 | -8.871 |
| w29 | 42 | -0.070313 | -8.651 |
| w30 | 13 | -0.042436 | -13.425 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.051268 | 1.091 |

