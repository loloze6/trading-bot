# Backtest of 074-01.b1.d3_agitated-falling-run-break-fade_1d

- Plan: `../../../../../03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d3_agitated-falling-run-break-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 1 | -0.006765 | -0.138 |
| w2 | 2 | 0.05671 | 1.122 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.157398 | 9.972 |
| w8 | 0 | None | 0.0 |
| w9 | 5 | 0.041795 | 5.447 |
| w10 | 1 | 0.184781 | 0.257 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.050425 | -2.749 |
| w13 | 4 | -0.056963 | -1.712 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.193958 | 13.379 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.129417 | 7.577 |
| w20 | 6 | 0.096467 | 10.42 |
| w21 | 7 | -0.023993 | -1.689 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.048728 | -2.415 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.046079 | 2.154 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.003261 | -1.001 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.005852 | 0.351 |
| w31 | 11 | 0.03563 | 5.697 |
| w32 | 5 | 0.000359 | -0.804 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | 0.013205 | 0.353 |
| w8 | 0 | None | 0.0 |
| w9 | 8 | 0.113404 | 9.207 |
| w10 | 1 | 0.122608 | 2.499 |
| w11 | 2 | -0.060661 | -2.637 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.126021 | 4.943 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | -0.001129 | -0.152 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.011937 | 3.856 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.059777 | -2.753 |
| w24 | 1 | -0.135216 | -3.605 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.144271 | 10.771 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.04485 | 3.122 |
| w29 | 1 | 0.031273 | 0.168 |
| w30 | 10 | -0.066917 | -5.265 |
| w31 | 5 | -0.038299 | -1.664 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | 0.086999 | 0.0 |
| w13 | 5 | 0.106409 | 4.872 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 1 | -0.029333 | -0.472 |
| w17 | 5 | 0.055433 | 2.207 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.0449 | 0.31 |
| w21 | 0 | 0.00473 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.013003 | -0.804 |
| w25 | 2 | 0.000438 | -0.562 |
| w26 | 1 | 0.105114 | 1.441 |
| w27 | 1 | 0.112248 | 5.774 |
| w28 | 4 | 0.075744 | 2.995 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.003118 | 0.341 |
| w31 | 5 | 0.040811 | 1.632 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 3 | 0.079383 | 2.664 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.018751 | 0.412 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.1452 | 16.363 |
| w21 | 4 | -0.036695 | -2.304 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.068703 | 0.814 |
| w24 | 5 | 0.061474 | 0.928 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.060902 | 4.281 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.104285 | -5.464 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.087131 | 3.793 |
| w31 | 3 | 0.067456 | 2.276 |
| w32 | 5 | 0.257471 | 20.872 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 14 | 0.15625 | 25.324 |
| w10 | 3 | 0.150911 | 3.456 |
| w11 | 1 | -0.018847 | -0.488 |
| w12 | 2 | 0.068615 | 2.992 |
| w13 | 4 | -0.059701 | -2.109 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | -0.029217 | -0.498 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.030545 | 0.912 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.101709 | -5.443 |
| w20 | 8 | 0.028974 | 3.227 |
| w21 | 6 | -0.039793 | -2.072 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.049243 | 5.435 |
| w27 | 3 | -0.005199 | -1.022 |
| w28 | 11 | 0.253045 | 27.466 |
| w29 | 1 | 0.023113 | 0.02 |
| w30 | 4 | -0.017591 | -0.552 |
| w31 | 7 | 0.023613 | 2.834 |
| w32 | 2 | -0.008289 | -0.837 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.065391 | 1.714 |
| w19 | 2 | 0.104109 | 3.926 |
| w20 | 6 | 0.015876 | 3.128 |
| w21 | 6 | 0.006419 | 0.543 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.053149 | 1.547 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.025074 | 1.183 |
| w26 | 9 | 0.133852 | 11.752 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | -0.116541 | -24.403 |
| w29 | 1 | 0.028957 | 0.255 |
| w30 | 7 | -0.049804 | -2.353 |
| w31 | 5 | 0.044308 | 1.861 |
| w32 | 5 | -0.003812 | -1.32 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 1 | -0.080928 | -3.564 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | -0.029051 | -2.31 |
| w21 | 6 | -0.002318 | -0.914 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.070782 | 2.624 |
| w26 | 11 | -0.037508 | -3.844 |
| w27 | 4 | -0.070563 | -7.489 |
| w28 | 11 | -0.026939 | -3.994 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.135123 | -9.877 |
| w31 | 1 | -0.006395 | -0.346 |
| w32 | 1 | -0.040345 | -1.642 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.196462 | 12.344 |
| w21 | 4 | 0.048615 | 2.258 |
| w22 | 3 | 0.040131 | 0.481 |
| w23 | 3 | 0.090621 | 4.361 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.190763 | 15.14 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.028056 | -3.831 |
| w29 | 1 | 0.002482 | -0.223 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | 0.042143 | 1.193 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | 0.01217 | 0.3 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.027886 | 0.409 |
| w26 | 1 | -0.07441 | -2.125 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.028252 | -2.97 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.054185 | 2.245 |
| w26 | 13 | -0.187923 | -18.149 |
| w27 | 1 | 0.070413 | 1.328 |
| w28 | 11 | 0.084772 | 6.933 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.057626 | -4.979 |
| w31 | 12 | -0.119934 | -9.863 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 12 | 0.054819 | 3.789 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.098437 | 11.661 |
| w29 | 1 | 0.040983 | 0.363 |
| w30 | 4 | -0.015692 | -0.403 |
| w31 | 5 | -0.034577 | -1.922 |
| w32 | 2 | 0.076816 | 3.411 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | 0.126555 | 4.981 |
| w28 | 9 | 0.023434 | 3.098 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | -0.134158 | -15.268 |
| w31 | 7 | -0.044807 | -2.587 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 11 | -0.05866 | -3.074 |
| w31 | 5 | -0.006509 | -0.04 |
| w32 | 1 | -0.128866 | -4.686 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | 0.145 | 0.209 |
| w11 | 3 | 0.071732 | 2.166 |
| w12 | 8 | 0.104377 | 7.496 |
| w13 | 6 | 0.112761 | 5.158 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.051212 | 1.114 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | 0.15358 | 5.835 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | 0.335737 | 27.048 |
| w21 | 4 | -0.112621 | -4.907 |
| w22 | 2 | 0.014916 | 0.104 |
| w23 | 1 | -0.370947 | -5.237 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | -0.1081 | -10.304 |
| w26 | 5 | 0.074305 | 4.576 |
| w27 | 1 | 0.02023 | 0.14 |
| w28 | 8 | 0.029037 | 2.204 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | -0.159442 | -15.324 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 2 | 0.037852 | 0.421 |
| w12 | 1 | 0.09161 | 3.409 |
| w13 | 4 | 0.035334 | 0.759 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | -0.050501 | -2.246 |
| w18 | 0 | None | 0.0 |
| w19 | 5 | 0.109755 | 6.717 |
| w20 | 6 | -0.037427 | -4.361 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | -0.082713 | -1.74 |
| w25 | 7 | -0.009981 | -0.312 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.327986 | -22.027 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.040297 | 0.495 |
| w32 | 5 | 0.069429 | 0.962 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.044648 | -0.473 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.044856 | 1.391 |
| w26 | 11 | 0.11651 | 15.475 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.001295 | -1.527 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.115966 | -7.387 |
| w31 | 3 | -0.192506 | -4.764 |
| w32 | 3 | 0.024716 | 0.031 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.002464 | -0.413 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.098491 | 8.516 |
| w29 | 1 | -0.006165 | -0.212 |
| w30 | 8 | -0.027064 | -1.051 |
| w31 | 6 | -0.074517 | -4.577 |
| w32 | 2 | -0.053327 | -1.836 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 2 | 0.10341 | 4.344 |
| w26 | 8 | 0.117355 | 9.072 |
| w27 | 1 | 0.134121 | 4.921 |
| w28 | 12 | -0.034811 | -4.462 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.020754 | 0.043 |
| w31 | 3 | 0.039068 | 1.379 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | 0.111624 | 1.441 |
| w28 | 6 | 0.072115 | 5.045 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.095057 | -5.223 |
| w31 | 4 | -0.02057 | -1.329 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | -0.049497 | -0.497 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.038111 | 0.665 |
| w26 | 6 | 0.186942 | 13.559 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | -0.058771 | -4.444 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.194157 | -26.33 |
| w31 | 9 | 0.076031 | 3.846 |
| w32 | 5 | 0.037042 | 1.206 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.098559 | 8.531 |
| w27 | 1 | 0.12984 | 1.935 |
| w28 | 7 | -0.045911 | -4.079 |
| w29 | 0 | None | 0.0 |
| w30 | 11 | -0.103615 | -8.263 |
| w31 | 5 | 0.036865 | 1.039 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | -0.01149 | -0.09 |
| w21 | 1 | 0.006136 | 0.031 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.106001 | -10.994 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.016682 | 3.984 |
| w29 | 1 | -0.004611 | -0.191 |
| w30 | 4 | -0.031161 | -1.113 |
| w31 | 5 | 0.029757 | 1.03 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 6 | -0.169286 | -10.725 |
| w31 | 3 | 0.022438 | 0.529 |
| w32 | 0 | None | 0.0 |

