# Backtest of 077-03.g1.b1.d1_choppy-agitated-two-sided-close-fade_1d

- Plan: `../../../../../03_test_plan/night9_fallcalmwide_run/plans/077-03.g1.b1.d1_choppy-agitated-two-sided-close-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | 0.033372 | 1.023 |
| w2 | 7 | 0.023266 | 0.448 |
| w3 | 0 | None | 0.0 |
| w4 | 4 | 0.119837 | 9.965 |
| w5 | 4 | -0.053024 | -0.274 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | 0.107932 | 10.32 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 4 | -0.001059 | 0.343 |
| w12 | 7 | 0.082029 | 5.439 |
| w13 | 8 | 0.335382 | 50.637 |
| w14 | 5 | -0.0442 | -0.617 |
| w15 | 10 | 0.089876 | 4.484 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.262216 | 18.604 |
| w18 | 6 | -0.15366 | -11.135 |
| w19 | 14 | 0.029742 | 1.806 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | 0.119699 | 7.336 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | 0.036715 | -0.565 |
| w26 | 56 | 0.040628 | 5.679 |
| w27 | 18 | -0.024698 | -5.087 |
| w28 | 7 | 0.169954 | 13.498 |
| w29 | 4 | -0.027163 | -0.446 |
| w30 | 24 | -0.019138 | -6.73 |
| w31 | 13 | 0.159631 | 25.542 |
| w32 | 2 | 0.130708 | 7.634 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | 0.203273 | 0.0 |
| w3 | 2 | 0.070911 | 0.882 |
| w4 | 34 | -0.029365 | -14.27 |
| w5 | 0 | None | 0.0 |
| w6 | 5 | -0.017121 | -0.4 |
| w7 | 2 | -0.122283 | -2.217 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.032219 | -0.74 |
| w11 | 4 | -0.107483 | -6.39 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.060884 | 0.547 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.026672 | 1.668 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.175523 | 12.417 |
| w18 | 10 | -0.011808 | -1.217 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | 0.006234 | -0.373 |
| w22 | 19 | -0.083119 | -11.232 |
| w23 | 19 | -0.012921 | -3.574 |
| w24 | 0 | None | 0.0 |
| w25 | 22 | -0.022726 | -5.896 |
| w26 | 11 | 0.031673 | -0.045 |
| w27 | 13 | 0.004706 | -1.167 |
| w28 | 17 | -0.051943 | -7.762 |
| w29 | 5 | -0.026196 | -1.558 |
| w30 | 2 | -0.017183 | -0.322 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 5 | 0.063108 | 3.179 |
| w13 | 18 | 0.051516 | 4.593 |
| w14 | 0 | None | 0.0 |
| w15 | 10 | 0.104209 | 9.518 |
| w16 | 4 | -0.017442 | -0.119 |
| w17 | 0 | 0.054391 | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | 0.011747 | 0.793 |
| w21 | 0 | 0.475664 | 0.0 |
| w22 | 0 | 0.136197 | 0.0 |
| w23 | 13 | -0.011983 | -2.802 |
| w24 | 4 | 0.000263 | -0.301 |
| w25 | 19 | 0.145759 | 18.899 |
| w26 | 10 | -0.334257 | -29.281 |
| w27 | 17 | -0.005624 | -2.998 |
| w28 | 22 | -0.028969 | -5.556 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.120621 | -4.245 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | 0.208096 | 18.745 |
| w14 | 0 | None | 0.0 |
| w15 | 13 | 0.127123 | 11.662 |
| w16 | 3 | -0.014451 | -0.852 |
| w17 | 3 | 0.01169 | 0.197 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.08635 | 2.914 |
| w20 | 12 | -0.056049 | -8.429 |
| w21 | 22 | -0.005346 | -4.064 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.013204 | -2.283 |
| w24 | 22 | -0.011502 | -6.836 |
| w25 | 27 | -0.023053 | -9.013 |
| w26 | 10 | -0.063477 | -5.091 |
| w27 | 2 | 0.09496 | 1.681 |
| w28 | 6 | -0.123653 | -9.469 |
| w29 | 2 | 0.096058 | 1.434 |
| w30 | 27 | 0.084336 | 4.77 |
| w31 | 8 | 0.018476 | -1.256 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 1 | 0.024651 | 0.171 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.084201 | 2.838 |
| w11 | 3 | -0.125431 | -6.502 |
| w12 | 6 | 0.04094 | 1.93 |
| w13 | 5 | 0.121378 | 6.441 |
| w14 | 3 | -0.003967 | -0.314 |
| w15 | 5 | 0.150836 | 4.851 |
| w16 | 0 | None | 0.0 |
| w17 | 7 | 0.181662 | 5.171 |
| w18 | 5 | 0.061298 | 3.755 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | -0.021538 | -1.057 |
| w21 | 16 | 0.034932 | 1.909 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 21 | -0.026589 | -3.043 |
| w26 | 19 | 0.039594 | 6.575 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | 0.096557 | 11.115 |
| w29 | 1 | -0.120412 | -5.155 |
| w30 | 9 | -0.051748 | -5.682 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 12 | -0.032165 | -2.11 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.046235 | 0.79 |
| w20 | 3 | 0.122 | 9.206 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.031527 | 0.341 |
| w23 | 3 | 0.204963 | 7.181 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.011667 | -1.118 |
| w26 | 18 | -0.079149 | -10.756 |
| w27 | 2 | 0.039118 | 2.961 |
| w28 | 14 | 0.048359 | 4.216 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 7 | 0.255511 | 9.306 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 25 | -0.102183 | -14.296 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.008533 | -2.067 |
| w28 | 18 | -0.021472 | -6.082 |
| w29 | 6 | 0.054695 | 2.446 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | -0.179562 | -13.709 |
| w32 | 15 | 0.097249 | 4.573 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.175746 | -8.683 |
| w21 | 7 | -0.174599 | -17.42 |
| w22 | 5 | 0.062711 | 2.425 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 16 | -0.064389 | -8.576 |
| w26 | 5 | -0.11134 | -7.628 |
| w27 | 3 | 0.065076 | 6.341 |
| w28 | 3 | 0.009183 | 0.066 |
| w29 | 7 | -0.055237 | -4.797 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | 0.031733 | 0.236 |
| w22 | 26 | 0.161967 | 9.869 |
| w23 | 13 | -0.155571 | -12.385 |
| w24 | 0 | None | 0.0 |
| w25 | 25 | 0.014994 | -3.062 |
| w26 | 15 | 0.029481 | -0.096 |
| w27 | 1 | -0.011003 | -0.419 |
| w28 | 37 | -0.040006 | -11.665 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.143381 | 6.622 |
| w31 | 10 | 0.022464 | -1.791 |
| w32 | 19 | 0.041844 | -1.988 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.0758 | -4.159 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.026727 | -1.818 |
| w25 | 9 | -0.1315 | -9.58 |
| w26 | 15 | 0.077566 | 6.773 |
| w27 | 1 | 0.127731 | 8.066 |
| w28 | 4 | 0.111298 | 3.957 |
| w29 | 24 | 0.009822 | -2.87 |
| w30 | 3 | 0.009463 | 0.199 |
| w31 | 1 | 0.138108 | 4.752 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 7 | -0.192106 | -9.191 |
| w27 | 1 | 0.087481 | 0.856 |
| w28 | 5 | 0.031039 | 1.198 |
| w29 | 2 | 0.021745 | 0.733 |
| w30 | 4 | -0.027467 | -1.209 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 3 | 0.029676 | 1.685 |
| w28 | 3 | 0.115533 | 6.804 |
| w29 | 19 | -0.108628 | -11.114 |
| w30 | 10 | -0.098156 | -8.08 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.082072 | 3.984 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 12 | 0.061548 | 4.338 |
| w12 | 1 | 0.264663 | 12.386 |
| w13 | 5 | -0.121852 | -15.914 |
| w14 | 1 | 0.084245 | 0.425 |
| w15 | 25 | 0.085648 | 10.819 |
| w16 | 4 | 0.078711 | 6.813 |
| w17 | 5 | 0.207256 | 11.918 |
| w18 | 18 | 0.006224 | -0.23 |
| w19 | 10 | 0.113701 | 7.474 |
| w20 | 3 | 0.093216 | 4.531 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 10 | 0.092293 | 5.69 |
| w24 | 4 | 0.102207 | 5.365 |
| w25 | 15 | 0.150247 | 17.861 |
| w26 | 12 | -0.079553 | -8.931 |
| w27 | 6 | -0.04386 | -4.241 |
| w28 | 20 | 0.01154 | -1.762 |
| w29 | 3 | 0.054554 | 1.158 |
| w30 | 2 | 0.006125 | -1.637 |
| w31 | 6 | 0.008388 | -0.197 |
| w32 | 4 | 0.021076 | 0.427 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 15 | 0.269807 | 27.592 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.015576 | -4.079 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 7 | 0.077024 | 5.05 |
| w17 | 9 | 0.037434 | 0.917 |
| w18 | 11 | 0.149681 | 8.488 |
| w19 | 17 | 0.081188 | 5.473 |
| w20 | 12 | -0.015376 | -4.042 |
| w21 | 21 | 0.068197 | 2.574 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.12658 | 4.505 |
| w25 | 49 | 0.169977 | 77.138 |
| w26 | 21 | 0.095306 | 4.998 |
| w27 | 22 | 0.107973 | 16.314 |
| w28 | 20 | 0.031601 | 3.397 |
| w29 | 2 | 0.165772 | 4.2 |
| w30 | 8 | 0.023452 | 1.423 |
| w31 | 3 | -0.104164 | -4.921 |
| w32 | 12 | -0.183596 | -15.19 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.04022 | 0.0 |
| w24 | 5 | 0.249931 | 12.216 |
| w25 | 11 | -0.057243 | -7.254 |
| w26 | 15 | -0.010816 | -2.787 |
| w27 | 6 | 0.016136 | 0.108 |
| w28 | 6 | -0.089751 | -8.229 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.031831 | -2.575 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 11 | 0.197335 | 14.355 |
| w24 | 1 | 0.010692 | 0.512 |
| w25 | 23 | 0.077683 | 5.3 |
| w26 | 25 | -0.028432 | -8.155 |
| w27 | 7 | -0.122883 | -12.76 |
| w28 | 4 | 0.038289 | 1.227 |
| w29 | 0 | 0.023371 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | -0.079094 | -9.734 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 14 | 0.02865 | 0.11 |
| w26 | 19 | -0.086467 | -13.618 |
| w27 | 10 | 0.13966 | 10.731 |
| w28 | 3 | -0.121117 | -6.582 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.091864 | 0.856 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 4 | -0.068193 | -3.102 |
| w28 | 7 | 0.056695 | 2.466 |
| w29 | 0 | 0.221913 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.045749 | 1.622 |
| w32 | 1 | 0.114698 | 4.775 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 13 | -0.03851 | -15.431 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | 0.086685 | 2.849 |
| w26 | 3 | -0.109763 | -3.049 |
| w27 | 3 | 0.095047 | 5.41 |
| w28 | 2 | 0.084424 | 3.099 |
| w29 | 7 | 0.146954 | 7.8 |
| w30 | 5 | -0.036858 | -2.088 |
| w31 | 3 | 0.009137 | -0.003 |
| w32 | 11 | 0.042811 | 0.949 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 22 | -0.074508 | -8.092 |
| w26 | 6 | 0.042982 | 0.404 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.015989 | -2.181 |
| w29 | 6 | 0.032856 | 0.945 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.037331 | 0.809 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.032698 | 1.455 |
| w21 | 2 | -0.021741 | -0.077 |
| w22 | 17 | -0.158193 | -12.554 |
| w23 | 3 | 0.057238 | 2.828 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | -0.004182 | -0.548 |
| w26 | 15 | 0.077039 | 9.001 |
| w27 | 4 | -0.076813 | -5.871 |
| w28 | 7 | -0.097881 | -11.236 |
| w29 | 2 | 0.033937 | 2.564 |
| w30 | 4 | 0.063482 | 1.988 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 23 | -0.081543 | -6.95 |
| w32 | 0 | None | 0.0 |

