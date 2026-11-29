# Backtest of 077-03_choppy-agitated-close-position-reversal_1d

- Plan: `../../../../../03_test_plan/night9_fallcalmwide_run/plans/077-03_choppy-agitated-close-position-reversal_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | 0.043354 | 0.896 |
| w2 | 10 | 0.028019 | 0.64 |
| w3 | 0 | None | 0.0 |
| w4 | 5 | 0.124627 | 9.687 |
| w5 | 4 | -0.025288 | 0.265 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | 0.115132 | 10.859 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 5 | -0.004808 | -0.399 |
| w12 | 8 | 0.090582 | 6.231 |
| w13 | 8 | 0.282545 | 41.156 |
| w14 | 5 | -0.045675 | -0.822 |
| w15 | 11 | 0.089024 | 4.774 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.241929 | 18.442 |
| w18 | 6 | -0.127788 | -7.425 |
| w19 | 15 | -0.018227 | -0.852 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | 0.115351 | 7.138 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 13 | 0.010772 | -3.014 |
| w26 | 62 | 0.073002 | 11.587 |
| w27 | 20 | -0.024635 | -4.715 |
| w28 | 7 | 0.168912 | 12.67 |
| w29 | 4 | -0.063144 | -1.218 |
| w30 | 26 | 0.015035 | -2.004 |
| w31 | 13 | 0.167399 | 24.674 |
| w32 | 2 | 0.120703 | 6.794 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | 0.206449 | 0.0 |
| w3 | 2 | 0.074844 | 1.285 |
| w4 | 41 | -0.057486 | -27.976 |
| w5 | 0 | None | 0.0 |
| w6 | 6 | -0.035844 | -1.488 |
| w7 | 3 | -0.102523 | -1.794 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.030909 | -1.108 |
| w11 | 6 | -0.118025 | -7.472 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.12419 | 6.245 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.016395 | 0.692 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.131426 | 8.732 |
| w18 | 9 | 0.007482 | 0.129 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 14 | 0.0117 | 0.115 |
| w22 | 23 | -0.075924 | -10.517 |
| w23 | 25 | -0.03344 | -6.467 |
| w24 | 0 | None | 0.0 |
| w25 | 24 | -0.018066 | -4.929 |
| w26 | 11 | 0.026245 | -0.337 |
| w27 | 12 | -0.001561 | -0.686 |
| w28 | 19 | -0.087899 | -10.607 |
| w29 | 5 | -0.036163 | -2.156 |
| w30 | 4 | -0.012268 | -0.443 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 7 | 0.097259 | 5.936 |
| w13 | 20 | 0.075202 | 6.323 |
| w14 | 0 | None | 0.0 |
| w15 | 10 | 0.121353 | 10.99 |
| w16 | 10 | -0.031522 | -0.562 |
| w17 | 2 | 0.043949 | 0.268 |
| w18 | 0 | None | 0.0 |
| w19 | 7 | 0.027153 | 0.841 |
| w21 | 0 | 0.470104 | 0.0 |
| w22 | 0 | 0.166486 | 0.0 |
| w23 | 16 | -0.011075 | -2.775 |
| w24 | 8 | -0.015592 | -0.552 |
| w25 | 22 | 0.158847 | 19.463 |
| w26 | 10 | -0.367996 | -29.896 |
| w27 | 19 | -0.001413 | -1.653 |
| w28 | 24 | -0.037773 | -6.85 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.119782 | -3.996 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | 0.220326 | 17.936 |
| w14 | 0 | None | 0.0 |
| w15 | 18 | 0.125508 | 10.32 |
| w16 | 4 | -0.020186 | -1.233 |
| w17 | 5 | 0.000631 | -0.141 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.08635 | 2.106 |
| w20 | 12 | -0.046834 | -7.322 |
| w21 | 27 | 0.026327 | -1.816 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.014955 | -1.864 |
| w24 | 22 | -0.027686 | -10.18 |
| w25 | 29 | -0.003918 | -5.152 |
| w26 | 13 | -0.029813 | -2.417 |
| w27 | 2 | 0.081163 | 1.888 |
| w28 | 8 | -0.144212 | -9.392 |
| w29 | 2 | 0.090726 | 1.594 |
| w30 | 27 | 0.082802 | 3.809 |
| w31 | 10 | 0.035675 | 0.014 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 1 | 0.024651 | 0.283 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | 0.073737 | 2.576 |
| w11 | 5 | -0.113349 | -6.109 |
| w12 | 7 | 0.05157 | 2.439 |
| w13 | 5 | 0.122791 | 6.427 |
| w14 | 5 | -0.004859 | -0.357 |
| w15 | 5 | 0.122155 | 4.256 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.12249 | 4.108 |
| w18 | 5 | 0.041085 | 1.809 |
| w19 | 0 | None | 0.0 |
| w20 | 9 | -0.0133 | -0.637 |
| w21 | 17 | 0.059878 | 3.337 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 22 | -6.2e-05 | -1.484 |
| w26 | 23 | 0.036915 | 6.004 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.081772 | 7.684 |
| w29 | 1 | -0.120412 | -5.155 |
| w30 | 10 | -0.045077 | -4.173 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.041884 | -2.734 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.047503 | 0.939 |
| w20 | 4 | 0.119582 | 8.864 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.022797 | 0.449 |
| w23 | 5 | 0.189901 | 6.914 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.002701 | -0.338 |
| w26 | 18 | -0.094071 | -9.729 |
| w27 | 2 | 0.047827 | 3.444 |
| w28 | 15 | 0.059696 | 5.383 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 8 | 0.212008 | 7.097 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 28 | -0.088421 | -12.575 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.004828 | -1.738 |
| w28 | 19 | -0.024726 | -6.393 |
| w29 | 6 | 0.046384 | 1.59 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | -0.146388 | -10.986 |
| w32 | 15 | 0.089844 | 3.67 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.211504 | -9.441 |
| w21 | 7 | -0.19597 | -18.147 |
| w22 | 5 | 0.075851 | 3.043 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | -0.071545 | -8.684 |
| w26 | 5 | -0.106589 | -5.99 |
| w27 | 3 | 0.056916 | 4.408 |
| w28 | 3 | 0.004356 | -0.175 |
| w29 | 7 | -0.06564 | -5.64 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.031733 | 0.37 |
| w22 | 31 | 0.143088 | 7.501 |
| w23 | 14 | -0.137738 | -10.828 |
| w24 | 0 | None | 0.0 |
| w25 | 25 | 0.033363 | -1.303 |
| w26 | 16 | 0.011229 | -1.442 |
| w27 | 2 | -0.006662 | -0.378 |
| w28 | 43 | -0.040502 | -10.547 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.161317 | 7.222 |
| w31 | 11 | 0.034841 | -0.919 |
| w32 | 21 | 0.006402 | -4.083 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.094803 | -3.897 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.030727 | -1.919 |
| w25 | 9 | -0.127956 | -8.038 |
| w26 | 14 | 0.061238 | 4.705 |
| w27 | 1 | 0.127731 | 7.123 |
| w28 | 4 | 0.103783 | 3.568 |
| w29 | 25 | 0.005827 | -3.596 |
| w30 | 4 | 0.002191 | -0.036 |
| w31 | 1 | 0.138108 | 4.752 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 7 | -0.201915 | -8.963 |
| w27 | 1 | 0.087481 | 1.22 |
| w28 | 8 | 0.029124 | 0.892 |
| w29 | 2 | 0.020788 | 0.699 |
| w30 | 5 | -0.051376 | -2.32 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 3 | 0.01498 | 0.779 |
| w28 | 3 | 0.132123 | 7.935 |
| w29 | 19 | -0.09708 | -9.679 |
| w30 | 11 | -0.135808 | -10.672 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.093356 | 4.734 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 14 | 0.088606 | 5.765 |
| w12 | 1 | 0.264663 | 10.84 |
| w13 | 6 | -0.125612 | -16.526 |
| w14 | 1 | 0.084245 | 0.654 |
| w15 | 28 | 0.086848 | 9.537 |
| w16 | 8 | 0.064419 | 5.284 |
| w17 | 8 | 0.191226 | 9.978 |
| w18 | 18 | 0.000747 | -0.663 |
| w19 | 11 | 0.125788 | 7.625 |
| w20 | 3 | 0.108946 | 4.615 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 12 | 0.104176 | 6.209 |
| w24 | 4 | 0.103946 | 4.87 |
| w25 | 16 | 0.158748 | 17.073 |
| w26 | 11 | -0.082851 | -8.68 |
| w27 | 8 | -0.04173 | -3.274 |
| w28 | 21 | 0.027446 | 0.2 |
| w29 | 5 | 0.038487 | 0.681 |
| w30 | 2 | 0.006272 | -1.332 |
| w31 | 9 | 0.012433 | 0.206 |
| w32 | 4 | 0.007155 | 0.07 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 19 | 0.256247 | 24.794 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.031811 | -0.5 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 9 | 0.052028 | 2.902 |
| w17 | 11 | 0.003063 | -0.134 |
| w18 | 11 | 0.103995 | 5.226 |
| w19 | 18 | 0.079784 | 4.954 |
| w20 | 14 | -0.019058 | -4.015 |
| w21 | 21 | 0.051082 | 1.215 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.125835 | 4.261 |
| w25 | 59 | 0.151261 | 49.9 |
| w26 | 23 | 0.090725 | 4.589 |
| w27 | 24 | 0.11081 | 14.432 |
| w28 | 21 | 0.038424 | 3.549 |
| w29 | 2 | 0.192379 | 5.411 |
| w30 | 7 | 0.012913 | 0.805 |
| w31 | 4 | -0.13534 | -6.017 |
| w32 | 13 | -0.140977 | -10.872 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.045726 | -0.261 |
| w24 | 5 | 0.238609 | 12.101 |
| w25 | 14 | -0.047793 | -5.799 |
| w26 | 15 | -0.017295 | -3.363 |
| w27 | 6 | 0.032245 | 1.265 |
| w28 | 7 | -0.075938 | -6.338 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.037553 | -3.219 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | 0.162463 | 10.933 |
| w24 | 1 | 0.010692 | 0.567 |
| w25 | 25 | 0.054913 | 1.897 |
| w26 | 26 | -0.029736 | -7.943 |
| w27 | 7 | -0.096665 | -8.815 |
| w28 | 4 | 0.061093 | 2.336 |
| w29 | 1 | 0.023371 | 0.129 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 22 | -0.073311 | -8.398 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 18 | 0.070057 | 3.809 |
| w26 | 19 | -0.061788 | -10.085 |
| w27 | 11 | 0.139664 | 9.782 |
| w28 | 3 | -0.103215 | -5.574 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.091864 | 1.199 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 4 | -0.075987 | -3.421 |
| w28 | 7 | 0.043537 | 1.43 |
| w29 | 0 | 0.221913 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.045749 | 1.165 |
| w32 | 2 | 0.104933 | 3.903 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 16 | -0.013798 | -12.202 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | 0.09416 | 4.18 |
| w26 | 2 | -0.122006 | -3.441 |
| w27 | 3 | 0.105922 | 5.239 |
| w28 | 2 | 0.084274 | 2.374 |
| w29 | 7 | 0.16104 | 8.42 |
| w30 | 5 | -0.043356 | -2.246 |
| w31 | 3 | 0.012771 | 0.049 |
| w32 | 11 | 0.030713 | -0.042 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 22 | -0.062139 | -7.668 |
| w26 | 6 | 0.052074 | 0.671 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.00547 | -0.499 |
| w29 | 6 | 0.036255 | 1.155 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.026117 | -0.059 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | -0.018422 | -0.337 |
| w21 | 4 | -0.033437 | -1.577 |
| w22 | 20 | -0.152742 | -12.31 |
| w23 | 4 | 0.039771 | 1.448 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | 0.001531 | -0.044 |
| w26 | 16 | 0.082693 | 8.893 |
| w27 | 4 | -0.070654 | -5.342 |
| w28 | 8 | -0.087786 | -9.677 |
| w29 | 2 | 0.022887 | 1.565 |
| w30 | 5 | 0.061888 | 1.955 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 22 | -0.134158 | -10.944 |
| w32 | 0 | None | 0.0 |

