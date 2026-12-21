# Backtest of 103-02.d1.e1_wide-day-three-day-rise_1d

- Plan: `../../../../../03_test_plan/loop20261203b_r03_run/plans/103-02.d1.e1_wide-day-three-day-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 34 | -0.01199 | -2.406 |
| w2 | 26 | -0.122595 | -9.514 |
| w3 | 8 | 0.082369 | 7.232 |
| w4 | 58 | -0.015709 | 4.266 |
| w5 | 71 | 0.069904 | 103.2 |
| w6 | 79 | 0.02988 | 86.436 |
| w7 | 26 | -0.266946 | -28.79 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 47 | -0.095574 | 5.406 |
| w12 | 16 | -0.128829 | -22.714 |
| w13 | 0 | None | 0.0 |
| w14 | 19 | -0.072946 | -3.689 |
| w15 | 0 | None | 0.0 |
| w16 | 67 | -0.228075 | -1.904 |
| w17 | 13 | -0.147768 | -20.774 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 93 | -0.005995 | 24.463 |
| w26 | 45 | -0.062534 | -9.626 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.010169 | 3.258 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 12 | 0.028176 | 2.958 |
| w5 | 90 | 0.085267 | 62.878 |
| w6 | 31 | -0.113618 | -9.044 |
| w7 | 50 | -0.008653 | -0.986 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 30 | -0.037974 | 7.65 |
| w11 | 15 | -0.13669 | -14.611 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 37 | 0.171168 | 43.298 |
| w16 | 73 | -0.152156 | 18.715 |
| w17 | 17 | 0.001292 | -6.036 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.0023 | -0.51 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | -0.137329 | -7.947 |
| w26 | 33 | 0.038282 | -1.949 |
| w27 | 13 | -0.144852 | -7.784 |
| w28 | 46 | -0.028994 | -3.897 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 10 | -0.298012 | -15.899 |
| w16 | 53 | -0.015608 | 46.795 |
| w17 | 34 | -0.084827 | -11.986 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.11902 | -0.019 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.104073 | -1.734 |
| w26 | 4 | -0.026605 | -1.163 |
| w27 | 18 | -0.170667 | -11.908 |
| w28 | 64 | -0.064939 | -0.034 |
| w29 | 19 | 0.037942 | 6.994 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 80 | -0.043887 | 42.987 |
| w17 | 16 | 0.074427 | 5.316 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 40 | -0.181665 | -13.754 |
| w24 | 20 | 0.082405 | 9.995 |
| w25 | 49 | 0.103761 | 56.749 |
| w26 | 30 | 0.055954 | 2.042 |
| w27 | 2 | -0.061736 | -1.116 |
| w28 | 19 | -0.080527 | -8.377 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.050518 | -2.629 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 20 | 0.078255 | 17.142 |
| w5 | 86 | 0.023626 | 83.706 |
| w6 | 27 | -0.101723 | -3.703 |
| w7 | 10 | -0.075105 | -6.622 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 30 | 0.034769 | 12.97 |
| w15 | 42 | 0.053032 | 34.099 |
| w16 | 63 | -0.149691 | 30.588 |
| w17 | 45 | -0.052304 | -3.353 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 79 | 0.077563 | 21.928 |
| w26 | 41 | -0.00105 | -5.009 |
| w27 | 2 | -0.045822 | -0.645 |
| w28 | 21 | -0.010957 | -8.179 |
| w29 | 8 | -0.097228 | -0.087 |
| w30 | 6 | -0.206574 | -11.655 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 59 | -0.035402 | 28.752 |
| w15 | 6 | -0.010514 | 0.885 |
| w16 | 73 | -0.101414 | 49.754 |
| w17 | 50 | 0.090245 | 47.872 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 68 | 0.076743 | -6.565 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | -0.094112 | 0.045 |
| w28 | 39 | -0.040977 | -9.192 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 60 | 0.083749 | 4.248 |
| w16 | 54 | -0.151842 | -0.969 |
| w17 | 4 | 0.082163 | 7.103 |
| w18 | 40 | -0.12004 | -13.859 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.050522 | -0.344 |
| w25 | 72 | 0.13193 | 8.65 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.182587 | -11.194 |
| w28 | 21 | -0.077465 | -0.13 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.096628 | 1.44 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.094478 | -1.524 |
| w25 | 63 | 0.083289 | 5.243 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.095086 | -2.831 |
| w28 | 36 | -0.011352 | -10.7 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.211528 | -12.721 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.023854 | 1.008 |
| w23 | 12 | 0.007021 | 1.953 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.176153 | -12.198 |
| w26 | 13 | -0.161701 | -12.739 |
| w27 | 60 | 0.08941 | 71.353 |
| w28 | 75 | -0.050404 | 1.869 |
| w29 | 12 | 0.090682 | 15.343 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.099586 | -1.322 |
| w25 | 61 | 0.079647 | -0.551 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.129428 | -7.44 |
| w28 | 20 | -0.043553 | -1.206 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 22 | 0.107501 | 26.505 |
| w25 | 70 | 0.153377 | 12.559 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.062987 | -0.836 |
| w28 | 19 | -0.069712 | -11.219 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 77 | 0.042243 | 39.798 |
| w26 | 38 | -0.138263 | -15.142 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 36 | -0.1257 | -6.451 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 28 | 0.084816 | 32.796 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.159286 | -10.611 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 24 | -0.139423 | -15.261 |
| w14 | 15 | -0.025941 | 0.276 |
| w15 | 7 | -0.059494 | -6.692 |
| w16 | 56 | -0.095941 | 26.746 |
| w17 | 15 | 0.026784 | -0.828 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.222467 | -19.013 |
| w26 | 19 | 0.003255 | 3.087 |
| w27 | 26 | -0.096152 | -10.384 |
| w28 | 18 | -0.047392 | -4.519 |
| w29 | 0 | None | 0.0 |
| w30 | 45 | -0.123086 | 15.637 |
| w31 | 27 | -0.134141 | -17.297 |
| w32 | 7 | -0.154785 | -4.279 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 5 | 0.020582 | 1.511 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 10 | -0.008223 | 1.811 |
| w15 | 30 | -0.09012 | -3.375 |
| w16 | 66 | 0.110008 | 78.602 |
| w17 | 20 | -0.133501 | -11.417 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 53 | -0.053834 | 1.093 |
| w27 | 8 | 0.008553 | 0.395 |
| w28 | 48 | -0.056013 | 3.799 |
| w29 | 38 | -0.103926 | -18.38 |
| w30 | 33 | -0.044434 | 7.016 |
| w31 | 23 | -0.039784 | -3.105 |
| w32 | 3 | -0.028992 | 3.507 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | -0.21364 | -17.91 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.028469 | 1.056 |
| w28 | 25 | -0.164977 | -16.195 |
| w29 | 17 | 0.006248 | 0.663 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | -0.323582 | -22.935 |
| w26 | 0 | None | 0.0 |
| w27 | 75 | 0.066617 | 58.505 |
| w28 | 33 | -0.00041 | -8.525 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 12 | -0.082668 | 0.983 |
| w23 | 4 | -0.108403 | -2.823 |
| w24 | 0 | None | 0.0 |
| w25 | 20 | -0.005805 | -3.53 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 20 | -0.101364 | -7.104 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 41 | -0.05309 | -15.078 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.0433 | -0.887 |
| w28 | 34 | 0.06798 | -6.357 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.084282 | -4.679 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 24 | -0.103826 | -5.09 |
| w23 | 4 | -0.055119 | -4.06 |
| w24 | 0 | None | 0.0 |
| w25 | 54 | 0.071065 | 11.86 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.05537 | -0.954 |
| w28 | 21 | -0.024497 | -1.477 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 38 | -0.102056 | -4.887 |
| w23 | 8 | -0.08025 | -5.47 |
| w24 | 17 | -0.027256 | 4.605 |
| w25 | 68 | 0.159765 | 39.141 |
| w26 | 28 | 0.029411 | -3.04 |
| w27 | 2 | -0.084221 | -1.546 |
| w28 | 13 | 0.02446 | 1.355 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 47 | 0.034781 | 1.777 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | -0.078975 | -6.219 |
| w22 | 6 | 0.084542 | 6.193 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 34 | -0.065717 | -0.807 |
| w26 | 30 | 0.061795 | -3.224 |
| w27 | 20 | -0.19025 | -9.181 |
| w28 | 31 | -0.020444 | -10.564 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

