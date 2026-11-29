# Backtest of 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins.d2_strong-nearness-power-reversals.d1_nearness-power-reversal-long_1d

- Plan: `../../../../../03_test_plan/retest_learned_run/plans/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins.d2_strong-nearness-power-reversals.d1_nearness-power-reversal-long_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 12 | 0.14299 | 76.087 |
| w11 | 6 | 0.070635 | 3.337 |
| w12 | 23 | 0.215876 | 15.914 |
| w13 | 6 | 0.077093 | 5.551 |
| w14 | 23 | -0.182535 | 39.224 |
| w15 | 35 | -0.066103 | 43.667 |
| w16 | 16 | 0.180115 | 22.613 |
| w17 | 16 | -0.013573 | -17.342 |
| w18 | 4 | 0.141855 | 2.307 |
| w19 | 13 | -0.100875 | -9.584 |
| w20 | 1 | -0.101984 | -3.947 |
| w21 | 19 | -0.129895 | -20.187 |
| w22 | 14 | 0.199529 | 64.745 |
| w23 | 4 | 0.076804 | -0.006 |
| w24 | 24 | -0.016966 | 19.221 |
| w25 | 32 | 0.127474 | 26.348 |
| w26 | 31 | 0.208698 | 33.821 |
| w27 | 39 | 0.161976 | 55.282 |
| w28 | 13 | -0.132085 | -12.581 |
| w29 | 21 | 0.172564 | 21.249 |
| w30 | 20 | 0.201235 | 17.611 |
| w31 | 22 | 0.057265 | -18.417 |
| w32 | 4 | 0.224861 | 37.018 |

- LTCUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 20 | 0.031794 | 69.005 |
| w11 | 1 | 0.019415 | -0.42 |
| w12 | 9 | 0.205185 | 2.969 |
| w13 | 4 | 0.084769 | 4.836 |
| w14 | 17 | 0.044011 | 42.625 |
| w15 | 31 | 0.100446 | 24.615 |
| w16 | 3 | 0.172211 | 3.735 |
| w17 | 14 | 0.043367 | 13.034 |
| w18 | 3 | 0.051025 | 1.754 |
| w19 | 19 | -0.090902 | -17.607 |
| w20 | 18 | -0.106346 | -25.133 |
| w21 | 20 | -0.016259 | 4.321 |
| w22 | 3 | 0.167066 | 2.344 |
| w23 | 8 | -0.177709 | -22.624 |
| w24 | 7 | 0.211794 | 7.675 |
| w25 | 13 | 0.144784 | 17.183 |
| w26 | 23 | 0.071401 | -6.195 |
| w27 | 19 | 0.0143 | 18.483 |
| w28 | 21 | 0.184249 | 27.382 |
| w29 | 11 | 0.208829 | 14.303 |
| w30 | 2 | -0.244362 | -4.469 |
| w31 | 13 | 0.142887 | 1.809 |
| w32 | 24 | 0.143589 | 19.032 |

- XRPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | 0.124801 | 0.0 |
| w22 | 0 | 0.019795 | 0.0 |
| w23 | 0 | 0.038569 | 0.0 |
| w24 | 0 | 0.02867 | 0.0 |
| w25 | 0 | -0.017646 | 0.0 |
| w26 | 0 | 0.066259 | 0.0 |
| w27 | 8 | 0.043931 | 0.36 |
| w28 | 23 | 0.097814 | 13.681 |
| w29 | 23 | 0.127944 | 11.479 |
| w30 | 24 | 0.169954 | 8.592 |
| w31 | 5 | -0.145814 | -7.869 |
| w32 | 14 | 0.165979 | 27.973 |

- BCHUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.137377 | 3.474 |
| w23 | 18 | 0.079905 | 48.676 |
| w24 | 9 | 0.063072 | 13.712 |
| w25 | 22 | -0.030127 | 6.262 |
| w26 | 30 | 0.077646 | -11.248 |
| w27 | 11 | 0.047601 | 7.881 |
| w28 | 31 | -0.060513 | -18.046 |
| w29 | 18 | 0.067618 | 32.805 |
| w30 | 26 | -0.088599 | -6.704 |
| w31 | 13 | -0.016671 | -8.529 |
| w32 | 18 | -0.02538 | -38.696 |

- ETHUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 14 | 0.238132 | 24.741 |
| w17 | 22 | 0.035434 | 21.121 |
| w18 | 2 | 0.110831 | 1.413 |
| w19 | 17 | -0.115589 | -15.542 |
| w20 | 11 | -0.0916 | -19.288 |
| w21 | 25 | -0.13581 | -29.034 |
| w22 | 14 | 0.120139 | 49.887 |
| w23 | 22 | 0.045145 | 2.575 |
| w24 | 6 | -0.060253 | 2.799 |
| w25 | 20 | -0.053178 | -4.493 |
| w26 | 21 | 0.18513 | 31.605 |
| w27 | 11 | 0.00412 | 9.647 |
| w28 | 11 | 0.129575 | 8.554 |
| w29 | 5 | -0.133933 | 1.258 |
| w30 | 13 | 0.094916 | 2.047 |
| w31 | 12 | 0.056714 | 0.741 |
| w32 | 21 | 0.133251 | 44.937 |

- ADAUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 29 | 0.081989 | -0.943 |
| w26 | 21 | 0.062863 | -8.209 |
| w27 | 9 | 0.326864 | 46.058 |
| w28 | 4 | -0.280281 | -6.915 |
| w29 | 27 | 0.005579 | 7.824 |
| w30 | 13 | 0.005529 | -9.531 |
| w31 | 1 | 0.097245 | 1.487 |
| w32 | 9 | 0.052977 | 6.881 |

- ATOMUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 14 | -0.017226 | 4.957 |
| w28 | 9 | 0.065694 | -0.779 |
| w29 | 2 | -0.064829 | 0.189 |
| w30 | 4 | 0.017654 | -5.35 |
| w31 | 26 | -0.15403 | -22.788 |
| w32 | 25 | -0.072917 | -24.441 |

- ALGOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 10 | 0.016614 | 2.327 |
| w30 | 2 | -0.04136 | -0.927 |
| w31 | 12 | -0.03324 | -20.393 |
| w32 | 22 | -0.0412 | -18.28 |

- TRXUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 0 | None | 0.0 |
| w30 | 0 | 0.118196 | 0.0 |
| w31 | 18 | -0.070591 | 3.131 |
| w32 | 8 | -0.040651 | 2.721 |

- DOTUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 5 | -0.148683 | -8.001 |
| w32 | 17 | -0.049781 | -15.764 |

- AVAXUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- NEARUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- SUIUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- ZECUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 21 | 0.017475 | 10.779 |
| w20 | 10 | 0.115159 | 4.472 |
| w21 | 11 | -0.032786 | -16.92 |
| w22 | 29 | 0.096365 | 21.928 |
| w23 | 17 | -0.232692 | -42.276 |
| w24 | 34 | 0.039394 | 22.252 |
| w25 | 5 | 0.108104 | 6.483 |
| w26 | 9 | 0.054913 | 5.085 |
| w27 | 23 | 0.014707 | 32.442 |
| w28 | 27 | 0.073661 | -4.562 |
| w29 | 6 | 0.129005 | 2.316 |
| w30 | 21 | -0.048479 | 22.045 |
| w31 | 27 | 0.038057 | -3.694 |
| w32 | 3 | 0.089687 | 3.153 |

- XMRUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 18 | -0.265604 | -28.27 |
| w21 | 26 | -0.215448 | -17.592 |
| w22 | 6 | 0.132453 | 3.807 |
| w23 | 14 | 0.120573 | 19.607 |
| w24 | 1 | 0.059063 | 1.072 |
| w25 | 11 | -0.03496 | -15.03 |
| w26 | 5 | 0.143505 | 5.644 |
| w27 | 23 | 0.108592 | 18.356 |
| w28 | 14 | 0.224716 | 36.076 |
| w29 | 19 | -0.023501 | -18.546 |
| w30 | 20 | 0.109681 | 37.001 |
| w31 | 11 | -0.103577 | -23.106 |
| w32 | 2 | 0.063012 | 4.304 |

- CRVUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 9 | -0.07214 | -7.207 |
| w32 | 34 | 0.110207 | 56.762 |

- AAVEUSD: 1 of 32 windows run. 31 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w32 | 13 | 0.078558 | 29.384 |

- INJUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- LDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- FILUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 7 | -0.025751 | -4.014 |
| w32 | 15 | 0.091616 | 10.449 |

- GRTUSD: 1 of 32 windows run. 31 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29, w30, w31 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w32 | 16 | 0.137827 | 15.522 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
- DOGEUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1880 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 1 | -0.062453 | 1.153 |
| w30 | 3 | -0.017494 | -2.23 |
| w31 | 11 | 0.024754 | -0.957 |
| w32 | 16 | -0.042589 | -19.152 |

- PEPEUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1880 days asked).
