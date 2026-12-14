# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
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
| w10 | 1 | 0.018147 | 9.991 |
| w11 | 0 | None | 0.0 |
| w12 | 14 | -0.125505 | -9.217 |
| w13 | 18 | 0.112541 | 38.312 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | 0.06371 | 1.603 |
| w19 | 7 | 0.020453 | 6.944 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.059228 | 36.66 |
| w23 | 7 | -0.020971 | -4.897 |
| w24 | 11 | 0.118387 | 33.098 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 19 | 0.16577 | 36.312 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.41859 | 23.293 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.054543 | 0.0 |
| w2 | 0 | 0.010883 | 0.0 |
| w3 | 1 | -0.160574 | -0.11 |
| w4 | 1 | -0.106288 | -10.557 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | -0.039371 | 0.106 |
| w8 | 13 | -0.002639 | -4.154 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.042267 | 14.948 |
| w14 | 4 | 0.048544 | 14.385 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | 0.016333 | 5.557 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | -0.03074 | 8.172 |
| w22 | 11 | -0.288609 | -17.376 |
| w23 | 20 | -0.30092 | -23.96 |
| w24 | 9 | -0.159951 | -9.518 |
| w25 | 19 | 0.081313 | 36.371 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.013376 | 21.916 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.107667 | 28.643 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.12072 | -13.277 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 3 | 0.033564 | 4.141 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.058734 | 11.352 |
| w14 | 1 | 0.217044 | 56.686 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.018548 | 2.467 |
| w18 | 26 | -0.020406 | 1.916 |
| w19 | 4 | -0.052822 | 4.011 |
| w21 | 0 | -0.004899 | 0.0 |
| w22 | 0 | -0.060864 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.127267 | 27.025 |
| w25 | 16 | 0.101861 | 40.802 |
| w26 | 1 | 0.045649 | 9.92 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.111906 | 31.715 |
| w30 | 15 | -0.059831 | -10.361 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.052618 | -6.03 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.063618 | -4.391 |
| w11 | 3 | 0.023115 | 0.535 |
| w12 | 9 | -0.039898 | -17.97 |
| w13 | 1 | 0.001918 | 5.431 |
| w14 | 4 | 0.039671 | 5.957 |
| w15 | 29 | -0.002654 | -7.099 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | -0.037874 | -17.252 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | 0.026376 | 7.799 |
| w23 | 18 | 0.159214 | 56.093 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.127811 | -11.97 |
| w27 | 2 | 0.104373 | 24.239 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.059044 | 3.877 |
| w30 | 21 | -0.08468 | -15.477 |
| w31 | 5 | 0.1725 | 2.975 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 17 | -0.216265 | -1.465 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | 0.001064 | 0.488 |
| w8 | 11 | 0.062663 | 0.927 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.081068 | -11.343 |
| w11 | 6 | 0.024314 | 1.198 |
| w12 | 11 | -0.180536 | -16.71 |
| w13 | 2 | 0.108932 | 63.838 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 18 | 0.042083 | 6.241 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.009645 | 1.084 |
| w24 | 9 | 0.021052 | 17.182 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.069849 | 11.054 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.199139 | -3.189 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 12 | 0.107985 | 31.954 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 30 | 0.00429 | 3.832 |
| w23 | 14 | -0.043949 | -6.085 |
| w24 | 1 | 0.051167 | 47.41 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.37 | 49.76 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.041761 | -1.607 |
| w30 | 7 | -0.061779 | 2.752 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | -0.161502 | -21.489 |
| w16 | 4 | -0.072712 | -2.732 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.049121 | 26.237 |
| w19 | 30 | -0.066172 | -0.054 |
| w20 | 0 | None | 0.0 |
| w21 | 32 | -0.175135 | -22.527 |
| w22 | 19 | 0.087916 | 26.283 |
| w23 | 12 | -0.03172 | 2.805 |
| w24 | 5 | -0.021951 | 5.335 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.144622 | -13.727 |
| w30 | 20 | -0.07611 | 8.099 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | -0.047106 | -23.697 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | 0.126065 | 48.577 |
| w19 | 10 | -0.030096 | 19.407 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.317306 | -33.329 |
| w22 | 7 | 0.055942 | 2.409 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.016294 | 12.793 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.174819 | 52.05 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.024667 | -4.076 |
| w30 | 18 | -0.057696 | 3.723 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | -0.045392 | -7.277 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 20 | 0.011344 | 1.997 |
| w19 | 2 | -0.004518 | 11.621 |
| w20 | 6 | -0.178574 | -18.105 |
| w21 | 3 | 0.077721 | 2.368 |
| w22 | 19 | -0.060137 | -8.473 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 13 | 0.062526 | 9.762 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.015225 | 1.352 |
| w31 | 24 | -0.145585 | -11.3 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | -0.056416 | 1.999 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 35 | -0.051834 | -18.554 |
| w23 | 5 | -0.015293 | 3.474 |
| w24 | 5 | -0.032822 | 4.613 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.049205 | 14.463 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.196589 | -3.297 |
| w30 | 17 | -0.003441 | -15.065 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 12 | -0.017737 | 5.58 |
| w24 | 3 | 0.130791 | 43.341 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.138246 | 36.425 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.07534 | -8.511 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.030915 | -2.964 |
| w27 | 7 | 0.07913 | 20.926 |
| w28 | 5 | -0.008062 | 0.95 |
| w29 | 17 | -0.05975 | -7.651 |
| w30 | 24 | -0.075197 | -19.637 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.111682 | 43.659 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.010475 | -2.445 |
| w30 | 12 | -0.033209 | -4.145 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 4 | -0.104971 | -10.267 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 10 | 0.074964 | 5.331 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | -0.132779 | -8.81 |
| w16 | 4 | -0.049763 | -15.64 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | 0.002286 | 4.195 |
| w19 | 22 | 0.080627 | 20.886 |
| w20 | 4 | 0.100137 | 6.425 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | -0.136148 | -27.606 |
| w25 | 3 | 0.039611 | 7.035 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | -0.199693 | -20.256 |
| w30 | 5 | 0.018564 | 21.622 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 3 | 0.092655 | 8.254 |
| w9 | 0 | None | 0.0 |
| w10 | 8 | -0.107235 | -13.218 |
| w11 | 9 | -0.007035 | 1.909 |
| w12 | 15 | 0.005911 | 9.139 |
| w13 | 10 | 0.035276 | 24.345 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 28 | -0.030026 | 2.023 |
| w19 | 10 | -0.135831 | -30.685 |
| w20 | 2 | -0.142763 | 0.989 |
| w21 | 9 | -0.03485 | -4.681 |
| w22 | 37 | 0.023514 | 3.855 |
| w23 | 42 | 0.058964 | 19.782 |
| w24 | 16 | 0.000762 | 3.73 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 31 | 0.011455 | -37.595 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.120071 | -5.052 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.05921 | -1.317 |
| w23 | 17 | -0.005553 | 13.509 |
| w24 | 23 | -0.163475 | -19.58 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.226812 | 79.567 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | 0.087619 | 21.177 |
| w30 | 8 | 0.196692 | 6.448 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.110714 | 35.5 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 7 | -0.158768 | -32.269 |
| w22 | 24 | 0.053249 | 9.889 |
| w23 | 26 | 0.028604 | 0.986 |
| w24 | 22 | -0.014027 | 11.947 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.138185 | -11.536 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.030119 | 0.61 |
| w30 | 11 | -0.083193 | 1.902 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.262643 | 2.235 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | 0.109683 | 48.927 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.112331 | -9.739 |
| w25 | 2 | -0.068822 | -16.371 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.086544 | 18.462 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.092858 | -6.468 |
| w30 | 11 | 0.159505 | 14.007 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.14437 | 47.503 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.062285 | 31.679 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.053171 | -3.691 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | -0.190085 | -27.542 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 17 | -0.063571 | -13.182 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.070689 | -9.455 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.030694 | 2.311 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.022282 | 13.45 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.101121 | 39.921 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.130569 | -7.473 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.004991 | -3.823 |
| w23 | 28 | -0.047071 | -8.073 |
| w24 | 3 | 0.048036 | 39.376 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.120527 | 49.487 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | -0.109256 | -6.577 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 6 | -0.031103 | -4.933 |
| w32 | 11 | -0.007134 | -3.059 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.107713 | -14.678 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.620212 | 53.477 |
| w22 | 23 | -0.065202 | -13.494 |
| w23 | 19 | -0.059651 | -9.855 |
| w24 | 7 | -0.022361 | 5.967 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.078584 | 24.046 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.085415 | -8.048 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.098964 | -12.802 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 25 | -0.06353 | -13.415 |
| w30 | 15 | -0.026588 | -22.003 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.100118 | -10.469 |

