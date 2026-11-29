# Backtest of 060-02.d1.d2.d1_volume-signal-in-deeper-falls_1d

- Plan: `../../../../../03_test_plan/night8_fallingcalm_run/plans/060-02.d1.d2.d1_volume-signal-in-deeper-falls_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 1 | 0.049617 | 8.926 |
| w2 | 2 | 0.03589 | 1.392 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 14 | 0.155532 | 15.43 |
| w8 | 12 | 0.137275 | 14.901 |
| w9 | 13 | -0.002156 | -24.456 |
| w10 | 1 | 0.043145 | 0.763 |
| w11 | 3 | 0.059413 | 4.641 |
| w12 | 27 | -0.043102 | 3.21 |
| w13 | 1 | 0.122017 | 25.491 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.034784 | -6.927 |
| w17 | 17 | -0.126273 | -32.714 |
| w18 | 1 | 0.066626 | 3.319 |
| w19 | 20 | 0.079678 | 20.85 |
| w20 | 14 | 0.084178 | 14.089 |
| w21 | 7 | -0.082039 | -21.861 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.114158 | -12.178 |
| w24 | 2 | 0.033487 | 0.101 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.058552 | 2.006 |
| w27 | 0 | None | 0.0 |
| w28 | 13 | 0.00285 | -15.347 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.000937 | -11.815 |
| w31 | 6 | -0.079813 | -34.154 |
| w32 | 1 | 0.05503 | 9.306 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | 0.002987 | -0.261 |
| w2 | 8 | -0.113054 | -9.038 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 4 | 0.034734 | -7.463 |
| w7 | 14 | 0.079224 | 14.779 |
| w8 | 31 | 0.167565 | 52.803 |
| w9 | 19 | 0.097863 | 7.665 |
| w10 | 0 | None | 0.0 |
| w11 | 14 | 0.125297 | 23.913 |
| w12 | 21 | -0.110027 | -4.75 |
| w13 | 5 | 0.069709 | -5.115 |
| w14 | 4 | -0.035663 | -2.14 |
| w15 | 2 | -0.0105 | -3.307 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.123739 | 16.746 |
| w18 | 12 | 0.014695 | -6.509 |
| w19 | 25 | -0.037334 | -0.177 |
| w20 | 14 | -0.067684 | -32.985 |
| w21 | 5 | 0.041011 | 1.67 |
| w22 | 5 | -0.059056 | -9.193 |
| w23 | 10 | 0.038104 | 5.531 |
| w24 | 2 | 0.001616 | 0.058 |
| w25 | 0 | None | 0.0 |
| w26 | 17 | 0.046943 | 11.238 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | -0.001177 | -9.884 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | 0.05044 | 8.519 |
| w31 | 8 | -0.102631 | -33.067 |
| w32 | 6 | -0.046643 | -11.784 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 160 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 18 | 0.050278 | 16.661 |
| w8 | 23 | 0.12204 | 45.017 |
| w9 | 10 | -0.086924 | -16.208 |
| w10 | 10 | -0.069813 | 3.381 |
| w11 | 13 | 0.008326 | 12.235 |
| w12 | 18 | 0.028081 | 5.933 |
| w13 | 9 | 0.111539 | 7.737 |
| w14 | 2 | -0.007397 | 0.007 |
| w15 | 2 | 0.039852 | 1.268 |
| w16 | 4 | -0.00421 | 8.692 |
| w17 | 18 | 0.029829 | 10.058 |
| w18 | 9 | -0.031871 | -6.537 |
| w19 | 21 | 0.068817 | 17.058 |
| w21 | 5 | 0.008019 | 5.515 |
| w22 | 2 | -0.024906 | -1.519 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | -0.045522 | -8.949 |
| w26 | 8 | 0.114057 | 17.182 |
| w27 | 2 | -0.001972 | 4.285 |
| w28 | 8 | -0.05469 | -5.395 |
| w29 | 0 | None | 0.0 |
| w30 | 20 | 0.03881 | 19.076 |
| w31 | 14 | -0.075915 | -35.765 |
| w32 | 8 | 0.033241 | 19.042 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 27 | 0.005448 | 12.351 |
| w9 | 28 | -0.180846 | -47.854 |
| w10 | 12 | -0.02892 | -1.435 |
| w11 | 13 | 0.058435 | 13.789 |
| w12 | 26 | -0.169322 | -28.828 |
| w13 | 5 | 0.007783 | -2.735 |
| w14 | 3 | -0.063402 | -2.163 |
| w15 | 2 | -0.056667 | -3.756 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.0397 | 0.507 |
| w18 | 13 | 0.005345 | 0.961 |
| w19 | 21 | 0.100191 | 50.727 |
| w20 | 13 | 0.101064 | 6.624 |
| w21 | 11 | 0.108652 | 6.836 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.113858 | -11.687 |
| w24 | 1 | 0.069869 | 0.861 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | 0.059373 | 2.645 |
| w27 | 5 | -0.070331 | -9.798 |
| w28 | 21 | -0.129756 | -14.49 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.023291 | -1.896 |
| w31 | 19 | -0.192737 | -24.193 |
| w32 | 13 | -0.19762 | -60.834 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 9 | -0.100545 | 2.581 |
| w3 | 16 | 0.037619 | -15.333 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 4 | -0.078467 | -4.203 |
| w7 | 20 | 0.214554 | 53.708 |
| w8 | 28 | 0.127878 | 30.872 |
| w9 | 27 | 0.036045 | 32.974 |
| w10 | 0 | 0.059883 | 0.0 |
| w11 | 10 | 0.069369 | -9.525 |
| w12 | 21 | -0.004431 | 11.652 |
| w13 | 6 | 0.080826 | 10.096 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | -0.044343 | -11.515 |
| w16 | 0 | None | 0.0 |
| w17 | 13 | -0.123348 | -16.772 |
| w18 | 2 | -0.033561 | -3.21 |
| w19 | 20 | 0.225508 | 60.506 |
| w20 | 13 | -0.009206 | -21.03 |
| w21 | 14 | 0.091535 | 22.722 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.140018 | 1.477 |
| w24 | 1 | 0.03132 | -0.298 |
| w25 | 1 | None | -0.057 |
| w26 | 7 | 0.150914 | 6.942 |
| w27 | 10 | 0.022482 | -9.583 |
| w28 | 27 | 0.023451 | -1.458 |
| w29 | 0 | None | 0.0 |
| w30 | 28 | 0.088431 | 12.428 |
| w31 | 7 | -0.071419 | -26.183 |
| w32 | 2 | 0.116367 | 14.305 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 14 | -0.02934 | 1.999 |
| w12 | 19 | -0.028004 | 3.022 |
| w13 | 6 | 0.068278 | -2.228 |
| w14 | 0 | None | 0.0 |
| w15 | 8 | 0.015105 | -10.84 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.000438 | -7.617 |
| w18 | 17 | -0.033457 | -27.593 |
| w19 | 32 | -0.003977 | 2.766 |
| w20 | 13 | 0.049452 | 12.449 |
| w21 | 16 | -0.033895 | -0.333 |
| w22 | 4 | -0.07339 | -9.335 |
| w23 | 9 | 0.106237 | 24.569 |
| w24 | 2 | 0.023618 | -1.068 |
| w25 | 3 | 0.034112 | 8.29 |
| w26 | 30 | -0.028359 | -6.816 |
| w27 | 0 | None | 0.0 |
| w28 | 19 | -0.028792 | 1.207 |
| w29 | 3 | -0.06175 | -8.64 |
| w30 | 37 | 0.019162 | -5.077 |
| w31 | 26 | 0.141362 | 32.961 |
| w32 | 9 | -0.16514 | -38.627 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | 0.114119 | 22.964 |
| w14 | 1 | 0.07407 | 9.425 |
| w15 | 8 | 0.101099 | 27.962 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.037312 | 10.466 |
| w18 | 23 | 0.019688 | 13.2 |
| w19 | 17 | -0.031369 | 6.757 |
| w20 | 24 | 0.104402 | 18.359 |
| w21 | 9 | -0.082839 | -4.836 |
| w22 | 3 | -0.038093 | 6.027 |
| w23 | 17 | 0.000527 | 15.011 |
| w24 | 7 | 0.098171 | 16.901 |
| w25 | 4 | -0.09007 | -12.751 |
| w26 | 29 | 0.074955 | 14.621 |
| w27 | 4 | -0.016142 | -2.527 |
| w28 | 21 | -0.039749 | -7.204 |
| w29 | 4 | -0.192359 | -8.042 |
| w30 | 32 | -0.057792 | 21.325 |
| w31 | 11 | 0.046813 | -19.132 |
| w32 | 9 | -0.034364 | 1.697 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 18 | -0.119487 | -15.39 |
| w16 | 0 | 0.010803 | 0.0 |
| w17 | 19 | 0.023161 | -11.157 |
| w18 | 14 | -0.081526 | -26.965 |
| w19 | 32 | 0.06312 | 35.959 |
| w20 | 26 | -0.092028 | -24.205 |
| w21 | 17 | 0.071854 | -5.274 |
| w22 | 13 | -0.128212 | -0.2 |
| w23 | 21 | 0.04491 | 10.66 |
| w24 | 2 | 0.011464 | -3.045 |
| w25 | 5 | -0.122708 | -15.386 |
| w26 | 31 | 0.100397 | -0.481 |
| w27 | 2 | 0.016155 | -7.002 |
| w28 | 37 | 0.042652 | 10.594 |
| w29 | 8 | 0.065184 | -0.372 |
| w30 | 41 | 0.004354 | -1.171 |
| w31 | 19 | 0.077089 | 17.827 |
| w32 | 9 | 0.036292 | 8.057 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 20 | -0.039337 | -0.748 |
| w18 | 6 | 0.038638 | 15.873 |
| w19 | 20 | 0.110297 | 26.171 |
| w20 | 6 | -0.246167 | -13.73 |
| w21 | 5 | 0.133215 | -13.813 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.045126 | -5.552 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.132802 | -13.582 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.000795 | -1.48 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 21 | -0.018906 | -10.669 |
| w18 | 9 | 0.002182 | -6.443 |
| w19 | 22 | -0.057849 | -3.526 |
| w20 | 22 | 0.070678 | 38.841 |
| w21 | 11 | -0.069735 | -1.841 |
| w22 | 3 | -0.060521 | -3.117 |
| w23 | 22 | -0.085993 | -16.517 |
| w24 | 11 | 0.017225 | 14.343 |
| w25 | 2 | -0.046448 | -6.322 |
| w26 | 18 | -0.075072 | -22.435 |
| w27 | 4 | -0.050646 | -0.477 |
| w28 | 17 | 0.072592 | 15.611 |
| w29 | 11 | 0.020152 | 13.214 |
| w30 | 22 | -0.004823 | -1.928 |
| w31 | 17 | -0.019373 | 4.608 |
| w32 | 22 | -0.035357 | -33.099 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 25 | -0.01573 | -5.192 |
| w22 | 4 | -0.103103 | -4.694 |
| w23 | 22 | 0.077424 | 10.05 |
| w24 | 5 | 0.064302 | -0.272 |
| w25 | 5 | -0.00943 | -1.391 |
| w26 | 29 | -0.007436 | -8.083 |
| w27 | 0 | None | 0.0 |
| w28 | 35 | 0.046074 | 37.2 |
| w29 | 3 | -0.079136 | -8.428 |
| w30 | 30 | 0.087752 | 9.616 |
| w31 | 15 | -0.161015 | -16.4 |
| w32 | 3 | -0.144071 | -33.966 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.131559 | -7.054 |
| w23 | 20 | 0.043329 | 16.066 |
| w24 | 7 | -0.037097 | -22.826 |
| w25 | 0 | None | 0.0 |
| w26 | 15 | -0.056557 | -6.052 |
| w27 | 5 | 0.023534 | 2.814 |
| w28 | 34 | 0.157557 | 32.353 |
| w29 | 6 | -0.147723 | -7.422 |
| w30 | 23 | 0.01745 | 10.898 |
| w31 | 20 | 0.019394 | -3.155 |
| w32 | 12 | 0.067514 | -1.722 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 4 | -0.005465 | -10.685 |
| w26 | 25 | 0.183217 | 67.931 |
| w27 | 0 | None | 0.0 |
| w28 | 23 | 0.001622 | -9.216 |
| w29 | 2 | -0.146627 | -14.641 |
| w30 | 23 | 0.053956 | -15.779 |
| w31 | 25 | -0.110353 | -26.974 |
| w32 | 7 | 0.005838 | -0.876 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 3 | 0.011094 | -3.191 |
| w6 | 6 | 0.097742 | 23.228 |
| w7 | 9 | 0.137559 | 32.05 |
| w8 | 19 | 0.015362 | -15.842 |
| w9 | 23 | -0.067667 | -33.191 |
| w10 | 8 | -0.085305 | -2.489 |
| w11 | 6 | 0.085869 | 19.887 |
| w12 | 22 | -0.14051 | -28.53 |
| w13 | 8 | 0.04993 | 26.099 |
| w14 | 0 | None | 0.0 |
| w15 | 12 | 0.155696 | 19.732 |
| w16 | 0 | None | 0.0 |
| w17 | 27 | 0.022098 | 13.441 |
| w18 | 1 | None | -0.012 |
| w19 | 23 | 0.005168 | -6.686 |
| w20 | 15 | 0.031466 | 4.172 |
| w21 | 10 | 0.051811 | 4.029 |
| w22 | 6 | -0.023879 | -7.883 |
| w23 | 14 | 0.075684 | 11.659 |
| w24 | 2 | -0.024454 | -3.925 |
| w25 | 18 | -0.039447 | -18.15 |
| w26 | 12 | 0.027224 | 18.351 |
| w27 | 2 | 0.000535 | -9.315 |
| w28 | 21 | 0.088027 | 13.763 |
| w29 | 9 | 0.057012 | 4.544 |
| w30 | 0 | None | 0.0 |
| w31 | 19 | -0.009745 | -2.843 |
| w32 | 4 | -0.058591 | -7.772 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 3 | -0.120044 | -13.216 |
| w7 | 25 | 0.135829 | 29.224 |
| w8 | 30 | 0.170566 | 79.157 |
| w9 | 11 | 0.074811 | -2.086 |
| w10 | 6 | 0.028541 | 0.608 |
| w11 | 7 | 0.105004 | 13.462 |
| w12 | 29 | -0.182965 | -21.858 |
| w13 | 8 | 0.165199 | 65.9 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.093105 | 7.363 |
| w18 | 8 | 0.052591 | 3.269 |
| w19 | 15 | -0.169211 | -17.85 |
| w20 | 19 | 0.16946 | 38.282 |
| w21 | 8 | -0.035236 | -16.507 |
| w22 | 2 | 0.277444 | 3.397 |
| w23 | 6 | -0.128331 | -11.554 |
| w24 | 3 | 0.044827 | 1.682 |
| w25 | 7 | 0.129391 | 24.561 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.152256 | 10.017 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.061633 | -0.591 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | 0.093662 | 8.395 |
| w32 | 9 | 0.019691 | 29.36 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 19 | 0.018768 | -6.313 |
| w18 | 0 | None | 0.0 |
| w19 | 26 | -0.058945 | 1.067 |
| w20 | 15 | -0.024514 | -17.27 |
| w21 | 20 | 0.022137 | 8.6 |
| w22 | 5 | -0.016943 | -2.202 |
| w23 | 25 | 0.114545 | -3.74 |
| w24 | 12 | 0.018945 | -4.465 |
| w25 | 13 | 0.048348 | -6.519 |
| w26 | 18 | 0.043856 | 1.13 |
| w27 | 8 | 0.019622 | -9.468 |
| w28 | 22 | 0.094291 | 17.879 |
| w29 | 6 | 0.024334 | 1.832 |
| w30 | 32 | -0.010106 | -13.151 |
| w31 | 23 | 0.044648 | 1.807 |
| w32 | 7 | 0.151679 | 52.199 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 21 | -0.056554 | -19.969 |
| w19 | 20 | -0.062628 | -12.181 |
| w20 | 23 | -0.041402 | 1.264 |
| w21 | 16 | -0.063268 | -10.308 |
| w22 | 5 | -0.122188 | -4.808 |
| w23 | 18 | 0.080227 | 14.706 |
| w24 | 2 | 0.017254 | -1.183 |
| w25 | 6 | -0.042104 | -2.698 |
| w26 | 8 | -0.018495 | 7.079 |
| w27 | 0 | None | 0.0 |
| w28 | 28 | -0.01875 | -8.53 |
| w29 | 0 | None | 0.0 |
| w30 | 27 | -0.04353 | -11.094 |
| w31 | 29 | -0.01368 | 16.201 |
| w32 | 9 | 0.058914 | 12.185 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 21 | 0.132815 | 41.626 |
| w21 | 5 | 0.115638 | 16.205 |
| w22 | 3 | -0.002153 | -5.054 |
| w23 | 8 | -0.144259 | -10.96 |
| w24 | 4 | 0.076666 | -1.582 |
| w25 | 1 | 0.01877 | 7.425 |
| w26 | 26 | -0.013676 | -13.149 |
| w27 | 7 | 0.051288 | -1.996 |
| w28 | 30 | 0.04114 | -5.106 |
| w29 | 0 | None | 0.0 |
| w30 | 41 | 0.05741 | -15.435 |
| w31 | 26 | -0.089872 | -27.68 |
| w32 | 4 | 0.032459 | -0.134 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | 0.054431 | -3.107 |
| w23 | 16 | -0.010916 | 3.963 |
| w24 | 6 | 0.007061 | 4.853 |
| w25 | 11 | -0.032808 | -9.686 |
| w26 | 20 | -0.008127 | 10.92 |
| w27 | 3 | 0.034043 | -1.185 |
| w28 | 24 | 0.034248 | -5.586 |
| w29 | 5 | 0.061829 | 3.419 |
| w30 | 34 | 0.002418 | -0.578 |
| w31 | 16 | 0.060324 | 13.018 |
| w32 | 5 | 0.031684 | 4.901 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 21 | -0.073347 | -17.972 |
| w29 | 8 | -0.120962 | -7.335 |
| w30 | 35 | 0.063728 | 66.966 |
| w31 | 11 | -0.055397 | -19.936 |
| w32 | 4 | 0.002237 | 7.179 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 33 | -0.114098 | -8.146 |
| w18 | 28 | 0.006214 | 1.835 |
| w19 | 32 | -0.04302 | -3.029 |
| w20 | 28 | -0.070555 | -21.369 |
| w21 | 15 | 0.083201 | 5.284 |
| w22 | 4 | -0.028295 | -3.38 |
| w23 | 17 | 0.04382 | 16.565 |
| w24 | 7 | 0.058721 | 10.376 |
| w25 | 1 | 0.038791 | 5.283 |
| w26 | 25 | -0.13162 | -31.062 |
| w27 | 1 | 0.077593 | 2.817 |
| w28 | 22 | 0.032033 | 20.575 |
| w29 | 8 | 0.152833 | 14.918 |
| w30 | 21 | -0.047617 | 95.932 |
| w31 | 19 | -0.066577 | -9.148 |
| w32 | 11 | -0.068562 | -20.891 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | -0.065163 | -9.714 |
| w19 | 30 | 0.094694 | 25.332 |
| w20 | 19 | 0.194696 | 41.956 |
| w21 | 17 | 0.014724 | 1.973 |
| w22 | 4 | -0.041025 | -3.975 |
| w23 | 27 | 0.069098 | 4.392 |
| w24 | 7 | -0.011191 | -13.338 |
| w25 | 3 | -0.013502 | 4.425 |
| w26 | 27 | 0.044814 | -0.421 |
| w27 | 1 | 0.009155 | -0.782 |
| w28 | 36 | 0.053857 | 34.299 |
| w29 | 6 | -0.122482 | -6.51 |
| w30 | 38 | 0.016884 | -33.907 |
| w31 | 23 | 0.1338 | 21.756 |
| w32 | 18 | 0.003498 | 1.055 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 35 | -0.032361 | -20.383 |
| w29 | 10 | 0.061498 | 3.976 |
| w30 | 15 | 0.087178 | 34.426 |
| w31 | 16 | -0.06933 | -22.743 |
| w32 | 21 | -0.079061 | -7.892 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 8 | 0.037938 | 1.596 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.05227 | -9.617 |
| w18 | 6 | -0.003553 | -0.492 |
| w19 | 14 | 0.059128 | 13.733 |
| w20 | 25 | 0.018382 | -9.096 |
| w21 | 10 | 0.004809 | -3.753 |
| w22 | 10 | -0.162289 | -16.291 |
| w23 | 3 | -0.055481 | -6.059 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | 0.018188 | 17.343 |
| w27 | 2 | -0.048938 | 0.244 |
| w28 | 32 | 0.006209 | 12.514 |
| w29 | 4 | -0.083813 | -1.694 |
| w30 | 19 | -0.01092 | 16.132 |
| w31 | 16 | -0.040868 | -18.762 |
| w32 | 20 | 0.143273 | 21.639 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 8 | 0.033295 | -13.88 |
| w26 | 9 | -0.108787 | -20.976 |
| w27 | 6 | 0.007841 | -2.684 |
| w28 | 35 | 0.08905 | 29.672 |
| w29 | 4 | 0.028974 | 1.256 |
| w30 | 33 | 0.205489 | 20.006 |
| w31 | 14 | -0.075705 | -5.912 |
| w32 | 11 | 0.048085 | -17.59 |

