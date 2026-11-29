# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d1_absorption-rebound-in-stressed-markets_1d

- Plan: `../../../../../03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d1_absorption-rebound-in-stressed-markets_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 28 | 0.021671 | 1.102 |
| w2 | 39 | -0.037898 | -4.196 |
| w3 | 30 | 0.001402 | 11.185 |
| w4 | 21 | -0.10476 | -22.343 |
| w5 | 41 | 0.158775 | 72.692 |
| w6 | 38 | -0.164906 | -14.104 |
| w7 | 47 | -0.004686 | -6.211 |
| w8 | 43 | 0.09092 | 8.448 |
| w9 | 40 | 0.070843 | -13.76 |
| w10 | 17 | 0.078249 | 10.069 |
| w11 | 42 | -0.031238 | 10.434 |
| w12 | 49 | 0.071853 | -0.963 |
| w13 | 38 | 0.125956 | 22.051 |
| w14 | 23 | 0.084786 | 18.184 |
| w15 | 40 | -0.048657 | 10.699 |
| w16 | 46 | 0.03357 | 17.938 |
| w17 | 56 | 0.212195 | 33.707 |
| w18 | 46 | -0.028593 | -9.653 |
| w19 | 45 | 0.008093 | -8.492 |
| w20 | 49 | 0.042508 | -16.039 |
| w21 | 43 | 0.028944 | -9.713 |
| w22 | 41 | 0.037921 | 23.42 |
| w23 | 50 | 0.028254 | -8.105 |
| w24 | 43 | 0.127716 | 40.885 |
| w25 | 37 | 0.037743 | 12.974 |
| w26 | 54 | 0.065213 | 1.379 |
| w27 | 40 | -0.014132 | 11.162 |
| w28 | 41 | 0.114736 | 13.281 |
| w29 | 43 | 0.043099 | 7.207 |
| w30 | 45 | -0.089601 | -29.645 |
| w31 | 45 | -0.059506 | -25.921 |
| w32 | 41 | -0.111117 | -22.108 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 11 | 0.214913 | 18.468 |
| w2 | 38 | -0.136063 | -26.088 |
| w3 | 33 | 0.010095 | 4.108 |
| w4 | 34 | -0.008164 | 1.263 |
| w5 | 42 | 0.071884 | 27.994 |
| w6 | 47 | 0.107952 | 51.686 |
| w7 | 50 | 0.021404 | 0.76 |
| w8 | 57 | 0.205269 | 11.131 |
| w9 | 52 | 0.221999 | 18.452 |
| w10 | 37 | 0.026909 | 12.931 |
| w11 | 51 | 0.014 | -3.685 |
| w12 | 48 | -0.001265 | -16.007 |
| w13 | 45 | 0.081942 | 13.926 |
| w14 | 36 | 0.234379 | 53.837 |
| w15 | 44 | 0.057663 | 21.05 |
| w16 | 43 | -0.116909 | -10.428 |
| w17 | 44 | 0.162185 | 24.011 |
| w18 | 45 | -0.066761 | -21.655 |
| w19 | 50 | 0.020675 | -10.612 |
| w20 | 45 | 0.105084 | 4.732 |
| w21 | 51 | 0.047664 | 2.549 |
| w22 | 46 | 0.086961 | 13.902 |
| w23 | 39 | -0.036773 | -9.765 |
| w24 | 45 | 0.087068 | 13.367 |
| w25 | 38 | 0.073864 | 8.879 |
| w26 | 41 | 0.072053 | -6.836 |
| w27 | 46 | 0.023316 | 14.028 |
| w28 | 41 | -0.083587 | -13.479 |
| w29 | 49 | 0.17186 | 38.068 |
| w30 | 48 | 0.030161 | -3.17 |
| w31 | 50 | 0.109018 | 1.541 |
| w32 | 55 | -0.085308 | -30.663 |

- XRPUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7 (the coin's history is shorter than the plan's warm-up: 302 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 50 | 0.12396 | -6.145 |
| w9 | 50 | 0.110441 | 19.737 |
| w10 | 42 | 0.208864 | 22.617 |
| w11 | 48 | 0.074229 | 11.003 |
| w12 | 47 | -0.053504 | -23.876 |
| w13 | 40 | -0.05806 | -23.365 |
| w14 | 26 | 0.153452 | 29.532 |
| w15 | 49 | -0.008075 | 6.919 |
| w16 | 29 | -0.008 | 11.517 |
| w17 | 46 | 0.251709 | 42.158 |
| w18 | 48 | 0.152984 | 15.442 |
| w19 | 48 | 0.057731 | -7.057 |
| w21 | 29 | 0.175222 | -6.592 |
| w22 | 41 | 0.304464 | 89.369 |
| w23 | 43 | -0.010944 | 2.547 |
| w24 | 31 | 0.130812 | 18.625 |
| w25 | 48 | 0.065514 | 9.498 |
| w26 | 36 | -0.039119 | -6.476 |
| w27 | 39 | -0.066303 | 14.265 |
| w28 | 45 | 0.057286 | 5.697 |
| w29 | 46 | 0.095808 | 22.729 |
| w30 | 54 | -0.034519 | -24.989 |
| w31 | 55 | -0.10207 | -30.074 |
| w32 | 43 | -0.153167 | -37.054 |

- BCHUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 54 | -0.079413 | -44.084 |
| w10 | 38 | 0.033956 | 6.645 |
| w11 | 44 | 0.067845 | 1.718 |
| w12 | 46 | -0.077367 | -31.58 |
| w13 | 44 | 0.058766 | 13.261 |
| w14 | 33 | 0.221726 | 31.821 |
| w15 | 41 | 0.026584 | -5.065 |
| w16 | 43 | 0.040566 | 19.542 |
| w17 | 38 | 0.335715 | 59.945 |
| w18 | 43 | 0.063602 | -8.323 |
| w19 | 48 | 0.016327 | -16.58 |
| w20 | 47 | 0.050591 | -14.776 |
| w21 | 36 | 0.181642 | 10.692 |
| w22 | 45 | 0.043471 | -0.112 |
| w23 | 46 | 0.18895 | 71.48 |
| w24 | 45 | 0.165674 | 29.195 |
| w25 | 44 | 0.034879 | 4.297 |
| w26 | 52 | -0.037523 | -18.955 |
| w27 | 48 | -0.012609 | -1.354 |
| w28 | 43 | -0.052265 | -17.874 |
| w29 | 45 | 0.062878 | 11.392 |
| w30 | 52 | 0.113588 | 9.974 |
| w31 | 43 | 0.20967 | 17.429 |
| w32 | 52 | -0.128858 | -50.073 |

- ETHUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 35 | 0.099227 | 6.783 |
| w4 | 33 | -0.079793 | 2.924 |
| w5 | 42 | 0.000111 | 20.803 |
| w6 | 42 | 0.099585 | 34.626 |
| w7 | 41 | -0.095679 | -9.572 |
| w8 | 47 | 0.158047 | 7.227 |
| w9 | 46 | 0.135837 | 7.304 |
| w10 | 35 | 0.116814 | 12.684 |
| w11 | 45 | 0.035833 | 9.021 |
| w12 | 48 | 0.00443 | -13.644 |
| w13 | 43 | -0.065125 | -16.795 |
| w14 | 27 | 0.077115 | 20.019 |
| w15 | 41 | 0.061121 | 14.984 |
| w16 | 37 | 0.051479 | 29.879 |
| w17 | 39 | 0.111154 | 27.235 |
| w18 | 49 | 0.125379 | 19.549 |
| w19 | 44 | -0.101083 | -26.472 |
| w20 | 48 | 0.004216 | -20.562 |
| w21 | 37 | 0.137431 | 10.4 |
| w22 | 43 | 0.152648 | 37.127 |
| w23 | 52 | 0.134909 | 6.788 |
| w24 | 46 | 0.150425 | 39.921 |
| w25 | 42 | -0.024161 | -3.215 |
| w26 | 45 | 0.043222 | -10.223 |
| w27 | 48 | -0.020165 | 2.906 |
| w28 | 46 | 0.097312 | -1.403 |
| w29 | 40 | 0.017766 | 23.527 |
| w30 | 44 | -0.063391 | -24.456 |
| w31 | 48 | -0.12277 | -34.034 |
| w32 | 40 | -0.052009 | -14.547 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 47 | -0.042211 | -19.358 |
| w13 | 38 | 0.023347 | -0.694 |
| w14 | 35 | 0.228419 | 52.211 |
| w15 | 49 | 0.088498 | 18.871 |
| w16 | 45 | 0.063571 | 33.565 |
| w17 | 42 | 0.217808 | 68.197 |
| w18 | 52 | 0.16349 | 1.993 |
| w19 | 51 | 0.018193 | -10.588 |
| w20 | 36 | 0.092594 | 2.548 |
| w21 | 50 | 0.080838 | -7.383 |
| w22 | 47 | 0.186591 | 45.815 |
| w23 | 52 | 0.070521 | -1.719 |
| w24 | 35 | -0.010998 | 16.797 |
| w25 | 49 | 0.027713 | -13.015 |
| w26 | 48 | 0.095182 | -0.093 |
| w27 | 39 | -0.117446 | -5.714 |
| w28 | 41 | -0.002687 | -4.197 |
| w29 | 39 | 0.100429 | 18.507 |
| w30 | 55 | 0.001741 | -27.158 |
| w31 | 50 | 0.101927 | 3.322 |
| w32 | 51 | -0.283635 | -52.77 |

- ATOMUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 35 | 0.198737 | 64.296 |
| w15 | 41 | 0.152301 | 26.314 |
| w16 | 52 | 0.045782 | 28.469 |
| w17 | 44 | 0.176107 | 37.031 |
| w18 | 48 | 0.146253 | 28.895 |
| w19 | 48 | 0.163331 | 5.899 |
| w20 | 41 | -0.039416 | -19.438 |
| w21 | 44 | 0.003476 | -10.209 |
| w22 | 46 | 0.237084 | 40.034 |
| w23 | 50 | 0.003607 | -28.072 |
| w24 | 53 | 0.069117 | 16.131 |
| w25 | 47 | 0.008659 | -11.759 |
| w26 | 49 | -0.012331 | -30.485 |
| w27 | 52 | -0.064368 | -12.66 |
| w28 | 48 | -0.024184 | -13.291 |
| w29 | 51 | -0.063511 | -18.564 |
| w30 | 45 | -0.060704 | -32.486 |
| w31 | 49 | -0.002184 | -9.636 |
| w32 | 55 | 0.043736 | -10.884 |

- ALGOUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 49 | -0.061013 | 8.107 |
| w17 | 47 | 0.316301 | 65.34 |
| w18 | 46 | 0.187834 | 54.0 |
| w19 | 42 | 0.007036 | -27.681 |
| w20 | 45 | -0.004053 | -15.381 |
| w21 | 37 | 0.075658 | 0.57 |
| w22 | 37 | 0.083048 | 7.762 |
| w23 | 42 | -0.02051 | -24.982 |
| w24 | 42 | 0.088938 | 37.067 |
| w25 | 50 | 0.025213 | -11.032 |
| w26 | 45 | -0.060504 | -24.677 |
| w27 | 48 | -0.072861 | -7.797 |
| w28 | 44 | 0.109469 | 5.273 |
| w29 | 49 | -0.010375 | -8.384 |
| w30 | 52 | 0.034836 | -17.871 |
| w31 | 51 | -0.11281 | -24.497 |
| w32 | 53 | -0.165486 | -35.09 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 49 | -0.041475 | 19.452 |
| w17 | 41 | 0.326992 | 36.083 |
| w18 | 44 | 0.147295 | 18.224 |
| w19 | 48 | 0.088713 | 4.662 |
| w20 | 26 | 0.288845 | 43.224 |
| w21 | 39 | 0.034554 | -11.154 |
| w22 | 39 | 0.169791 | 28.835 |
| w23 | 37 | -0.100632 | -14.738 |
| w24 | 38 | 0.000654 | 9.837 |
| w25 | 42 | -0.00633 | -7.598 |
| w26 | 45 | -0.081361 | -11.046 |
| w27 | 42 | -0.049167 | 0.5 |
| w28 | 22 | 0.122902 | 14.854 |
| w29 | 45 | 0.04249 | 16.177 |
| w30 | 45 | 0.013756 | -16.483 |
| w31 | 48 | 0.06519 | 3.659 |
| w32 | 42 | -0.243541 | -27.964 |

- DOTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 53 | 0.049266 | -1.533 |
| w19 | 50 | -0.04983 | -25.927 |
| w20 | 47 | 0.139368 | 2.754 |
| w21 | 48 | 0.156935 | -0.091 |
| w22 | 42 | 0.142932 | 21.632 |
| w23 | 50 | 0.023717 | -22.663 |
| w24 | 45 | -0.014385 | 0.223 |
| w25 | 50 | 0.044401 | -6.166 |
| w26 | 49 | -0.183237 | -42.172 |
| w27 | 52 | -0.051729 | -8.627 |
| w28 | 42 | -0.044115 | -16.645 |
| w29 | 53 | -0.039146 | -19.267 |
| w30 | 44 | -0.048571 | -28.901 |
| w31 | 52 | -0.018429 | -14.414 |
| w32 | 52 | -0.098256 | -33.52 |

- AVAXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 39 | 0.050142 | 13.094 |
| w23 | 52 | 0.046365 | -14.348 |
| w24 | 37 | -0.044065 | 16.82 |
| w25 | 55 | 0.136855 | 19.058 |
| w26 | 59 | -0.100354 | -28.233 |
| w27 | 53 | -0.012648 | 9.673 |
| w28 | 46 | 0.038214 | -4.327 |
| w29 | 46 | -0.126936 | -21.775 |
| w30 | 53 | -0.045649 | -21.722 |
| w31 | 46 | 0.093052 | 2.266 |
| w32 | 50 | -0.005195 | -21.658 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 57 | -0.043563 | -21.171 |
| w24 | 36 | 0.091121 | 38.636 |
| w25 | 47 | 0.14965 | 42.01 |
| w26 | 48 | -0.12131 | -27.279 |
| w27 | 50 | -0.010229 | 0.134 |
| w28 | 45 | -0.005238 | -18.161 |
| w29 | 48 | -0.046104 | -11.214 |
| w30 | 47 | -0.050458 | -17.971 |
| w31 | 51 | 0.00876 | -6.353 |
| w32 | 47 | 0.058854 | 31.658 |

- SUIUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 53 | -0.090738 | -23.769 |
| w27 | 45 | 0.129168 | 47.158 |
| w28 | 54 | 0.048848 | 7.587 |
| w29 | 56 | 0.057737 | 7.46 |
| w30 | 51 | 0.069522 | -12.449 |
| w31 | 48 | -0.025819 | -11.433 |
| w32 | 48 | -0.090552 | -13.323 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 48 | 0.083288 | 28.638 |
| w7 | 57 | 0.111955 | 11.732 |
| w8 | 57 | 0.111207 | 4.837 |
| w9 | 49 | 0.137444 | -3.368 |
| w10 | 37 | 0.132561 | 13.621 |
| w11 | 48 | 0.080512 | 8.058 |
| w12 | 44 | 0.086352 | -3.978 |
| w13 | 41 | -0.054143 | -3.941 |
| w14 | 27 | -0.017667 | 1.71 |
| w15 | 44 | 0.096021 | 8.721 |
| w16 | 34 | -0.029737 | 9.006 |
| w17 | 42 | 0.276093 | 53.479 |
| w18 | 43 | -0.056688 | -10.056 |
| w19 | 43 | -0.026552 | -9.066 |
| w20 | 46 | 0.121327 | 7.688 |
| w21 | 36 | 0.048843 | -5.897 |
| w22 | 43 | 0.265129 | 48.269 |
| w23 | 37 | -0.063616 | -16.859 |
| w24 | 39 | 0.199339 | 40.702 |
| w25 | 47 | -0.00564 | -15.256 |
| w26 | 45 | -0.080511 | -7.922 |
| w27 | 55 | -0.075527 | -4.254 |
| w28 | 43 | -0.032664 | -11.423 |
| w29 | 53 | 0.013653 | 1.287 |
| w30 | 38 | -0.011059 | 38.936 |
| w31 | 54 | -0.089668 | -18.419 |
| w32 | 39 | 0.039617 | 12.691 |

- XMRUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 51 | 0.160543 | 27.209 |
| w8 | 53 | 0.189587 | 16.865 |
| w9 | 46 | 0.151506 | 3.674 |
| w10 | 35 | 0.122894 | 14.669 |
| w11 | 42 | 0.001672 | -1.138 |
| w12 | 49 | 0.026785 | -11.472 |
| w13 | 45 | 0.013039 | -1.389 |
| w14 | 24 | 0.290393 | 56.923 |
| w15 | 47 | 0.140333 | 34.973 |
| w16 | 40 | 0.051273 | 30.253 |
| w17 | 36 | 0.252719 | 46.855 |
| w18 | 43 | 0.014266 | -9.443 |
| w19 | 53 | 0.034035 | -6.669 |
| w20 | 43 | 0.086863 | 5.144 |
| w21 | 36 | 0.130518 | 4.694 |
| w22 | 46 | 0.165379 | 21.943 |
| w23 | 43 | 0.045882 | -12.822 |
| w24 | 51 | 0.119272 | 10.09 |
| w25 | 23 | 0.192713 | 20.183 |
| w26 | 35 | 0.129665 | 22.616 |
| w27 | 43 | 0.057554 | 7.182 |
| w28 | 35 | 0.166189 | 27.05 |
| w29 | 51 | -0.074688 | -24.464 |
| w30 | 41 | -0.062231 | -1.387 |
| w31 | 41 | 0.093305 | 11.548 |
| w32 | 38 | 0.090576 | 24.498 |

- CRVUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 47 | 0.014663 | 11.977 |
| w19 | 51 | 0.024565 | -11.587 |
| w20 | 51 | 0.005282 | -9.402 |
| w21 | 44 | 0.174658 | 8.053 |
| w22 | 38 | 0.150935 | 28.835 |
| w23 | 46 | 0.233332 | 20.04 |
| w24 | 40 | 0.193097 | 29.667 |
| w25 | 43 | 0.188124 | 24.682 |
| w26 | 43 | 0.091616 | 4.878 |
| w27 | 42 | 0.125883 | 54.741 |
| w28 | 49 | 0.038673 | 3.681 |
| w29 | 53 | -0.020758 | -6.157 |
| w30 | 51 | -0.04601 | -22.585 |
| w31 | 49 | 0.089162 | -5.273 |
| w32 | 48 | -0.052987 | -11.398 |

- AAVEUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 57 | 0.007405 | -12.526 |
| w20 | 52 | 0.027535 | -4.478 |
| w21 | 35 | 0.104636 | 4.396 |
| w22 | 41 | 0.057383 | 10.961 |
| w23 | 40 | -0.012847 | -9.626 |
| w24 | 46 | 0.013182 | 16.699 |
| w25 | 41 | 0.038738 | -1.584 |
| w26 | 48 | -0.133742 | -16.473 |
| w27 | 55 | 0.031887 | 30.454 |
| w28 | 46 | 0.104015 | 5.566 |
| w29 | 51 | 0.015658 | 10.631 |
| w30 | 45 | -0.039885 | -26.47 |
| w31 | 41 | 0.051933 | -3.647 |
| w32 | 46 | -0.059221 | -5.374 |

- INJUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 43 | 0.133063 | 14.313 |
| w22 | 39 | -0.072233 | 18.019 |
| w23 | 55 | 0.032422 | -5.016 |
| w24 | 42 | 0.071393 | 53.802 |
| w25 | 50 | 0.091452 | -3.961 |
| w26 | 49 | -0.024432 | -17.558 |
| w27 | 49 | 0.009925 | -1.338 |
| w28 | 47 | 0.010847 | -16.42 |
| w29 | 50 | -0.083544 | -16.536 |
| w30 | 51 | -0.003848 | -24.399 |
| w31 | 50 | 0.03282 | -4.636 |
| w32 | 64 | 0.004724 | 4.15 |

- LDOUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 47 | 0.091396 | 3.675 |
| w24 | 47 | 0.210601 | 47.808 |
| w25 | 49 | -0.126865 | -34.714 |
| w26 | 53 | -0.046755 | -22.015 |
| w27 | 48 | -0.07701 | -6.998 |
| w28 | 50 | 0.046189 | -5.854 |
| w29 | 45 | -0.157202 | -23.079 |
| w30 | 51 | 0.131359 | 2.918 |
| w31 | 49 | 0.007882 | -11.335 |
| w32 | 36 | -0.118398 | -15.095 |

- ONDOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 46 | 0.003379 | -3.272 |
| w30 | 59 | -0.012797 | -30.072 |
| w31 | 48 | -0.044915 | -18.398 |
| w32 | 54 | -0.015218 | 1.37 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 48 | 0.007938 | -20.922 |
| w19 | 51 | -0.014245 | -21.719 |
| w20 | 48 | -0.014918 | -15.813 |
| w21 | 36 | 0.012931 | -16.65 |
| w22 | 44 | 0.133043 | 36.636 |
| w23 | 50 | 0.0023 | -16.057 |
| w24 | 41 | 0.026396 | 14.107 |
| w25 | 46 | -0.07418 | -21.713 |
| w26 | 50 | 0.082149 | -5.178 |
| w27 | 43 | -0.045458 | -4.855 |
| w28 | 42 | -0.051485 | -18.11 |
| w29 | 52 | -0.005996 | -14.885 |
| w30 | 39 | -0.154386 | -32.684 |
| w31 | 38 | 0.023859 | -6.663 |
| w32 | 50 | 0.099987 | 8.541 |

- GRTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 49 | 0.065754 | -8.294 |
| w20 | 38 | 0.06745 | -1.003 |
| w21 | 47 | 0.010457 | -15.915 |
| w22 | 43 | 0.170908 | 49.698 |
| w23 | 46 | -0.068257 | -22.956 |
| w24 | 44 | 0.073772 | 22.682 |
| w25 | 55 | -0.009463 | -1.098 |
| w26 | 53 | 0.037764 | -14.173 |
| w27 | 48 | -0.106202 | -17.459 |
| w28 | 53 | 0.04764 | -9.407 |
| w29 | 49 | -0.057102 | -17.273 |
| w30 | 53 | -0.00657 | -29.517 |
| w31 | 50 | 0.035759 | -9.576 |
| w32 | 65 | -0.002114 | -28.358 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 55 | 0.038746 | 0.984 |
| w30 | 52 | -0.007524 | -3.045 |
| w31 | 53 | -0.042499 | -8.598 |
| w32 | 52 | 0.029599 | 6.526 |

- DOGEUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 31 | 0.06325 | 50.943 |
| w17 | 46 | 0.108783 | 15.543 |
| w18 | 46 | 0.131164 | 11.767 |
| w19 | 50 | 0.081424 | 8.009 |
| w20 | 44 | 0.116329 | 1.898 |
| w21 | 48 | 0.010789 | 5.28 |
| w22 | 42 | 0.089092 | 18.227 |
| w23 | 42 | 0.063817 | 1.02 |
| w24 | 36 | 0.109215 | 26.99 |
| w25 | 40 | -0.043215 | -4.343 |
| w26 | 53 | -0.081877 | -19.9 |
| w27 | 41 | -0.116326 | 1.628 |
| w28 | 50 | 0.048977 | -3.952 |
| w29 | 46 | -0.032558 | -5.149 |
| w30 | 53 | -0.005026 | -14.772 |
| w31 | 49 | 0.016112 | -2.682 |
| w32 | 45 | -0.124928 | -34.09 |

- PEPEUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25 (the coin's history is shorter than the plan's warm-up: 302 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 51 | -0.055506 | -11.951 |
| w27 | 47 | -0.073149 | -2.243 |
| w28 | 52 | 0.101548 | 1.484 |
| w29 | 53 | -0.138711 | -21.542 |
| w30 | 44 | -0.003967 | -22.074 |
| w31 | 51 | 0.046567 | 2.659 |
| w32 | 54 | -0.122167 | -34.041 |

