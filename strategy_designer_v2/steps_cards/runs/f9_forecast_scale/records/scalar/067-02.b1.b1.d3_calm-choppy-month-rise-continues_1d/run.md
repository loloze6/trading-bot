# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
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
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.015147 | 10.127 |
| w11 | 0 | None | 0.0 |
| w12 | 13 | -0.125505 | -8.572 |
| w13 | 17 | 0.107838 | 26.324 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | 0.065113 | 0.159 |
| w19 | 6 | 0.020453 | 6.699 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.055684 | 35.283 |
| w23 | 7 | -0.020971 | -4.388 |
| w24 | 11 | 0.110329 | 30.962 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 21 | 0.165528 | 32.271 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.41859 | 20.055 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.052995 | 0.0 |
| w2 | 0 | 0.015169 | 0.0 |
| w3 | 1 | -0.161176 | -0.11 |
| w4 | 1 | -0.106288 | -10.557 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | -0.039371 | 0.094 |
| w8 | 12 | -0.002639 | -2.763 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | 0.040005 | 14.753 |
| w14 | 4 | 0.044842 | 14.263 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | 0.009113 | 3.978 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | -0.034639 | 5.832 |
| w22 | 10 | -0.288609 | -15.15 |
| w23 | 19 | -0.294198 | -18.704 |
| w24 | 9 | -0.159951 | -8.224 |
| w25 | 21 | 0.081027 | 39.621 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.016817 | 21.075 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.092174 | 25.117 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.12072 | -11.556 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 4 | 0.030299 | 4.531 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.058519 | 9.694 |
| w14 | 1 | 0.216895 | 56.686 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.016621 | 1.945 |
| w18 | 25 | -0.013068 | 2.455 |
| w19 | 4 | -0.052822 | 3.482 |
| w21 | 0 | -0.006425 | 0.0 |
| w22 | 0 | -0.06057 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.123654 | 25.724 |
| w25 | 20 | 0.091979 | 32.223 |
| w26 | 1 | 0.045404 | 9.92 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.106877 | 30.205 |
| w30 | 15 | -0.063245 | -10.898 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.052618 | -6.03 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 2 | -0.062778 | -4.458 |
| w11 | 2 | 0.023115 | 0.505 |
| w12 | 11 | -0.046408 | -13.99 |
| w13 | 1 | -0.000386 | 5.431 |
| w14 | 5 | 0.036451 | 4.8 |
| w15 | 27 | -0.002611 | -6.273 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | -0.033597 | -15.383 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | 0.027009 | 7.751 |
| w23 | 17 | 0.167917 | 57.097 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.123196 | -11.026 |
| w27 | 5 | 0.091597 | 22.385 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.059044 | 3.676 |
| w30 | 18 | -0.084062 | -13.899 |
| w31 | 5 | 0.1725 | 2.813 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 18 | -0.21803 | -2.611 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | -0.001138 | 0.228 |
| w8 | 11 | 0.070985 | 2.351 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.087321 | -9.645 |
| w11 | 5 | 0.024314 | 1.617 |
| w12 | 11 | -0.180536 | -13.985 |
| w13 | 5 | 0.106268 | 53.447 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 17 | 0.042457 | 7.988 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.013305 | -0.499 |
| w24 | 9 | 0.021424 | 16.899 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.056523 | 8.149 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.199139 | 8.81 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | 0.11375 | 31.447 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 33 | 0.006015 | -1.968 |
| w23 | 14 | -0.046286 | -6.183 |
| w24 | 1 | 0.051167 | 47.41 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.37 | 49.76 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.043054 | -3.26 |
| w30 | 7 | -0.060822 | 2.307 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | -0.169471 | -21.45 |
| w16 | 6 | -0.078706 | -2.778 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.047427 | 25.931 |
| w19 | 24 | -0.062418 | 2.01 |
| w20 | 0 | None | 0.0 |
| w21 | 30 | -0.17567 | -20.089 |
| w22 | 24 | 0.06606 | 19.271 |
| w23 | 13 | -0.030716 | 2.581 |
| w24 | 4 | -0.03304 | 2.62 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.145529 | -12.909 |
| w30 | 20 | -0.076144 | 5.345 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | -0.039654 | -14.069 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | 0.130834 | 49.348 |
| w19 | 9 | -0.034828 | 15.198 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.319382 | -29.748 |
| w22 | 7 | 0.055942 | 2.111 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.020535 | 11.677 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.163592 | 54.921 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.023965 | -3.297 |
| w30 | 13 | -0.065815 | 5.27 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | -0.045392 | -6.606 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | 0.009995 | 2.336 |
| w19 | 2 | -0.004518 | 10.091 |
| w20 | 6 | -0.200459 | -18.012 |
| w21 | 3 | 0.077721 | 2.136 |
| w22 | 20 | -0.062688 | -8.511 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.062526 | 10.306 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.013515 | 1.546 |
| w31 | 24 | -0.154121 | -11.794 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 10 | -0.056416 | 1.135 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 39 | -0.056557 | -14.562 |
| w23 | 8 | -0.021149 | 2.717 |
| w24 | 5 | -0.036743 | 3.452 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.046905 | 14.463 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.196589 | -2.818 |
| w30 | 15 | -0.011471 | -17.733 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 14 | -0.017712 | 5.104 |
| w24 | 5 | 0.134304 | 47.735 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.135183 | 31.523 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.068227 | -6.902 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 10 | -0.030915 | -4.648 |
| w27 | 6 | 0.075526 | 18.84 |
| w28 | 3 | -0.008062 | 1.096 |
| w29 | 15 | -0.060085 | -8.036 |
| w30 | 26 | -0.07831 | -18.186 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.115144 | 43.197 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.01449 | -3.06 |
| w30 | 12 | -0.032902 | -2.036 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 4 | -0.104971 | -8.883 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 10 | 0.062745 | 2.903 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | -0.135381 | -7.467 |
| w16 | 4 | -0.049763 | -13.655 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | -0.009623 | -1.248 |
| w19 | 21 | 0.077901 | 18.126 |
| w20 | 4 | 0.100137 | 5.583 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.131471 | -25.078 |
| w25 | 3 | 0.034535 | 5.965 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | -0.199693 | -19.067 |
| w30 | 5 | 0.018221 | 20.149 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 3 | 0.092655 | 7.141 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | -0.105146 | -12.157 |
| w11 | 8 | -0.017618 | 0.31 |
| w12 | 15 | 0.004567 | 7.934 |
| w13 | 11 | 0.03004 | 20.29 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 27 | -0.030026 | 3.342 |
| w19 | 10 | -0.135852 | -27.145 |
| w20 | 2 | -0.142763 | 0.861 |
| w21 | 11 | -0.040113 | -4.907 |
| w22 | 28 | 0.022538 | 3.991 |
| w23 | 46 | 0.044838 | 14.395 |
| w24 | 17 | -0.005744 | 3.883 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 31 | 0.005196 | -35.279 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.120071 | -4.38 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.05921 | -1.572 |
| w23 | 18 | -0.019731 | 6.739 |
| w24 | 22 | -0.167746 | -20.47 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.226265 | 79.567 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.07594 | 17.587 |
| w30 | 6 | 0.196692 | 6.432 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.101265 | 27.717 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.154588 | -28.955 |
| w22 | 21 | 0.052496 | 10.684 |
| w23 | 29 | 0.027804 | 0.813 |
| w24 | 24 | -0.025217 | 8.939 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.15253 | -11.783 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.030119 | 0.531 |
| w30 | 10 | -0.091309 | 1.094 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.262643 | 0.133 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | 0.093356 | 40.01 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | -0.112331 | -8.399 |
| w25 | 2 | -0.068822 | -16.371 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.080503 | 16.972 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | -0.098921 | -7.041 |
| w30 | 10 | 0.159505 | 12.457 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.129468 | 37.626 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.053441 | 29.332 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | -0.056727 | -4.182 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | -0.190464 | -25.259 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 17 | -0.062875 | -10.771 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.076041 | -9.455 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.033663 | 2.064 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.027009 | 11.965 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.092999 | 40.333 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.130569 | -6.495 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.004991 | -3.823 |
| w23 | 26 | -0.047557 | -7.959 |
| w24 | 3 | 0.044776 | 39.376 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.121734 | 47.33 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | -0.109256 | -5.606 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 7 | -0.026085 | -3.71 |
| w32 | 10 | -0.01756 | -4.066 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 15 | -0.110741 | -14.356 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.620212 | 53.477 |
| w22 | 22 | -0.065397 | -13.604 |
| w23 | 20 | -0.062252 | -9.301 |
| w24 | 8 | -0.031429 | 4.611 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.064841 | 24.25 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.089161 | -8.954 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.101034 | -11.979 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 24 | -0.068464 | -12.942 |
| w30 | 13 | -0.026786 | -19.61 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.105243 | -10.879 |

