# Backtest of 040-02_agitated-fall-vs-swing-rebound_1d

- Plan: `../../../../../03_test_plan/night7_steadydecline_run/plans/040-02_agitated-fall-vs-swing-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | 0.230289 | 14.275 |
| w2 | 34 | 0.051151 | 3.412 |
| w3 | 2 | 0.036305 | 1.881 |
| w4 | 24 | -0.102561 | -21.354 |
| w5 | 42 | 0.020129 | 21.909 |
| w6 | 28 | -0.058945 | 1.762 |
| w7 | 39 | 0.008034 | -1.313 |
| w8 | 0 | None | 0.0 |
| w9 | 21 | 0.198737 | 18.747 |
| w10 | 11 | 0.036591 | 2.607 |
| w11 | 42 | -0.081183 | -3.382 |
| w12 | 15 | -0.037815 | -5.833 |
| w13 | 17 | 0.239967 | 18.512 |
| w14 | 16 | 0.025357 | 7.579 |
| w15 | 19 | 0.031109 | 10.238 |
| w16 | 35 | 0.051572 | 13.4 |
| w17 | 41 | 0.206714 | 29.071 |
| w18 | 13 | 0.050703 | 3.356 |
| w19 | 13 | -0.048595 | -5.277 |
| w20 | 26 | 0.079647 | -0.518 |
| w21 | 22 | 0.23135 | 17.042 |
| w22 | 9 | 0.102907 | 6.128 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | 0.258567 | 40.29 |
| w25 | 38 | 0.145741 | 26.805 |
| w26 | 40 | 0.061095 | 1.273 |
| w27 | 18 | 0.034714 | 6.707 |
| w28 | 26 | 0.193686 | 18.961 |
| w29 | 2 | -0.036945 | -0.459 |
| w30 | 33 | 0.004491 | -8.789 |
| w31 | 36 | -0.018689 | -20.568 |
| w32 | 20 | -0.02604 | -3.942 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | -0.074622 | 0.0 |
| w3 | 5 | -0.086948 | -2.234 |
| w4 | 30 | -0.029831 | 1.946 |
| w5 | 46 | -0.012925 | 9.099 |
| w6 | 26 | 0.022657 | 5.414 |
| w7 | 23 | -0.0364 | -0.732 |
| w8 | 0 | None | 0.0 |
| w9 | 28 | 0.173478 | 13.394 |
| w10 | 41 | 0.034598 | 10.464 |
| w11 | 26 | 0.156034 | 15.466 |
| w12 | 0 | None | 0.0 |
| w13 | 23 | 0.042123 | -6.557 |
| w14 | 10 | 0.031978 | 2.579 |
| w15 | 25 | 0.008299 | 3.202 |
| w16 | 43 | -0.096063 | -6.655 |
| w17 | 32 | 0.16919 | 17.808 |
| w18 | 22 | -0.047931 | -8.368 |
| w19 | 0 | None | 0.0 |
| w20 | 29 | 0.073297 | 2.498 |
| w21 | 17 | 0.168445 | 17.776 |
| w22 | 9 | 0.136672 | 8.058 |
| w23 | 22 | 0.029664 | -0.698 |
| w24 | 1 | 0.066606 | 2.334 |
| w25 | 33 | 0.128138 | 23.673 |
| w26 | 24 | 0.120196 | 6.209 |
| w27 | 34 | -0.058465 | -6.282 |
| w28 | 46 | -0.065478 | -11.29 |
| w29 | 11 | 0.066255 | 5.477 |
| w30 | 29 | -0.04347 | -8.121 |
| w31 | 15 | 0.159931 | 6.947 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 12 | 0.079425 | 3.564 |
| w13 | 40 | 0.001988 | -9.876 |
| w14 | 7 | 0.042422 | 3.203 |
| w15 | 29 | 0.031939 | 8.277 |
| w16 | 41 | 0.022774 | 22.412 |
| w17 | 24 | 0.145618 | 10.515 |
| w18 | 2 | -0.032217 | -1.602 |
| w19 | 6 | 0.104497 | 2.739 |
| w21 | 0 | 0.151615 | 0.0 |
| w22 | 0 | 0.09025 | 0.0 |
| w23 | 22 | -0.022014 | 1.136 |
| w24 | 15 | 0.05814 | 8.551 |
| w25 | 35 | -0.015059 | -5.344 |
| w26 | 20 | -0.015569 | -0.405 |
| w27 | 31 | -0.035684 | 11.758 |
| w28 | 45 | 0.04657 | 1.448 |
| w29 | 9 | 0.093409 | 6.354 |
| w30 | 12 | 0.014596 | -2.954 |
| w31 | 16 | 0.37097 | 19.891 |
| w32 | 4 | -0.004111 | -0.257 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 39 | 0.019261 | -1.358 |
| w14 | 3 | 0.02386 | 0.546 |
| w15 | 20 | 0.054535 | 1.441 |
| w16 | 43 | -0.000793 | 10.346 |
| w17 | 28 | 0.24789 | 28.804 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.084195 | 1.881 |
| w20 | 50 | 0.072057 | -8.597 |
| w21 | 18 | 0.326905 | 25.307 |
| w22 | 0 | None | 0.0 |
| w23 | 20 | 0.116516 | 20.102 |
| w24 | 30 | 0.158692 | 20.684 |
| w25 | 39 | 0.021691 | 1.893 |
| w26 | 29 | -0.04465 | -13.698 |
| w27 | 22 | -0.021757 | -3.057 |
| w28 | 21 | -0.092845 | -13.745 |
| w29 | 4 | -0.012823 | -0.166 |
| w30 | 23 | 0.041362 | 0.408 |
| w31 | 13 | 0.2704 | 15.797 |
| w32 | 21 | -0.023419 | -14.041 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 24 | -0.085487 | -9.91 |
| w8 | 0 | None | 0.0 |
| w9 | 39 | 0.192156 | 22.421 |
| w10 | 16 | 0.160164 | 10.202 |
| w11 | 20 | 0.021719 | 2.037 |
| w12 | 12 | 0.046687 | 1.694 |
| w13 | 32 | 0.015077 | -7.408 |
| w14 | 14 | 0.064306 | 8.009 |
| w15 | 21 | -0.01011 | -2.518 |
| w16 | 33 | 0.048575 | 19.525 |
| w17 | 34 | 0.0943 | 18.499 |
| w18 | 9 | 0.05903 | 4.008 |
| w19 | 12 | -0.143697 | -12.161 |
| w20 | 47 | 0.041701 | -7.835 |
| w21 | 23 | 0.302491 | 28.31 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | 0.155592 | 19.096 |
| w25 | 34 | -0.064469 | -9.074 |
| w26 | 40 | 0.120516 | 4.632 |
| w27 | 35 | -0.017425 | 2.067 |
| w28 | 47 | 0.086447 | -1.78 |
| w29 | 17 | 0.134469 | 20.226 |
| w30 | 19 | 0.041599 | -0.693 |
| w31 | 21 | -0.049203 | -12.552 |
| w32 | 10 | -0.008331 | -1.337 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 33 | 0.119652 | 27.578 |
| w17 | 23 | 0.180798 | 27.927 |
| w18 | 10 | 0.023028 | -0.905 |
| w19 | 12 | -0.17745 | -13.357 |
| w20 | 30 | 0.049547 | -1.878 |
| w21 | 10 | 0.272761 | 13.045 |
| w22 | 4 | 0.071545 | 3.965 |
| w23 | 19 | 0.063189 | 2.283 |
| w24 | 15 | 0.142044 | 15.164 |
| w25 | 49 | 0.102337 | 4.035 |
| w26 | 33 | 0.080956 | 2.374 |
| w27 | 18 | -0.034701 | 1.55 |
| w28 | 51 | 0.013825 | -5.394 |
| w29 | 12 | 0.120971 | 9.432 |
| w30 | 23 | -0.009966 | -9.878 |
| w31 | 22 | 0.028129 | -2.113 |
| w32 | 16 | 0.017668 | -2.117 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 21 | 0.13628 | 14.92 |
| w19 | 7 | 0.191553 | 7.379 |
| w20 | 18 | -0.014808 | -4.224 |
| w21 | 23 | 0.217647 | 16.336 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | 0.185504 | 18.595 |
| w25 | 43 | -0.083371 | -19.402 |
| w26 | 42 | -0.000708 | -23.423 |
| w27 | 38 | -0.092671 | -11.73 |
| w28 | 49 | -0.074572 | -19.433 |
| w29 | 3 | -0.001807 | -0.642 |
| w30 | 23 | 0.043964 | -5.641 |
| w31 | 13 | -0.092842 | -6.533 |
| w32 | 15 | -0.045632 | -6.479 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 24 | -0.016358 | -6.752 |
| w21 | 17 | -0.009822 | -8.162 |
| w22 | 26 | -0.12907 | -15.222 |
| w23 | 11 | -0.022794 | -9.02 |
| w24 | 15 | 0.071507 | 8.704 |
| w25 | 43 | -0.051234 | -14.258 |
| w26 | 24 | -0.037238 | -12.055 |
| w27 | 22 | 0.028845 | 6.996 |
| w28 | 47 | -0.00392 | -11.946 |
| w29 | 22 | -0.018155 | -4.139 |
| w30 | 1 | 0.013645 | -0.033 |
| w31 | 28 | 0.055157 | 1.543 |
| w32 | 3 | -0.033966 | -2.784 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.072847 | 2.161 |
| w22 | 24 | 0.126667 | 12.485 |
| w23 | 13 | -0.087806 | -6.071 |
| w24 | 14 | 0.076837 | 7.678 |
| w25 | 19 | 0.115482 | 9.756 |
| w26 | 19 | -0.030134 | -1.808 |
| w27 | 21 | -0.051664 | -5.0 |
| w28 | 45 | -0.04399 | -3.692 |
| w29 | 3 | 0.11962 | 5.203 |
| w30 | 9 | 0.30924 | 16.648 |
| w31 | 3 | 0.139007 | 4.239 |
| w32 | 11 | -0.003545 | -2.807 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 13 | -0.059889 | -4.669 |
| w23 | 0 | None | 0.0 |
| w24 | 22 | 0.106567 | 12.825 |
| w25 | 43 | -0.000581 | -9.586 |
| w26 | 42 | -0.093758 | -28.589 |
| w27 | 23 | -0.026463 | 0.905 |
| w28 | 38 | -0.166432 | -26.523 |
| w29 | 22 | -0.009127 | -5.957 |
| w30 | 30 | -0.024742 | -11.366 |
| w31 | 31 | 0.068389 | 1.313 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 35 | 0.014733 | -5.081 |
| w27 | 24 | -0.033805 | 1.196 |
| w28 | 45 | -0.044719 | -16.317 |
| w29 | 7 | -0.020577 | -1.382 |
| w30 | 18 | 0.010227 | -3.345 |
| w31 | 16 | -0.039263 | -3.961 |
| w32 | 4 | 0.172739 | 5.768 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 17 | -0.059554 | -4.196 |
| w28 | 35 | 0.083258 | -0.192 |
| w29 | 13 | -0.073593 | -6.035 |
| w30 | 24 | -0.115543 | -16.009 |
| w31 | 26 | -0.071539 | -5.365 |
| w32 | 21 | -0.087487 | -4.887 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 26 | 0.016869 | -5.164 |
| w31 | 16 | 0.195477 | 11.27 |
| w32 | 9 | -0.072503 | -6.362 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 8 | 0.162026 | 3.933 |
| w11 | 29 | 0.039567 | -0.666 |
| w12 | 22 | 0.116901 | 6.888 |
| w13 | 48 | -0.03971 | 0.453 |
| w14 | 20 | -0.033836 | -0.719 |
| w15 | 26 | 0.006943 | -6.519 |
| w16 | 36 | 0.004738 | 15.398 |
| w17 | 34 | 0.249744 | 31.177 |
| w18 | 27 | -0.00243 | -0.532 |
| w19 | 12 | 0.130071 | 6.886 |
| w20 | 36 | 0.125257 | 6.801 |
| w21 | 9 | 0.254718 | 14.074 |
| w22 | 6 | -0.033653 | -1.173 |
| w23 | 15 | 0.107659 | 7.582 |
| w24 | 10 | 0.100761 | 6.695 |
| w25 | 52 | 0.069981 | -1.409 |
| w26 | 39 | -0.079762 | -6.385 |
| w27 | 38 | -0.027763 | 2.684 |
| w28 | 44 | -0.088241 | -19.25 |
| w29 | 13 | -0.054315 | -4.25 |
| w30 | 38 | -0.085451 | 4.536 |
| w31 | 57 | -0.117079 | -20.532 |
| w32 | 21 | -0.081897 | -3.049 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 29 | 0.002095 | -0.685 |
| w12 | 2 | 0.035025 | 0.552 |
| w13 | 33 | 0.051019 | -1.679 |
| w14 | 5 | 0.08523 | 5.086 |
| w15 | 22 | -0.029766 | -4.004 |
| w16 | 35 | 0.033446 | 19.93 |
| w17 | 32 | 0.246584 | 33.323 |
| w18 | 11 | -0.025489 | -5.035 |
| w19 | 25 | -0.062591 | -11.259 |
| w20 | 28 | 0.010277 | -5.07 |
| w21 | 9 | 0.110852 | 5.512 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.050742 | 2.638 |
| w25 | 47 | 0.230312 | 40.22 |
| w26 | 26 | 0.152899 | 17.666 |
| w27 | 16 | 0.094377 | 10.676 |
| w28 | 24 | 0.062121 | 8.544 |
| w29 | 26 | -0.177898 | -20.07 |
| w30 | 32 | -0.102379 | -8.958 |
| w31 | 23 | 0.048029 | 1.951 |
| w32 | 19 | -0.056665 | -2.6 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 13 | -0.073127 | -4.078 |
| w23 | 1 | 0.066974 | 0.317 |
| w24 | 16 | 0.113014 | 11.17 |
| w25 | 38 | 0.044285 | -3.62 |
| w26 | 42 | 0.115365 | 5.825 |
| w27 | 22 | 0.119476 | 20.543 |
| w28 | 48 | 0.022487 | 1.276 |
| w29 | 1 | 0.052056 | 2.041 |
| w30 | 13 | -0.023793 | -8.296 |
| w31 | 12 | 0.015122 | -1.75 |
| w32 | 17 | 0.062383 | 5.092 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 13 | 0.168262 | 9.693 |
| w24 | 31 | 0.017795 | 6.251 |
| w25 | 40 | -0.057856 | -15.715 |
| w26 | 32 | -0.055961 | -3.739 |
| w27 | 36 | 0.071061 | 18.614 |
| w28 | 48 | 0.055 | -1.658 |
| w29 | 1 | 0.052219 | 1.333 |
| w30 | 22 | 0.036998 | -3.159 |
| w31 | 15 | 0.104252 | 5.462 |
| w32 | 23 | -0.073067 | -4.995 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 33 | 0.062492 | -3.7 |
| w26 | 31 | 0.015816 | -5.983 |
| w27 | 24 | 0.011548 | 0.897 |
| w28 | 36 | -0.028189 | -15.362 |
| w29 | 15 | -0.078626 | -7.704 |
| w30 | 30 | 0.052548 | -5.833 |
| w31 | 10 | -0.093872 | -6.609 |
| w32 | 19 | -0.058045 | -4.948 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 22 | -0.033579 | -1.388 |
| w28 | 38 | -0.050984 | -13.094 |
| w29 | 7 | -0.064571 | -5.2 |
| w30 | 14 | 0.095053 | 4.437 |
| w31 | 19 | -0.073882 | -9.812 |
| w32 | 9 | 0.016959 | 0.307 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 32 | 0.08275 | 11.826 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | 0.074986 | 7.07 |
| w25 | 46 | -0.024317 | -10.15 |
| w26 | 32 | 0.082641 | -0.358 |
| w27 | 22 | -0.003778 | 3.102 |
| w28 | 32 | -0.024548 | -12.704 |
| w29 | 4 | 0.138698 | 6.237 |
| w30 | 28 | -0.073017 | -10.344 |
| w31 | 27 | 0.104025 | 3.541 |
| w32 | 24 | -0.051706 | -10.51 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 19 | 0.057628 | 7.874 |
| w25 | 52 | 0.013271 | 2.884 |
| w26 | 37 | 0.027243 | -9.392 |
| w27 | 20 | -0.029314 | -1.096 |
| w28 | 33 | -0.117053 | -24.86 |
| w29 | 15 | -0.093952 | -10.234 |
| w30 | 22 | -0.034833 | -12.661 |
| w31 | 12 | 0.264993 | 11.901 |
| w32 | 5 | 0.147777 | 5.818 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 27 | 0.227259 | 18.239 |
| w21 | 22 | 0.014483 | 0.296 |
| w22 | 12 | -0.16664 | -9.019 |
| w23 | 2 | 0.114496 | 4.229 |
| w24 | 13 | 0.079367 | 5.982 |
| w25 | 41 | -0.014063 | 1.901 |
| w26 | 50 | -0.005512 | -9.981 |
| w27 | 28 | -0.127139 | -3.982 |
| w28 | 49 | 0.000436 | -11.273 |
| w29 | 26 | 0.051625 | 8.644 |
| w30 | 13 | 0.024428 | -0.938 |
| w31 | 17 | -0.009901 | -1.411 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | 0.034634 | -0.975 |
| w31 | 35 | 0.016158 | -1.481 |
| w32 | 6 | 0.032183 | 0.668 |

