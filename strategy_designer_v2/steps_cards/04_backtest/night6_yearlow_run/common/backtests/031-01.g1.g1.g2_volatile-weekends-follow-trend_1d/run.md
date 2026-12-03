# Backtest of 031-01.g1.g1.g2_volatile-weekends-follow-trend_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2_volatile-weekends-follow-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | -0.178264 | -11.516 |
| w2 | 12 | 0.122867 | 44.817 |
| w3 | 8 | -0.033898 | -5.611 |
| w4 | 12 | 0.039538 | -5.219 |
| w5 | 12 | -0.038357 | 6.695 |
| w6 | 17 | 0.053441 | 14.1 |
| w7 | 12 | -0.019585 | 1.287 |
| w8 | 9 | -0.031398 | -3.834 |
| w9 | 10 | 0.049562 | 0.302 |
| w10 | 7 | -0.023148 | 5.175 |
| w11 | 12 | -0.036232 | 9.824 |
| w12 | 4 | 0.055218 | 7.544 |
| w13 | 13 | 0.067053 | 9.269 |
| w14 | 4 | 0.113216 | -3.087 |
| w15 | 17 | 0.044883 | 5.634 |
| w16 | 11 | -0.027991 | -3.654 |
| w17 | 9 | 0.080311 | 9.311 |
| w18 | 13 | -0.019531 | -7.128 |
| w19 | 6 | -0.001638 | 1.482 |
| w20 | 8 | 0.007715 | -12.268 |
| w21 | 7 | 0.053931 | 10.935 |
| w22 | 15 | -0.064707 | 8.639 |
| w23 | 9 | -0.00315 | -2.286 |
| w24 | 15 | -0.013629 | 5.52 |
| w25 | 14 | -0.065332 | -0.052 |
| w26 | 12 | 0.00623 | 10.489 |
| w27 | 6 | -0.070252 | 4.721 |
| w28 | 6 | 0.004044 | 2.509 |
| w29 | 4 | -0.012658 | 0.056 |
| w30 | 17 | -0.030943 | -7.263 |
| w31 | 5 | 0.125292 | 17.412 |
| w32 | 9 | -0.036473 | -14.818 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | -0.106308 | -9.145 |
| w2 | 11 | -0.014363 | 10.765 |
| w3 | 15 | -0.086202 | -21.474 |
| w4 | 17 | 0.047604 | 0.217 |
| w5 | 2 | -0.091433 | -2.254 |
| w6 | 14 | 0.050931 | 7.661 |
| w7 | 4 | 0.007922 | -1.49 |
| w8 | 6 | 0.056802 | 6.809 |
| w9 | 13 | 0.016642 | -6.067 |
| w10 | 14 | 0.084547 | 12.071 |
| w11 | 8 | 0.00657 | 8.408 |
| w12 | 9 | -0.007552 | 2.573 |
| w13 | 15 | 0.083381 | 18.531 |
| w14 | 6 | 0.130691 | -5.548 |
| w15 | 21 | 0.072373 | 1.178 |
| w16 | 11 | -0.010725 | -6.012 |
| w17 | 8 | 0.053167 | 18.245 |
| w18 | 12 | 0.048945 | 17.206 |
| w19 | 13 | -0.043765 | 4.919 |
| w20 | 11 | -0.049901 | -15.219 |
| w21 | 14 | 0.027066 | 2.935 |
| w22 | 8 | -0.022133 | -1.484 |
| w23 | 6 | -0.033409 | 0.92 |
| w24 | 10 | -0.082859 | -0.085 |
| w25 | 14 | 0.134763 | 8.641 |
| w26 | 13 | -0.101345 | 2.226 |
| w27 | 15 | 0.134576 | 39.748 |
| w28 | 13 | 0.021125 | 5.416 |
| w29 | 11 | -0.055505 | 3.403 |
| w30 | 8 | 0.038228 | -2.683 |
| w31 | 6 | 0.124588 | 16.003 |
| w32 | 16 | -0.052179 | -17.993 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 160 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 5 | -0.014175 | 2.41 |
| w8 | 3 | 0.190454 | 10.876 |
| w9 | 9 | 0.038464 | 6.256 |
| w10 | 8 | -0.047252 | 3.512 |
| w11 | 4 | -0.059494 | 10.963 |
| w12 | 13 | -0.023001 | -10.795 |
| w13 | 10 | 0.112737 | 15.934 |
| w14 | 9 | 0.242998 | 19.534 |
| w15 | 9 | 0.357574 | 74.378 |
| w16 | 8 | 0.131833 | 7.765 |
| w17 | 9 | 0.13867 | 10.383 |
| w18 | 10 | -0.094137 | -7.08 |
| w19 | 10 | 0.164432 | 3.862 |
| w21 | 8 | 0.014259 | -1.348 |
| w22 | 8 | -0.054593 | 2.106 |
| w23 | 7 | -0.075428 | -6.292 |
| w24 | 7 | 0.008673 | 20.315 |
| w25 | 13 | -0.102541 | -7.853 |
| w26 | 10 | -0.035488 | 5.834 |
| w27 | 8 | 0.287368 | 40.53 |
| w28 | 3 | 0.041776 | 0.834 |
| w29 | 9 | 0.053783 | 8.301 |
| w30 | 11 | -0.031248 | -14.885 |
| w31 | 9 | -0.037203 | -0.269 |
| w32 | 12 | -0.014052 | -17.7 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | 0.258088 | 6.545 |
| w9 | 18 | 0.051558 | 3.52 |
| w10 | 8 | 0.032326 | 6.654 |
| w11 | 4 | -0.069384 | 0.363 |
| w12 | 11 | -0.013976 | 3.84 |
| w13 | 10 | -0.049961 | -3.786 |
| w14 | 7 | 0.103926 | -11.008 |
| w15 | 11 | 0.052814 | 5.643 |
| w16 | 10 | 0.09306 | 17.958 |
| w17 | 5 | 0.060027 | 6.172 |
| w18 | 16 | -0.031831 | -2.183 |
| w19 | 19 | 0.035833 | 12.335 |
| w20 | 15 | -0.078444 | -15.965 |
| w21 | 6 | -0.002053 | -1.191 |
| w22 | 17 | -0.079818 | -6.822 |
| w23 | 11 | 0.098011 | 1.176 |
| w24 | 6 | 0.11181 | 0.442 |
| w25 | 6 | 0.358928 | 49.727 |
| w26 | 15 | -0.053588 | 7.227 |
| w27 | 15 | 0.131522 | 18.263 |
| w28 | 9 | -0.040185 | -12.116 |
| w29 | 9 | -0.160411 | -4.427 |
| w30 | 13 | -0.022637 | -8.877 |
| w31 | 6 | 0.01085 | 2.925 |
| w32 | 12 | -0.09614 | -17.104 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 5 | -0.087265 | -2.08 |
| w3 | 12 | -0.036867 | 10.783 |
| w4 | 17 | -0.18455 | 23.714 |
| w5 | 9 | 0.066849 | 25.694 |
| w6 | 16 | -0.011689 | 1.28 |
| w7 | 14 | 0.061421 | 15.506 |
| w8 | 11 | 0.059438 | 5.903 |
| w9 | 14 | 0.050507 | 11.83 |
| w10 | 9 | -0.021823 | 6.219 |
| w11 | 10 | -0.002359 | 14.404 |
| w12 | 8 | -0.015705 | -5.49 |
| w13 | 12 | 0.035875 | 5.33 |
| w14 | 5 | 0.202052 | 8.883 |
| w15 | 14 | 0.16839 | 23.5 |
| w16 | 6 | 0.042724 | 1.992 |
| w17 | 6 | 0.071146 | 5.512 |
| w18 | 11 | -0.048256 | -7.447 |
| w19 | 15 | 0.049408 | 0.605 |
| w20 | 17 | 0.008181 | -10.949 |
| w21 | 7 | 0.000685 | 2.335 |
| w22 | 12 | -0.088844 | 4.897 |
| w23 | 8 | -0.079418 | -4.929 |
| w24 | 24 | -0.023667 | 5.679 |
| w25 | 13 | -0.000639 | -8.333 |
| w26 | 11 | 0.047927 | 21.25 |
| w27 | 10 | 0.154862 | 17.544 |
| w28 | 13 | -0.092436 | -11.864 |
| w29 | 10 | 0.066859 | 6.676 |
| w30 | 11 | -0.035212 | -10.456 |
| w31 | 10 | 0.073483 | 26.401 |
| w32 | 11 | -0.029465 | -18.582 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 7 | -0.06248 | 4.153 |
| w12 | 8 | 0.012676 | -0.757 |
| w13 | 13 | 0.06947 | 11.858 |
| w14 | 11 | 0.209127 | 16.096 |
| w15 | 16 | 0.328545 | 35.006 |
| w16 | 16 | 0.244483 | 27.618 |
| w17 | 12 | 0.037702 | 19.76 |
| w18 | 14 | -0.09931 | -8.764 |
| w19 | 6 | 0.009088 | 1.497 |
| w20 | 13 | -0.065649 | -14.097 |
| w21 | 7 | 0.081922 | 1.578 |
| w22 | 11 | -0.067869 | -0.458 |
| w23 | 11 | 0.06608 | 8.44 |
| w24 | 13 | 0.046866 | 18.573 |
| w25 | 15 | 0.077723 | -1.956 |
| w26 | 11 | 0.00932 | 7.362 |
| w27 | 10 | 0.164973 | 39.042 |
| w28 | 4 | 0.00882 | -2.373 |
| w29 | 11 | -0.014288 | 10.21 |
| w30 | 8 | -0.004944 | -7.564 |
| w31 | 5 | -0.070708 | -0.548 |
| w32 | 14 | 0.009166 | -17.424 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.068033 | 24.672 |
| w14 | 10 | 0.041364 | 31.743 |
| w15 | 6 | -0.081336 | -0.305 |
| w16 | 12 | 0.017412 | 10.689 |
| w17 | 8 | 0.092101 | 5.405 |
| w18 | 18 | -0.077726 | 6.54 |
| w19 | 4 | -0.088622 | -1.346 |
| w20 | 11 | 0.01544 | -12.272 |
| w21 | 11 | 0.035813 | 3.69 |
| w22 | 7 | -0.073484 | -0.21 |
| w23 | 8 | 0.17237 | 12.242 |
| w24 | 21 | 0.065279 | 11.986 |
| w25 | 10 | -0.12854 | -10.485 |
| w26 | 10 | 0.000648 | 7.314 |
| w27 | 17 | 0.193465 | 29.331 |
| w28 | 8 | 0.063028 | 5.226 |
| w29 | 9 | -0.00387 | 1.32 |
| w30 | 10 | -0.044723 | -13.128 |
| w31 | 8 | 0.019598 | -1.6 |
| w32 | 15 | 0.014593 | -14.956 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 14 | 0.133609 | 4.21 |
| w16 | 16 | -0.018707 | 5.015 |
| w17 | 10 | 0.013333 | 5.854 |
| w18 | 16 | 0.000999 | 0.707 |
| w19 | 7 | -0.048928 | 1.593 |
| w20 | 7 | -0.083461 | -10.117 |
| w21 | 13 | 0.028724 | 5.738 |
| w22 | 6 | -0.022084 | -0.93 |
| w23 | 12 | 0.1087 | 13.531 |
| w24 | 16 | 0.099357 | 49.245 |
| w25 | 15 | -0.045896 | -8.543 |
| w26 | 12 | -0.028798 | -0.157 |
| w27 | 10 | 0.115575 | 28.227 |
| w28 | 9 | -0.013657 | 1.247 |
| w29 | 11 | 0.030791 | 19.946 |
| w30 | 8 | 0.005845 | -10.269 |
| w31 | 10 | 0.004305 | 2.391 |
| w32 | 8 | -0.101389 | -17.896 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 11 | -0.09978 | -5.918 |
| w16 | 20 | 0.06885 | 7.312 |
| w17 | 3 | 0.039647 | 3.589 |
| w18 | 8 | 0.062116 | 4.336 |
| w19 | 10 | -0.069189 | 1.348 |
| w20 | 9 | -0.093497 | -5.875 |
| w21 | 9 | -0.03582 | 13.521 |
| w22 | 18 | -0.09003 | -18.224 |
| w23 | 6 | -0.037311 | -1.538 |
| w24 | 9 | 0.046851 | 0.635 |
| w25 | 11 | -0.105008 | -12.679 |
| w26 | 11 | -0.034545 | 0.289 |
| w27 | 11 | 0.003854 | 6.632 |
| w28 | 2 | -0.053086 | 0.816 |
| w29 | 12 | -0.074087 | 2.333 |
| w30 | 9 | 0.238107 | 0.787 |
| w31 | 9 | 0.166762 | 11.377 |
| w32 | 10 | -0.108875 | -13.638 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.035115 | 4.787 |
| w18 | 11 | -0.007159 | 3.768 |
| w19 | 8 | 0.038653 | 3.593 |
| w20 | 12 | -0.075538 | -6.876 |
| w21 | 7 | -0.014549 | 0.27 |
| w22 | 13 | -0.059305 | -3.296 |
| w23 | 6 | -0.026089 | 0.922 |
| w24 | 18 | 0.122381 | 36.252 |
| w25 | 19 | -0.062434 | -13.938 |
| w26 | 7 | -0.001594 | 3.735 |
| w27 | 13 | 0.327194 | 66.574 |
| w28 | 3 | -0.020352 | 2.801 |
| w29 | 15 | 0.084881 | 4.17 |
| w30 | 10 | 0.025745 | -7.174 |
| w31 | 8 | -0.034601 | -2.289 |
| w32 | 8 | -0.079901 | -15.876 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.100756 | 4.179 |
| w22 | 9 | -0.042599 | 0.009 |
| w23 | 7 | -0.029073 | -2.428 |
| w24 | 14 | 0.085315 | 43.145 |
| w25 | 11 | -0.065088 | -1.607 |
| w26 | 12 | 0.022972 | 16.718 |
| w27 | 12 | 0.020833 | 14.471 |
| w28 | 9 | -0.127155 | 3.464 |
| w29 | 4 | 0.073289 | 2.464 |
| w30 | 11 | -0.031477 | -9.866 |
| w31 | 4 | 0.063728 | 9.364 |
| w32 | 10 | -0.115009 | -17.747 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.093299 | 0.603 |
| w23 | 7 | 0.061311 | 5.011 |
| w24 | 13 | 0.084292 | 62.155 |
| w25 | 9 | 0.034927 | 14.228 |
| w26 | 12 | -0.092506 | 0.26 |
| w27 | 14 | 0.092708 | 16.518 |
| w28 | 11 | -0.057186 | 1.38 |
| w29 | 8 | 0.10218 | 3.498 |
| w30 | 13 | 0.086927 | -1.715 |
| w31 | 11 | 0.058025 | 13.095 |
| w32 | 15 | 0.003616 | 5.124 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 15 | 0.002178 | -10.568 |
| w26 | 14 | -0.028349 | -2.392 |
| w27 | 12 | 0.016423 | 10.564 |
| w28 | 15 | 0.005244 | 2.33 |
| w29 | 11 | 0.080246 | 9.159 |
| w30 | 13 | -0.015026 | -8.149 |
| w31 | 4 | -0.072014 | 2.411 |
| w32 | 9 | -0.082889 | -6.719 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 4 | -0.069105 | 0.92 |
| w6 | 8 | -0.004357 | 5.299 |
| w7 | 9 | 0.048949 | 0.034 |
| w8 | 8 | -0.046238 | -4.622 |
| w9 | 9 | 0.0801 | 3.435 |
| w10 | 10 | -0.058067 | 4.371 |
| w11 | 11 | -0.02441 | -0.674 |
| w12 | 12 | -0.1298 | -4.499 |
| w13 | 8 | -0.094036 | -1.46 |
| w14 | 11 | -0.031766 | -12.421 |
| w15 | 9 | 0.066922 | 2.275 |
| w16 | 13 | -0.04363 | -1.804 |
| w17 | 7 | 0.054294 | 4.025 |
| w18 | 12 | -0.118014 | -10.19 |
| w19 | 9 | 0.059233 | 3.537 |
| w20 | 9 | -0.03694 | -3.924 |
| w21 | 6 | -0.055873 | -1.557 |
| w22 | 11 | -0.003185 | -0.563 |
| w23 | 6 | 0.185781 | 8.831 |
| w24 | 13 | 0.057878 | 21.054 |
| w25 | 10 | 0.056781 | 10.059 |
| w26 | 15 | 0.07069 | 25.801 |
| w27 | 11 | 0.05912 | 8.325 |
| w28 | 7 | 0.021984 | 1.282 |
| w29 | 8 | 0.079825 | 3.006 |
| w30 | 15 | 0.180423 | 25.903 |
| w31 | 13 | -0.113978 | -12.165 |
| w32 | 9 | 0.100971 | 6.448 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 15 | 0.039461 | 8.075 |
| w7 | 7 | 0.105788 | 2.556 |
| w8 | 13 | 0.011157 | -0.932 |
| w9 | 12 | 0.020572 | 0.518 |
| w10 | 7 | -0.061779 | 2.333 |
| w11 | 12 | -0.031801 | 3.194 |
| w12 | 7 | 0.022154 | 8.949 |
| w13 | 14 | 0.009681 | 5.998 |
| w14 | 4 | 0.08596 | -1.885 |
| w15 | 10 | 0.123201 | 8.969 |
| w16 | 13 | -0.069741 | -21.734 |
| w17 | 6 | 0.112764 | 3.497 |
| w18 | 18 | -0.04589 | -11.284 |
| w19 | 12 | 0.104281 | 6.761 |
| w20 | 11 | -0.031088 | -18.258 |
| w21 | 11 | 0.000354 | 3.947 |
| w22 | 13 | -0.138748 | -3.148 |
| w23 | 14 | 0.015798 | -2.861 |
| w24 | 10 | -0.049826 | -4.533 |
| w25 | 12 | 0.009513 | 4.291 |
| w26 | 14 | 0.019382 | -3.638 |
| w27 | 14 | 0.006198 | 23.838 |
| w28 | 3 | 0.011846 | 4.146 |
| w29 | 16 | -0.063122 | -20.752 |
| w30 | 13 | -0.040298 | -11.344 |
| w31 | 10 | -0.092138 | 1.92 |
| w32 | 10 | 0.109313 | 9.104 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | -0.028782 | 7.514 |
| w18 | 16 | -0.090022 | -7.559 |
| w19 | 4 | 0.028695 | 1.334 |
| w20 | 12 | -0.114685 | -16.372 |
| w21 | 5 | 0.057547 | 2.602 |
| w22 | 7 | -0.046935 | -2.99 |
| w23 | 12 | 0.092143 | 7.997 |
| w24 | 10 | 0.000754 | 10.982 |
| w25 | 14 | 0.029487 | 4.875 |
| w26 | 11 | -0.117366 | -20.257 |
| w27 | 11 | 0.206618 | 36.747 |
| w28 | 8 | 0.043502 | 1.168 |
| w29 | 7 | 0.069437 | -3.0 |
| w30 | 7 | 0.087364 | -4.925 |
| w31 | 6 | -0.088344 | 1.684 |
| w32 | 15 | -0.069913 | -17.031 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | -0.053672 | -1.3 |
| w19 | 9 | -0.037224 | -2.22 |
| w20 | 10 | 0.063121 | -2.704 |
| w21 | 7 | 0.1005 | 0.738 |
| w22 | 11 | -0.095153 | 0.935 |
| w23 | 6 | -0.095024 | -13.452 |
| w24 | 15 | -0.059789 | 3.178 |
| w25 | 16 | -0.01848 | -3.191 |
| w26 | 10 | -0.137067 | -12.616 |
| w27 | 18 | 0.008399 | 6.031 |
| w28 | 10 | -0.060576 | 2.195 |
| w29 | 10 | -0.03225 | 1.0 |
| w30 | 12 | -0.11591 | -18.252 |
| w31 | 5 | -0.106947 | -15.581 |
| w32 | 13 | 0.022989 | 0.576 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | -0.017273 | -1.582 |
| w21 | 10 | 0.020244 | -4.155 |
| w22 | 9 | -0.078806 | -3.522 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.005483 | 21.098 |
| w25 | 8 | -0.022028 | -6.118 |
| w26 | 10 | -0.059583 | 1.558 |
| w27 | 13 | 0.142643 | 16.253 |
| w28 | 12 | 0.001856 | 21.388 |
| w29 | 10 | -0.042334 | 2.004 |
| w30 | 9 | 0.028479 | -6.437 |
| w31 | 9 | 0.096132 | 8.41 |
| w32 | 16 | -0.013824 | -6.729 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | 0.037129 | -0.451 |
| w23 | 9 | -0.037488 | -3.005 |
| w24 | 20 | -0.05624 | -0.561 |
| w25 | 12 | -0.101597 | -28.482 |
| w26 | 14 | -0.05816 | 0.281 |
| w27 | 8 | 0.049797 | 4.964 |
| w28 | 12 | -0.056376 | 1.73 |
| w29 | 10 | 0.081024 | -1.834 |
| w30 | 10 | 0.023127 | -4.935 |
| w31 | 7 | -0.120625 | 1.047 |
| w32 | 15 | -0.049082 | 4.03 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 9 | 0.023607 | 3.076 |
| w29 | 9 | 0.018772 | -2.093 |
| w30 | 12 | -0.003637 | -10.414 |
| w31 | 10 | -0.023619 | 9.51 |
| w32 | 8 | -0.179249 | -12.393 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.024313 | 1.925 |
| w18 | 9 | -0.029589 | -1.095 |
| w19 | 13 | -0.018323 | 3.295 |
| w20 | 11 | 0.052325 | -5.308 |
| w21 | 11 | 0.065074 | 6.001 |
| w22 | 9 | -0.027657 | 14.224 |
| w23 | 5 | 0.109473 | 7.367 |
| w24 | 12 | 0.067063 | 52.241 |
| w25 | 15 | 0.081576 | 11.504 |
| w26 | 15 | -0.123531 | -4.453 |
| w27 | 14 | 0.280489 | 44.668 |
| w28 | 11 | 0.019572 | -0.422 |
| w29 | 10 | -0.029408 | 0.074 |
| w30 | 9 | -0.010378 | -10.778 |
| w31 | 7 | -0.086019 | 0.784 |
| w32 | 10 | -0.204017 | -26.235 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 21 | -0.051271 | 0.732 |
| w19 | 10 | 0.053752 | 5.951 |
| w20 | 12 | -0.191884 | -20.222 |
| w21 | 5 | 0.082015 | 8.376 |
| w22 | 7 | 0.034623 | 12.95 |
| w23 | 4 | 0.035962 | -1.136 |
| w24 | 15 | 0.026888 | 17.449 |
| w25 | 8 | 0.111094 | 11.791 |
| w26 | 10 | 0.033268 | 9.851 |
| w27 | 14 | 0.107415 | 10.08 |
| w28 | 9 | -0.004542 | 5.859 |
| w29 | 9 | -0.017874 | -0.515 |
| w30 | 8 | 0.077232 | -3.696 |
| w31 | 5 | -0.057803 | 1.533 |
| w32 | 15 | -0.16416 | -17.382 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 16 | -0.036473 | 9.253 |
| w29 | 6 | -0.017826 | -1.349 |
| w30 | 9 | 0.077528 | 13.496 |
| w31 | 7 | -0.053787 | 1.977 |
| w32 | 6 | -0.195595 | -16.67 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 12 | 0.124891 | 16.992 |
| w16 | 12 | 0.012432 | 42.358 |
| w17 | 4 | -0.083605 | -5.535 |
| w18 | 9 | -0.082869 | -1.546 |
| w19 | 7 | 0.022322 | 3.79 |
| w20 | 15 | 0.018518 | -8.061 |
| w21 | 5 | 0.355416 | 36.968 |
| w22 | 10 | -0.044762 | 0.833 |
| w23 | 10 | 0.021382 | -0.894 |
| w24 | 14 | -0.040047 | 6.69 |
| w25 | 11 | 0.045438 | 12.271 |
| w26 | 12 | 0.010026 | 6.821 |
| w27 | 13 | 0.056934 | 34.301 |
| w28 | 9 | -0.027775 | 5.131 |
| w29 | 9 | -0.02038 | 4.903 |
| w30 | 3 | -0.000638 | -8.306 |
| w31 | 9 | -0.153299 | -2.263 |
| w32 | 10 | -0.035903 | -15.334 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 160 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 5 | -0.010766 | 16.007 |
| w26 | 14 | 0.02147 | 7.984 |
| w27 | 12 | -0.078852 | 2.353 |
| w28 | 9 | 0.038449 | 16.62 |
| w29 | 8 | 0.070845 | 11.422 |
| w30 | 11 | -0.043175 | -12.257 |
| w31 | 8 | -0.103874 | 5.673 |
| w32 | 9 | -0.046073 | -16.526 |

