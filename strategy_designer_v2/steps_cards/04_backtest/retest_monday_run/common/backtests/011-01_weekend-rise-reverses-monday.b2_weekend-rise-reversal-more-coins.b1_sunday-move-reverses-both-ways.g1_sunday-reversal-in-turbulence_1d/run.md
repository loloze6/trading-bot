# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.g1_sunday-reversal-in-turbulence_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.g1_sunday-reversal-in-turbulence_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 19 | 0.086855 | -1.908 |
| w2 | 18 | 0.067842 | 3.727 |
| w3 | 21 | 0.051049 | 29.473 |
| w4 | 20 | -0.078285 | -25.638 |
| w5 | 23 | 0.091237 | 25.033 |
| w6 | 23 | 0.033763 | 1.879 |
| w7 | 19 | -0.068924 | -3.653 |
| w8 | 14 | 0.060872 | -5.635 |
| w9 | 11 | 0.261873 | 46.361 |
| w10 | 18 | 0.032621 | 1.699 |
| w11 | 21 | 0.108637 | 11.029 |
| w12 | 17 | 0.211023 | 22.555 |
| w13 | 16 | 0.170242 | 1.372 |
| w14 | 24 | 0.029531 | -7.311 |
| w15 | 25 | -0.093526 | 8.313 |
| w16 | 20 | 0.006772 | 0.539 |
| w17 | 21 | 0.053811 | -5.777 |
| w18 | 18 | -0.090248 | 0.107 |
| w19 | 24 | 0.07055 | 13.385 |
| w20 | 21 | -0.189686 | -27.66 |
| w21 | 17 | 0.003404 | -1.629 |
| w22 | 22 | -0.025024 | -7.267 |
| w23 | 17 | 0.079539 | 3.865 |
| w24 | 17 | -0.014857 | -4.11 |
| w25 | 16 | -0.109373 | 7.965 |
| w26 | 20 | -0.127474 | -3.44 |
| w27 | 22 | -0.223344 | -17.617 |
| w28 | 17 | 0.147564 | 14.977 |
| w29 | 22 | 0.034013 | 8.008 |
| w30 | 24 | -0.169419 | 4.285 |
| w31 | 23 | 0.18117 | 6.325 |
| w32 | 20 | 0.034899 | 5.112 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 20 | -0.01641 | -20.993 |
| w2 | 18 | 0.1194 | 10.503 |
| w3 | 15 | 0.06449 | 4.718 |
| w4 | 16 | -0.014702 | -19.14 |
| w5 | 20 | 0.004747 | -9.448 |
| w6 | 26 | 0.139683 | 34.52 |
| w7 | 18 | 0.063205 | 9.036 |
| w8 | 22 | 0.07244 | -4.439 |
| w9 | 17 | -0.015063 | -6.712 |
| w10 | 20 | 0.118316 | 6.525 |
| w11 | 27 | 0.081926 | 1.66 |
| w12 | 21 | 0.219964 | 19.943 |
| w13 | 16 | 0.111629 | -4.708 |
| w14 | 23 | 0.151663 | 8.776 |
| w15 | 20 | 0.031337 | 18.813 |
| w16 | 20 | -0.086599 | -8.327 |
| w17 | 24 | 0.278284 | 34.815 |
| w18 | 16 | 0.017933 | 14.934 |
| w19 | 22 | -0.021896 | 6.315 |
| w20 | 19 | -0.032493 | -6.025 |
| w21 | 21 | -0.019351 | 2.754 |
| w22 | 14 | -0.015913 | -5.468 |
| w23 | 17 | -0.001603 | -4.569 |
| w24 | 21 | 0.021522 | 10.085 |
| w25 | 20 | 0.196082 | 2.447 |
| w26 | 16 | -0.034478 | -4.029 |
| w27 | 25 | -0.083425 | -11.741 |
| w28 | 21 | -0.023751 | -4.885 |
| w29 | 19 | -0.034288 | -7.887 |
| w30 | 19 | -0.075196 | 4.929 |
| w31 | 27 | 0.031417 | -8.758 |
| w32 | 19 | 0.064287 | 1.725 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 162 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 20 | 0.086697 | 15.262 |
| w8 | 21 | 0.118926 | -1.914 |
| w9 | 13 | 0.018396 | 2.418 |
| w10 | 17 | 0.194276 | 10.14 |
| w11 | 26 | 0.071863 | 36.372 |
| w12 | 22 | 0.000886 | -14.838 |
| w13 | 20 | 0.118373 | 5.306 |
| w14 | 23 | 0.104822 | 2.971 |
| w15 | 18 | 0.203319 | 33.342 |
| w16 | 19 | -0.131373 | -32.245 |
| w17 | 17 | 0.149805 | 5.915 |
| w18 | 19 | -0.09038 | -5.396 |
| w19 | 23 | -0.117738 | -10.811 |
| w21 | 21 | 0.233754 | 38.559 |
| w22 | 18 | 0.070587 | -20.648 |
| w23 | 17 | 0.030234 | -7.693 |
| w24 | 17 | -0.150564 | -19.061 |
| w25 | 22 | 0.203253 | 9.138 |
| w26 | 29 | 0.024037 | 11.564 |
| w27 | 24 | -0.103135 | -25.233 |
| w28 | 22 | 0.157895 | 8.193 |
| w29 | 24 | 0.00658 | 8.621 |
| w30 | 18 | -0.320158 | -5.685 |
| w31 | 26 | -0.005714 | -4.91 |
| w32 | 20 | -0.015792 | 2.803 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 17 | 0.151713 | 4.371 |
| w9 | 15 | -0.096782 | -23.743 |
| w10 | 19 | 0.000966 | -3.815 |
| w11 | 21 | 0.076683 | -7.459 |
| w12 | 22 | 0.0952 | -5.518 |
| w13 | 25 | 0.104445 | -16.499 |
| w14 | 25 | 0.233175 | 13.59 |
| w15 | 24 | 0.088111 | 35.671 |
| w16 | 23 | 0.092554 | 3.339 |
| w17 | 18 | 0.300871 | 20.694 |
| w18 | 21 | -0.040508 | -3.071 |
| w19 | 20 | 0.054935 | 2.696 |
| w20 | 20 | -0.028979 | -16.462 |
| w21 | 18 | 0.084852 | -12.126 |
| w22 | 20 | 0.01728 | -4.947 |
| w23 | 17 | 0.180982 | 7.97 |
| w24 | 20 | -0.039877 | 1.632 |
| w25 | 24 | 0.082792 | 6.102 |
| w26 | 21 | 0.005587 | 6.552 |
| w27 | 24 | 0.077304 | 10.259 |
| w28 | 23 | 0.035381 | -7.586 |
| w29 | 23 | 0.039896 | 2.288 |
| w30 | 20 | -0.021834 | -7.06 |
| w31 | 24 | 0.187315 | 13.813 |
| w32 | 25 | 0.082357 | -0.089 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 20 | -0.016046 | -28.124 |
| w3 | 23 | -0.067382 | -5.849 |
| w4 | 16 | -0.157728 | -30.992 |
| w5 | 23 | -0.085963 | -20.642 |
| w6 | 24 | 0.116363 | 41.67 |
| w7 | 20 | -0.047359 | -0.495 |
| w8 | 14 | 0.033074 | -3.191 |
| w9 | 14 | 0.039959 | 14.615 |
| w10 | 21 | 0.016316 | 1.541 |
| w11 | 20 | 0.041649 | -0.199 |
| w12 | 18 | 0.232723 | 15.469 |
| w13 | 20 | 0.109541 | 3.052 |
| w14 | 23 | 0.095097 | 1.737 |
| w15 | 23 | -0.126667 | -4.822 |
| w16 | 21 | -0.061469 | -14.66 |
| w17 | 19 | 0.211108 | 17.217 |
| w18 | 20 | -0.039208 | -8.867 |
| w19 | 21 | 0.142857 | 18.866 |
| w20 | 22 | -0.08404 | -15.627 |
| w21 | 18 | 0.044265 | -12.556 |
| w22 | 18 | 0.025069 | 3.813 |
| w23 | 14 | 0.077395 | 2.089 |
| w24 | 24 | -0.061311 | -4.191 |
| w25 | 21 | -0.010289 | 22.618 |
| w26 | 20 | -0.036222 | -1.867 |
| w27 | 24 | 0.054916 | 3.568 |
| w28 | 21 | 0.129673 | 3.192 |
| w29 | 19 | 0.05499 | 7.18 |
| w30 | 17 | -0.076473 | 12.574 |
| w31 | 21 | 0.172887 | 10.634 |
| w32 | 19 | 0.026013 | -5.654 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 26 | 0.080675 | 10.452 |
| w12 | 22 | 0.108864 | -12.841 |
| w13 | 21 | 0.122897 | 3.055 |
| w14 | 25 | 0.175204 | 12.591 |
| w15 | 27 | -0.024055 | -4.661 |
| w16 | 19 | -0.077822 | -10.953 |
| w17 | 18 | 0.1268 | 16.003 |
| w18 | 16 | -0.078074 | -9.072 |
| w19 | 22 | -0.163433 | 1.902 |
| w20 | 19 | -0.047478 | -3.655 |
| w21 | 18 | 0.034872 | -9.487 |
| w22 | 22 | -0.017117 | -8.614 |
| w23 | 18 | 0.10046 | 10.213 |
| w24 | 22 | -0.014229 | -7.003 |
| w25 | 27 | 0.186603 | 16.216 |
| w26 | 23 | 0.08275 | 11.353 |
| w27 | 29 | -0.069598 | -2.61 |
| w28 | 19 | 0.109838 | 3.067 |
| w29 | 21 | 0.052194 | 14.741 |
| w30 | 20 | -0.13049 | -1.742 |
| w31 | 27 | 0.092361 | -4.542 |
| w32 | 18 | -0.004047 | 0.479 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 20 | 0.066894 | -6.208 |
| w14 | 23 | -0.023444 | -6.444 |
| w15 | 25 | -0.0068 | -1.549 |
| w16 | 24 | -0.004591 | -9.442 |
| w17 | 20 | 0.0 | -1.828 |
| w18 | 15 | 0.126382 | 42.912 |
| w19 | 28 | 0.192131 | 13.768 |
| w20 | 23 | -0.085354 | -11.938 |
| w21 | 21 | 0.072688 | -4.214 |
| w22 | 21 | 0.101394 | -0.433 |
| w23 | 16 | 0.075731 | 6.026 |
| w24 | 22 | 0.116703 | 12.796 |
| w25 | 18 | 0.10693 | 11.357 |
| w26 | 22 | 0.100086 | 2.228 |
| w27 | 23 | 0.036582 | 0.648 |
| w28 | 20 | 0.069662 | 1.643 |
| w29 | 20 | 0.101532 | 14.714 |
| w30 | 20 | -0.083857 | 0.51 |
| w31 | 28 | 0.083334 | -12.653 |
| w32 | 24 | -0.008067 | -17.915 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 17 | 0.074241 | 10.485 |
| w16 | 19 | -0.177854 | -19.046 |
| w17 | 18 | 0.210365 | 30.525 |
| w18 | 18 | -0.048577 | 3.512 |
| w19 | 26 | 0.203648 | 18.759 |
| w20 | 21 | -0.080015 | -19.138 |
| w21 | 11 | 0.085037 | 4.17 |
| w22 | 22 | 0.013259 | 14.282 |
| w23 | 19 | 0.154155 | 19.5 |
| w24 | 23 | 0.038632 | 26.032 |
| w25 | 27 | 0.201998 | 28.024 |
| w26 | 22 | 0.063539 | 8.889 |
| w27 | 28 | 0.005434 | 9.36 |
| w28 | 23 | 0.167114 | -1.261 |
| w29 | 18 | 0.066723 | 15.486 |
| w30 | 17 | -0.147447 | -4.003 |
| w31 | 26 | 0.098179 | 0.975 |
| w32 | 20 | 0.011205 | 2.809 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 15 | 0.044399 | 20.528 |
| w16 | 21 | -0.146563 | -2.984 |
| w17 | 16 | 0.253097 | 8.602 |
| w18 | 16 | 0.003379 | 10.849 |
| w19 | 20 | -0.039367 | -0.906 |
| w20 | 10 | 0.253947 | 14.039 |
| w21 | 21 | 0.018643 | -11.932 |
| w22 | 22 | -0.019407 | -3.534 |
| w23 | 24 | -0.15961 | -17.078 |
| w24 | 17 | 0.041851 | 3.349 |
| w25 | 22 | -0.005751 | 1.683 |
| w26 | 23 | 0.129629 | 20.768 |
| w27 | 19 | -0.072918 | -78.766 |
| w28 | 18 | 0.156395 | 20.328 |
| w29 | 24 | 0.102233 | 6.437 |
| w30 | 18 | 0.018862 | -0.35 |
| w31 | 21 | 0.084417 | 6.39 |
| w32 | 23 | 0.037482 | -0.37 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 21 | 0.180936 | 14.797 |
| w18 | 14 | 0.037988 | 18.674 |
| w19 | 23 | 0.052554 | 6.195 |
| w20 | 21 | -0.016789 | -1.213 |
| w21 | 24 | 0.07767 | -10.329 |
| w22 | 25 | 0.055231 | 6.503 |
| w23 | 14 | 0.122038 | 7.062 |
| w24 | 23 | -0.03197 | -3.692 |
| w25 | 27 | 0.085518 | 22.209 |
| w26 | 23 | -0.020093 | 6.487 |
| w27 | 27 | 0.037136 | 13.012 |
| w28 | 19 | 0.09306 | -2.957 |
| w29 | 22 | 0.090655 | 17.674 |
| w30 | 21 | -0.093216 | -5.059 |
| w31 | 22 | -0.017187 | -12.215 |
| w32 | 22 | 0.095157 | 0.591 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 18 | 0.060544 | -9.885 |
| w22 | 21 | -0.008772 | -0.163 |
| w23 | 20 | 0.10157 | 3.416 |
| w24 | 25 | 0.073553 | 8.634 |
| w25 | 29 | 0.066887 | 23.069 |
| w26 | 17 | 0.023035 | 18.616 |
| w27 | 25 | 0.024238 | 3.112 |
| w28 | 26 | 0.08378 | 4.502 |
| w29 | 23 | 0.044324 | 12.014 |
| w30 | 15 | -0.104752 | 0.729 |
| w31 | 27 | 0.078456 | -2.715 |
| w32 | 24 | 0.064811 | 13.503 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 19 | 0.034915 | 6.223 |
| w23 | 17 | 0.110885 | 8.315 |
| w24 | 25 | 0.122333 | 42.478 |
| w25 | 21 | 0.225393 | 30.998 |
| w26 | 21 | -0.027425 | -10.108 |
| w27 | 25 | 0.131272 | 11.303 |
| w28 | 23 | 0.076248 | -6.673 |
| w29 | 22 | 0.049153 | 7.061 |
| w30 | 17 | -0.027442 | 10.987 |
| w31 | 18 | 0.048502 | -8.118 |
| w32 | 22 | -0.003902 | 2.193 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 22 | 0.11396 | 4.051 |
| w26 | 20 | 0.109285 | 18.389 |
| w27 | 21 | 0.040017 | 4.023 |
| w28 | 22 | 0.154532 | 16.359 |
| w29 | 18 | 0.146545 | 11.444 |
| w30 | 21 | -0.153313 | -1.984 |
| w31 | 26 | 0.081509 | -4.272 |
| w32 | 23 | 0.167195 | 21.644 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 21 | -0.335007 | -59.529 |
| w6 | 20 | 0.006045 | 12.904 |
| w7 | 17 | 0.034602 | 10.366 |
| w8 | 19 | -0.071048 | -12.358 |
| w9 | 20 | 0.040517 | 0.522 |
| w10 | 18 | -0.020657 | -7.881 |
| w11 | 23 | 0.055542 | -3.108 |
| w12 | 24 | 0.153443 | -2.112 |
| w13 | 18 | 0.12329 | 6.486 |
| w14 | 22 | -0.001513 | -0.51 |
| w15 | 21 | 0.108806 | 32.094 |
| w16 | 26 | -0.019524 | -11.236 |
| w17 | 20 | 0.165121 | 21.02 |
| w18 | 14 | 0.023602 | -2.731 |
| w19 | 20 | 0.088476 | 37.296 |
| w20 | 19 | 0.088106 | 0.345 |
| w21 | 22 | 0.050914 | -17.579 |
| w22 | 22 | -0.036801 | 1.328 |
| w23 | 22 | 0.004951 | -2.45 |
| w24 | 24 | 0.018098 | 12.321 |
| w25 | 26 | 0.087713 | -13.553 |
| w26 | 17 | 0.095571 | 29.006 |
| w27 | 23 | 0.068267 | -7.621 |
| w28 | 20 | 0.02048 | 7.687 |
| w29 | 17 | 0.02179 | 14.921 |
| w30 | 19 | -0.089538 | -15.586 |
| w31 | 23 | -0.005691 | 6.484 |
| w32 | 20 | 0.004785 | -6.287 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 27 | 0.118941 | 26.77 |
| w7 | 25 | -0.052775 | -1.785 |
| w8 | 21 | -0.022101 | -2.574 |
| w9 | 20 | 0.148249 | 20.944 |
| w10 | 21 | 0.044156 | -21.914 |
| w11 | 20 | 0.098693 | 5.539 |
| w12 | 24 | 0.124461 | 15.435 |
| w13 | 19 | 0.151695 | 2.145 |
| w14 | 26 | 0.141817 | -7.729 |
| w15 | 25 | 0.074517 | 12.625 |
| w16 | 23 | 0.197838 | 37.838 |
| w17 | 22 | 0.022645 | -4.288 |
| w18 | 25 | -0.07813 | 1.357 |
| w19 | 22 | 0.06044 | 9.545 |
| w20 | 18 | 0.100201 | 6.364 |
| w21 | 27 | -0.025782 | 8.197 |
| w22 | 19 | 0.011852 | 9.982 |
| w23 | 20 | -0.048813 | -8.074 |
| w24 | 22 | 0.200097 | 18.724 |
| w25 | 18 | -0.010404 | 5.098 |
| w26 | 22 | 0.0775 | -1.584 |
| w27 | 25 | 0.262669 | 9.154 |
| w28 | 22 | 0.008676 | -5.188 |
| w29 | 24 | 0.012446 | 18.888 |
| w30 | 19 | 0.182726 | 23.691 |
| w31 | 21 | -0.015368 | -11.556 |
| w32 | 14 | -0.090138 | -10.134 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 19 | 0.187315 | 21.649 |
| w18 | 21 | 0.168316 | 32.391 |
| w19 | 23 | 0.015251 | -0.459 |
| w20 | 27 | 0.108491 | 2.005 |
| w21 | 19 | 0.074366 | -1.084 |
| w22 | 25 | 0.118603 | 11.65 |
| w23 | 21 | -0.120241 | -4.646 |
| w24 | 21 | 0.161798 | 28.536 |
| w25 | 26 | 0.1545 | 5.514 |
| w26 | 20 | 0.195145 | 20.487 |
| w27 | 28 | 0.095852 | 27.797 |
| w28 | 22 | 0.201637 | 19.715 |
| w29 | 20 | -0.027571 | -7.429 |
| w30 | 20 | -0.146887 | -6.164 |
| w31 | 23 | 0.107261 | -2.579 |
| w32 | 27 | 0.02909 | -13.562 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | -0.083108 | -5.655 |
| w19 | 24 | 0.010574 | -4.569 |
| w20 | 24 | -0.142368 | -15.383 |
| w21 | 23 | 0.118557 | -6.724 |
| w22 | 23 | 0.074366 | -3.404 |
| w23 | 18 | 0.026066 | 0.954 |
| w24 | 25 | -0.015889 | 10.19 |
| w25 | 26 | 0.137809 | 20.25 |
| w26 | 19 | 0.135734 | 32.942 |
| w27 | 19 | -0.014361 | -9.174 |
| w28 | 18 | 0.233801 | 4.481 |
| w29 | 23 | 0.072073 | 16.387 |
| w30 | 21 | -0.147005 | 5.589 |
| w31 | 27 | 0.120998 | 10.603 |
| w32 | 18 | 0.077876 | 1.83 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 21 | -0.095704 | -8.685 |
| w21 | 20 | 0.124103 | 18.281 |
| w22 | 23 | -0.06048 | 2.705 |
| w23 | 17 | -0.053701 | 2.097 |
| w24 | 25 | -0.142037 | -43.729 |
| w25 | 22 | 0.262183 | 22.466 |
| w26 | 25 | 0.152715 | 15.65 |
| w27 | 24 | 0.009915 | 4.62 |
| w28 | 23 | 0.172515 | 12.756 |
| w29 | 21 | 0.120359 | 19.526 |
| w30 | 23 | -0.106779 | 0.004 |
| w31 | 24 | 0.054023 | -10.718 |
| w32 | 24 | 0.054987 | 1.572 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 25 | 0.054096 | 2.487 |
| w23 | 21 | -0.093449 | -6.699 |
| w24 | 22 | -0.053942 | -8.092 |
| w25 | 25 | -0.030536 | 25.956 |
| w26 | 22 | 0.072609 | 2.789 |
| w27 | 23 | 0.064981 | 1.272 |
| w28 | 20 | 0.207654 | 6.727 |
| w29 | 23 | -0.057513 | 0.541 |
| w30 | 20 | -0.176567 | -2.498 |
| w31 | 26 | 0.178754 | 19.349 |
| w32 | 28 | 0.182581 | 14.635 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 24 | 0.201034 | 10.186 |
| w29 | 22 | 0.065837 | 12.595 |
| w30 | 21 | -0.139456 | -3.58 |
| w31 | 27 | 0.085352 | 0.226 |
| w32 | 18 | -0.040617 | 0.885 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 16 | 0.082858 | -1.191 |
| w18 | 16 | 0.078434 | 9.172 |
| w19 | 20 | -0.145517 | -11.594 |
| w20 | 19 | 0.065296 | -4.977 |
| w21 | 21 | 0.007015 | -21.752 |
| w22 | 20 | -0.028164 | 1.369 |
| w23 | 16 | -0.052346 | -7.466 |
| w24 | 22 | -0.065361 | -6.367 |
| w25 | 23 | 0.095279 | 16.18 |
| w26 | 17 | 0.22849 | 20.548 |
| w27 | 27 | 0.117223 | 14.087 |
| w28 | 20 | 0.101304 | 1.77 |
| w29 | 21 | 0.089576 | 20.443 |
| w30 | 18 | -0.073688 | -4.379 |
| w31 | 25 | 0.065109 | -9.134 |
| w32 | 27 | 0.10099 | 3.823 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 21 | -0.020005 | -6.402 |
| w19 | 21 | -0.086415 | -5.225 |
| w20 | 23 | 0.039639 | -6.577 |
| w21 | 14 | -0.009137 | -18.443 |
| w22 | 20 | 0.051073 | -43.179 |
| w23 | 19 | -0.180974 | -14.632 |
| w24 | 27 | -0.208936 | -11.784 |
| w25 | 21 | 0.053595 | 4.184 |
| w26 | 24 | 0.07432 | 7.887 |
| w27 | 18 | 0.143237 | 28.752 |
| w28 | 22 | 0.131499 | 6.914 |
| w29 | 21 | 0.117649 | 17.476 |
| w30 | 23 | -0.130876 | -4.902 |
| w31 | 28 | 0.036391 | -11.906 |
| w32 | 21 | 0.100378 | 2.856 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 22 | 0.086209 | 2.765 |
| w29 | 18 | 0.109329 | 7.129 |
| w30 | 24 | -0.180034 | -16.201 |
| w31 | 26 | 0.096277 | -12.421 |
| w32 | 19 | 0.036955 | 9.922 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 17 | 0.091112 | 41.399 |
| w16 | 15 | -0.004698 | -15.827 |
| w17 | 14 | 0.094999 | 11.18 |
| w18 | 18 | 0.031454 | 8.612 |
| w19 | 24 | 0.079223 | -16.127 |
| w20 | 17 | -0.047049 | -15.049 |
| w21 | 19 | 0.040898 | -2.183 |
| w22 | 23 | 0.114893 | -0.923 |
| w23 | 13 | -0.036518 | -13.018 |
| w24 | 24 | -0.192497 | -22.326 |
| w25 | 21 | 0.005034 | 7.714 |
| w26 | 20 | 0.032206 | 3.76 |
| w27 | 23 | -0.242471 | -31.834 |
| w28 | 26 | 0.095665 | -1.353 |
| w29 | 17 | 0.026967 | 12.078 |
| w30 | 19 | -0.186631 | -2.932 |
| w31 | 23 | -0.033989 | -6.099 |
| w32 | 16 | 0.099686 | 16.853 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 27 | -0.143954 | -37.702 |
| w26 | 25 | 0.050253 | 5.856 |
| w27 | 25 | 0.06972 | 4.387 |
| w28 | 23 | 0.118627 | -0.469 |
| w29 | 20 | 0.046996 | 7.671 |
| w30 | 15 | -0.14779 | -4.364 |
| w31 | 29 | 0.066369 | 3.972 |
| w32 | 35 | 0.083195 | 3.444 |

