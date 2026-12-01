# Backtest of 045-01_rising-market-late-week-gain_1d

- Plan: `../../../../../03_test_plan/replay_night7_panic_run/plans/045-01_rising-market-late-week-gain_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 15 | -0.140734 | -11.454 |
| w2 | 17 | 0.23882 | 80.323 |
| w3 | 17 | 0.074827 | 34.469 |
| w4 | 21 | -0.238478 | -25.881 |
| w5 | 21 | -0.118621 | -5.628 |
| w6 | 20 | -0.035542 | 14.573 |
| w7 | 4 | 0.161507 | 5.654 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.00373 | 0.862 |
| w11 | 17 | 0.143358 | 42.874 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.00106 | 0.524 |
| w14 | 18 | -0.00816 | 3.595 |
| w15 | 15 | 0.019704 | 20.03 |
| w16 | 20 | 0.057334 | 15.726 |
| w17 | 1 | 0.064414 | 0.644 |
| w18 | 12 | -0.105245 | -9.474 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.110686 | -3.922 |
| w23 | 16 | -0.052138 | -6.935 |
| w24 | 10 | 0.009559 | 9.503 |
| w25 | 18 | -0.17397 | -19.989 |
| w26 | 2 | -0.006569 | 0.369 |
| w27 | 8 | 0.027078 | 12.08 |
| w28 | 6 | 0.040763 | 0.972 |
| w29 | 21 | -0.109644 | -9.504 |
| w30 | 3 | -0.02549 | -1.777 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.034858 | 0.0 |
| w2 | 10 | 0.17835 | 31.284 |
| w3 | 0 | None | 0.0 |
| w4 | 3 | 0.139891 | 14.551 |
| w5 | 19 | -0.083513 | 0.029 |
| w6 | 17 | 0.104713 | 62.369 |
| w7 | 4 | 0.18034 | 10.697 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.026321 | 6.499 |
| w11 | 15 | 0.238383 | 20.048 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.031865 | 3.637 |
| w14 | 2 | -0.050196 | -3.508 |
| w15 | 10 | 0.152962 | 30.686 |
| w16 | 22 | 0.142893 | 22.316 |
| w17 | 3 | -0.053863 | -4.396 |
| w18 | 5 | -0.11643 | -10.563 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.118851 | -7.798 |
| w22 | 13 | 0.006281 | 0.794 |
| w23 | 3 | -0.059523 | -1.076 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.081679 | -10.532 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.014953 | 4.906 |
| w28 | 8 | 0.041558 | 1.068 |
| w29 | 4 | 0.002447 | 0.772 |
| w30 | 3 | 0.029971 | 1.763 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | 0.122837 | 10.247 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | 0.012677 | 2.142 |
| w15 | 12 | 0.154844 | 76.653 |
| w16 | 14 | 0.005514 | 14.087 |
| w17 | 7 | -0.060459 | -2.956 |
| w18 | 6 | -0.039182 | -5.159 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.072796 | 0.0 |
| w22 | 4 | -0.007146 | 0.498 |
| w23 | 16 | -0.119219 | -9.837 |
| w24 | 12 | -0.02703 | -0.886 |
| w25 | 2 | -0.046033 | -2.968 |
| w26 | 1 | 0.008391 | 0.343 |
| w27 | 5 | 0.174015 | 31.411 |
| w28 | 4 | 0.068519 | 4.159 |
| w29 | 10 | -0.075901 | -7.975 |
| w30 | 2 | 0.03788 | 0.377 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 2 | -0.030823 | -0.888 |
| w11 | 12 | 0.191253 | 12.458 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.065709 | -7.082 |
| w14 | 3 | -0.044998 | -3.208 |
| w15 | 5 | 0.053143 | 2.809 |
| w16 | 23 | 0.156262 | 33.925 |
| w17 | 4 | -0.112341 | -8.913 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.055769 | -6.625 |
| w23 | 6 | -0.099559 | -6.629 |
| w24 | 14 | 0.010897 | -0.455 |
| w25 | 17 | 0.12692 | 55.054 |
| w26 | 0 | 0.058131 | 0.0 |
| w27 | 6 | 0.047288 | 5.004 |
| w28 | 2 | 0.059232 | 0.791 |
| w29 | 14 | -0.07248 | -4.625 |
| w30 | 7 | 0.070594 | 3.891 |
| w31 | 6 | 0.138748 | 8.033 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 11 | -0.0907 | 9.18 |
| w5 | 15 | -0.02432 | 8.184 |
| w6 | 21 | 0.043772 | 25.207 |
| w7 | 7 | 0.128719 | 22.012 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.025993 | 0.846 |
| w11 | 14 | 0.113133 | 17.013 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.013588 | 0.808 |
| w14 | 20 | 0.108469 | 34.453 |
| w15 | 14 | 0.068876 | 19.793 |
| w16 | 21 | -0.001926 | 13.821 |
| w17 | 12 | -0.019324 | 4.453 |
| w18 | 20 | -0.122065 | -15.744 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | -0.073026 | -1.772 |
| w23 | 13 | -0.08099 | -8.248 |
| w24 | 9 | -0.023558 | 1.138 |
| w25 | 17 | -0.173438 | -20.758 |
| w26 | 8 | -0.002716 | -0.619 |
| w27 | 5 | 0.065885 | 9.648 |
| w28 | 3 | 0.099923 | 3.456 |
| w29 | 7 | 0.026734 | 10.837 |
| w30 | 4 | 0.037958 | 1.051 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | -0.111726 | -12.546 |
| w14 | 17 | 0.075168 | 24.656 |
| w15 | 8 | 0.081983 | 11.461 |
| w16 | 17 | 0.231011 | 62.251 |
| w17 | 15 | -0.005084 | 10.299 |
| w18 | 6 | 0.028514 | -1.527 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.051952 | -1.165 |
| w23 | 5 | 1.3e-05 | -2.495 |
| w24 | 8 | 0.110107 | 33.128 |
| w25 | 17 | -0.13314 | -17.678 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.006782 | 3.56 |
| w28 | 4 | 0.092266 | 4.97 |
| w29 | 1 | -0.077546 | -4.146 |
| w30 | 5 | 0.037045 | 0.083 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 9 | 0.135909 | 9.137 |
| w16 | 16 | 0.222054 | 63.524 |
| w17 | 2 | 0.083502 | 1.879 |
| w18 | 9 | 0.020215 | 3.473 |
| w19 | 5 | -0.121043 | -4.765 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.003073 | 0.207 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.013342 | -0.213 |
| w25 | 11 | -0.165939 | -22.472 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.025365 | -1.146 |
| w28 | 4 | 0.130015 | 2.938 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.001887 | -0.092 |
| w18 | 8 | -0.052264 | -3.106 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.140857 | 25.048 |
| w25 | 13 | -0.224866 | -30.851 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.009538 | 4.402 |
| w28 | 4 | 0.083679 | 2.078 |
| w29 | 3 | -0.090948 | -4.081 |
| w30 | 1 | 0.015749 | -0.098 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 12 | -0.109702 | -12.266 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.087807 | -4.016 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.036149 | -2.523 |
| w23 | 25 | 0.140976 | 16.162 |
| w24 | 19 | 0.144117 | 33.346 |
| w25 | 15 | 0.005265 | -0.665 |
| w26 | 9 | -0.013649 | 0.738 |
| w27 | 20 | -0.011605 | 26.816 |
| w28 | 9 | 0.030887 | -0.494 |
| w29 | 23 | -0.140785 | -12.442 |
| w30 | 5 | -0.135211 | -6.202 |
| w31 | 4 | -0.050739 | -3.831 |
| w32 | 12 | 0.018584 | -1.536 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.014205 | 7.288 |
| w25 | 14 | -0.216495 | -30.551 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.044855 | -2.283 |
| w28 | 4 | 0.116881 | 2.28 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 1 | -0.026162 | -0.384 |
| w24 | 6 | 0.151352 | 28.349 |
| w25 | 13 | -0.074517 | -8.737 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.036702 | -0.538 |
| w28 | 4 | 0.105607 | 3.491 |
| w29 | 1 | -0.075066 | -4.181 |
| w30 | 9 | -0.067412 | -9.673 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.092159 | 23.264 |
| w25 | 17 | -0.172917 | -17.109 |
| w26 | 3 | 0.074361 | 0.566 |
| w27 | 4 | -0.032553 | -2.14 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.036657 | -3.06 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.018822 | -0.004 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 14 | 0.067619 | 23.843 |
| w28 | 6 | 0.173071 | 6.699 |
| w29 | 11 | -0.045327 | -4.128 |
| w30 | 3 | 0.033881 | 0.483 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.133967 | 13.378 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.105748 | -9.384 |
| w14 | 19 | 0.062066 | 15.752 |
| w15 | 3 | -0.101866 | -2.996 |
| w16 | 18 | 0.091386 | 24.242 |
| w17 | 4 | -0.04811 | -5.079 |
| w18 | 5 | -0.130422 | -9.399 |
| w19 | 2 | -0.034787 | -0.884 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.085313 | -3.404 |
| w25 | 2 | -0.212366 | -11.457 |
| w26 | 6 | 0.102311 | 13.822 |
| w27 | 13 | 0.081135 | 24.574 |
| w28 | 2 | -0.010167 | -0.458 |
| w29 | 2 | -0.119631 | -5.415 |
| w30 | 15 | 0.140216 | 53.142 |
| w31 | 0 | -0.055433 | 0.0 |
| w32 | 10 | 0.085365 | 26.914 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | 0.127154 | 11.859 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.028007 | -1.63 |
| w14 | 12 | -0.011989 | 3.012 |
| w15 | 22 | -0.050403 | -2.246 |
| w16 | 23 | 0.090537 | 30.797 |
| w17 | 2 | 0.059385 | 5.928 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.069728 | -2.567 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | 0.20971 | 27.796 |
| w23 | 7 | -0.063003 | -5.027 |
| w24 | 10 | 0.082873 | 8.058 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.060994 | -4.387 |
| w27 | 9 | -0.098573 | -9.037 |
| w28 | 15 | -0.020025 | 0.262 |
| w29 | 12 | 0.109465 | 16.935 |
| w30 | 14 | -0.001378 | -0.973 |
| w31 | 7 | -0.136674 | -9.49 |
| w32 | 1 | 0.049028 | 5.77 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 4 | -0.030615 | -0.496 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.02896 | -0.664 |
| w23 | 0 | -0.121891 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 8 | -0.194715 | -23.223 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.003707 | 4.165 |
| w28 | 4 | 0.05642 | 2.091 |
| w29 | 14 | -0.068245 | -9.588 |
| w30 | 2 | 0.029011 | 0.183 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.017219 | -0.602 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.023219 | -0.476 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | -0.108901 | -6.685 |
| w25 | 12 | -0.210164 | -29.217 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | 0.019597 | 15.595 |
| w28 | 5 | 0.060126 | 1.444 |
| w29 | 9 | -0.037555 | -1.104 |
| w30 | 3 | -0.014621 | -1.206 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.058304 | 4.342 |
| w23 | 18 | 0.075219 | 3.65 |
| w24 | 13 | 0.051306 | 41.241 |
| w25 | 11 | 0.045671 | -0.453 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.021304 | 2.003 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.094966 | -5.874 |
| w30 | 3 | 0.068982 | 1.865 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.106088 | -7.607 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 10 | -0.076556 | -5.22 |
| w25 | 15 | -0.04676 | -5.777 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.047273 | 2.994 |
| w28 | 6 | 0.05921 | 1.946 |
| w29 | 1 | -0.053002 | -2.34 |
| w30 | 5 | -0.032381 | -3.01 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.126524 | -9.737 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.082158 | -1.902 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.115166 | 16.995 |
| w25 | 18 | -0.102903 | -16.263 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.065972 | -2.931 |
| w28 | 4 | 0.08499 | 1.931 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.145641 | -7.685 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.049233 | 8.511 |
| w25 | 14 | 0.021611 | 6.083 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.060131 | -2.979 |
| w28 | 5 | 0.131902 | 3.984 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.040953 | -3.545 |
| w18 | 3 | -0.015579 | -0.52 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.066975 | -3.218 |
| w22 | 5 | -0.058452 | -3.268 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.033526 | 5.991 |
| w25 | 13 | -0.05578 | 1.784 |
| w26 | 0 | -0.031581 | 0.0 |
| w27 | 8 | 0.106107 | 26.756 |
| w28 | 1 | 0.208057 | 2.854 |
| w29 | 2 | -0.057752 | -2.833 |
| w30 | 7 | 0.086168 | 3.458 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 7 | 0.077101 | 8.007 |
| w28 | 2 | 0.054137 | 1.292 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

