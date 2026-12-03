# Backtest of 020-01_resistance-retest-turns-down.d3_nearness-to-90-day-high_1d

- Plan: `../../../../../03_test_plan/night3_levels_run/plans/020-01_resistance-retest-turns-down.d3_nearness-to-90-day-high_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 23 | -0.026424 | 1.958 |
| w2 | 30 | 0.177278 | 68.392 |
| w3 | 35 | -0.029169 | 97.09 |
| w4 | 32 | 0.003005 | -16.841 |
| w5 | 40 | 0.049182 | 88.883 |
| w6 | 38 | 0.119654 | 106.157 |
| w7 | 7 | 0.064827 | 10.683 |
| w8 | 18 | -0.142781 | -21.724 |
| w9 | 13 | -0.055702 | -48.033 |
| w10 | 16 | 0.098838 | 70.862 |
| w11 | 34 | 0.095061 | 53.074 |
| w12 | 9 | -0.105539 | -16.028 |
| w13 | 18 | -0.001728 | 25.044 |
| w14 | 35 | -0.121949 | 17.388 |
| w15 | 39 | 0.069728 | 119.333 |
| w16 | 27 | 0.013492 | 46.755 |
| w17 | 12 | 0.076914 | 8.393 |
| w18 | 22 | 0.050266 | 2.719 |
| w19 | 17 | -0.023009 | -12.383 |
| w20 | 11 | 0.023766 | -26.179 |
| w21 | 17 | -0.122929 | -22.546 |
| w22 | 48 | -0.082004 | 73.079 |
| w23 | 25 | -0.059998 | -12.592 |
| w24 | 37 | 0.046139 | 88.676 |
| w25 | 35 | 0.070408 | 43.24 |
| w26 | 28 | -0.217351 | -20.314 |
| w27 | 44 | -0.020568 | 72.223 |
| w28 | 16 | -0.11759 | -7.418 |
| w29 | 45 | 0.044297 | 7.998 |
| w30 | 12 | -0.071032 | -15.907 |
| w31 | 18 | -0.074259 | -26.923 |
| w32 | 18 | 0.116987 | 20.913 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 27 | -0.006342 | 18.277 |
| w2 | 23 | 0.126073 | 29.088 |
| w3 | 31 | -0.152786 | -10.618 |
| w4 | 32 | 0.069915 | 51.862 |
| w5 | 26 | 0.128421 | 62.604 |
| w6 | 17 | 0.212229 | 85.476 |
| w7 | 7 | -0.005864 | -2.483 |
| w8 | 8 | -0.100418 | -26.058 |
| w9 | 13 | -0.065558 | -38.018 |
| w10 | 32 | 0.048267 | 57.014 |
| w11 | 31 | 0.039928 | 4.062 |
| w12 | 13 | -0.102647 | -25.231 |
| w13 | 16 | 0.084639 | 44.109 |
| w14 | 43 | -0.009006 | 28.231 |
| w15 | 28 | 0.008424 | 30.77 |
| w16 | 26 | 0.043713 | 25.442 |
| w17 | 14 | 0.040331 | -0.232 |
| w18 | 15 | 0.06762 | 1.696 |
| w19 | 14 | -0.018081 | -19.867 |
| w20 | 11 | -0.036278 | -29.17 |
| w21 | 31 | -0.117021 | -2.147 |
| w22 | 33 | -0.132098 | -14.539 |
| w23 | 24 | -0.077378 | -17.341 |
| w24 | 16 | -0.036338 | 7.202 |
| w25 | 35 | -0.113325 | -3.656 |
| w26 | 15 | -0.062627 | -17.759 |
| w27 | 48 | -0.056499 | 50.439 |
| w28 | 17 | -0.301472 | -23.804 |
| w29 | 27 | -0.020973 | 23.104 |
| w30 | 10 | -0.318892 | -19.132 |
| w31 | 12 | 0.002645 | -24.446 |
| w32 | 14 | 0.028802 | -8.42 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 224 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 14 | 0.138878 | 12.875 |
| w8 | 13 | -0.110738 | -31.656 |
| w9 | 19 | 0.066955 | 6.339 |
| w10 | 22 | -0.019132 | -8.944 |
| w11 | 29 | -0.019378 | 3.648 |
| w12 | 11 | 0.014292 | -12.484 |
| w13 | 9 | 0.048377 | 18.412 |
| w14 | 30 | 0.083186 | 53.427 |
| w15 | 18 | 0.276468 | 130.537 |
| w16 | 23 | 0.031986 | 70.188 |
| w17 | 15 | 0.055489 | 13.645 |
| w18 | 13 | -0.103823 | -16.287 |
| w19 | 26 | -0.056628 | -22.783 |
| w21 | 22 | 0.094832 | 34.893 |
| w22 | 34 | -0.160328 | 12.671 |
| w23 | 27 | -0.074621 | 20.295 |
| w24 | 20 | 0.019897 | 28.011 |
| w25 | 21 | 0.010067 | -3.553 |
| w26 | 22 | 0.008977 | 12.989 |
| w27 | 26 | 0.408413 | 260.909 |
| w28 | 14 | -0.023063 | -1.667 |
| w29 | 24 | 0.068762 | 41.71 |
| w30 | 6 | -0.121745 | -13.821 |
| w31 | 13 | -0.137924 | -25.207 |
| w32 | 15 | 0.032678 | -2.063 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 9 | 0.026506 | -13.658 |
| w9 | 11 | 0.00449 | -32.829 |
| w10 | 21 | 0.141181 | 73.461 |
| w11 | 20 | -0.071014 | -8.398 |
| w12 | 15 | -0.038858 | -12.64 |
| w13 | 15 | 0.098469 | 58.703 |
| w14 | 35 | -0.027517 | 2.867 |
| w15 | 22 | -0.016885 | 7.093 |
| w16 | 25 | 0.113075 | 51.292 |
| w17 | 13 | -0.04618 | -3.341 |
| w18 | 10 | -0.041532 | -15.24 |
| w19 | 14 | -0.018486 | -24.014 |
| w20 | 13 | -0.019491 | -25.866 |
| w21 | 24 | -0.217356 | -21.806 |
| w22 | 26 | 0.064579 | 26.735 |
| w23 | 20 | 0.291543 | 78.99 |
| w24 | 29 | -0.158692 | -8.429 |
| w25 | 39 | 0.119612 | 56.649 |
| w26 | 17 | -0.028813 | -10.985 |
| w27 | 28 | 0.065199 | 37.74 |
| w28 | 11 | 0.025519 | 1.457 |
| w29 | 50 | -0.092949 | 18.681 |
| w30 | 31 | -0.124447 | -11.936 |
| w31 | 16 | 0.000549 | -9.144 |
| w32 | 12 | 0.00249 | -27.906 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 13 | -0.018851 | -2.376 |
| w3 | 14 | 0.028053 | -25.131 |
| w4 | 33 | 0.038516 | 310.152 |
| w5 | 23 | 0.237816 | 108.887 |
| w6 | 26 | 0.054928 | 63.055 |
| w7 | 11 | 0.212124 | 25.343 |
| w8 | 18 | -0.070908 | -30.104 |
| w9 | 7 | -0.126316 | -33.209 |
| w10 | 25 | -0.03721 | 10.729 |
| w11 | 31 | 0.102105 | 29.63 |
| w12 | 18 | -0.085394 | -22.101 |
| w13 | 12 | 0.051249 | 69.649 |
| w14 | 43 | 0.038911 | 99.634 |
| w15 | 34 | -0.010794 | 0.578 |
| w16 | 46 | -0.009368 | 110.112 |
| w17 | 13 | 0.046419 | 25.692 |
| w18 | 39 | -0.072126 | -6.763 |
| w19 | 12 | 0.00873 | -11.371 |
| w20 | 13 | 0.011881 | -22.246 |
| w21 | 12 | -0.146037 | -16.276 |
| w22 | 48 | -0.074302 | 36.652 |
| w23 | 15 | -0.132679 | -20.731 |
| w24 | 30 | -0.042924 | 36.087 |
| w25 | 35 | 0.109033 | 41.306 |
| w26 | 19 | -0.168937 | -27.018 |
| w27 | 25 | 0.054442 | 39.453 |
| w28 | 4 | 0.042346 | -5.12 |
| w29 | 30 | 0.015421 | 94.229 |
| w30 | 9 | -0.111252 | -10.032 |
| w31 | 14 | -0.142818 | -24.247 |
| w32 | 13 | 0.074354 | 19.893 |

- ADAUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 21 | -0.034758 | -19.885 |
| w13 | 15 | 0.086305 | 64.538 |
| w14 | 42 | 0.071417 | 73.386 |
| w15 | 28 | 0.043496 | 22.037 |
| w16 | 36 | 0.12518 | 97.383 |
| w17 | 17 | 0.023099 | 45.227 |
| w18 | 7 | -0.076785 | -18.333 |
| w19 | 15 | -0.119362 | -26.069 |
| w20 | 12 | -0.068097 | -27.726 |
| w21 | 15 | -0.052971 | -27.677 |
| w22 | 29 | -0.048264 | 25.476 |
| w23 | 8 | -0.095225 | -16.544 |
| w24 | 34 | 0.083849 | 188.927 |
| w25 | 19 | -0.016305 | -11.227 |
| w26 | 21 | -0.045124 | -20.39 |
| w27 | 35 | 0.208231 | 154.632 |
| w28 | 5 | -0.154888 | -9.829 |
| w29 | 27 | -0.053454 | 5.882 |
| w30 | 12 | -0.049853 | -14.187 |
| w31 | 14 | -0.195296 | -21.316 |
| w32 | 13 | -0.026823 | -18.29 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 18 | -0.063372 | -31.516 |
| w14 | 35 | 0.027462 | 89.987 |
| w15 | 14 | 0.017669 | 4.961 |
| w16 | 28 | 0.117895 | 62.083 |
| w17 | 18 | 0.043844 | 14.58 |
| w18 | 19 | -0.132895 | -0.44 |
| w19 | 18 | -0.084028 | -18.509 |
| w20 | 14 | 0.04953 | -7.313 |
| w21 | 13 | -0.0179 | -8.036 |
| w22 | 27 | -0.044935 | 3.405 |
| w23 | 14 | -0.133435 | -32.392 |
| w24 | 33 | -0.154578 | 30.418 |
| w25 | 20 | -0.026116 | -11.469 |
| w26 | 8 | -0.07013 | -31.225 |
| w27 | 24 | 0.169892 | 69.736 |
| w28 | 11 | 0.031276 | -5.394 |
| w29 | 31 | -0.135568 | -17.885 |
| w30 | 12 | -0.026499 | -21.779 |
| w31 | 22 | -0.186102 | -20.598 |
| w32 | 22 | -0.0414 | -19.347 |

- ALGOUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 29 | 0.134511 | 59.209 |
| w17 | 19 | -0.063466 | -2.908 |
| w18 | 12 | 0.000656 | 18.862 |
| w19 | 10 | -0.134885 | -36.311 |
| w20 | 11 | -0.122752 | -33.072 |
| w21 | 18 | 0.07092 | -4.59 |
| w22 | 18 | -0.125583 | -17.024 |
| w23 | 7 | -0.052798 | -29.915 |
| w24 | 36 | -0.090516 | 100.628 |
| w25 | 12 | -0.011119 | -9.2 |
| w26 | 10 | -0.042706 | -16.588 |
| w27 | 37 | 0.115554 | 130.598 |
| w28 | 7 | 0.044757 | -2.579 |
| w29 | 26 | 0.025779 | 15.428 |
| w30 | 3 | -0.115445 | -19.211 |
| w31 | 20 | -0.101622 | -16.286 |
| w32 | 17 | 0.019485 | -11.969 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 40 | 0.044536 | 94.302 |
| w17 | 10 | 0.071343 | 12.981 |
| w18 | 16 | -0.140141 | -27.774 |
| w19 | 15 | -0.009245 | -12.685 |
| w20 | 23 | -0.087535 | -5.686 |
| w21 | 25 | -0.127255 | -25.881 |
| w22 | 24 | -0.02769 | 19.758 |
| w23 | 35 | -0.076492 | 1.4 |
| w24 | 44 | -0.050778 | 39.284 |
| w25 | 31 | 0.12453 | 23.263 |
| w26 | 31 | 0.086244 | 55.827 |
| w27 | 35 | 0.153519 | 152.413 |
| w28 | 8 | 0.03075 | 5.826 |
| w29 | 56 | -0.00455 | 42.595 |
| w30 | 7 | 0.005058 | -6.258 |
| w31 | 26 | -0.077079 | 16.496 |
| w32 | 20 | 0.119067 | 12.678 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 12 | 0.045468 | -7.764 |
| w18 | 30 | -0.064419 | -5.017 |
| w19 | 16 | -0.000142 | -23.889 |
| w20 | 11 | -0.038851 | -27.259 |
| w21 | 13 | -0.135562 | -26.842 |
| w22 | 19 | 0.002927 | 24.961 |
| w23 | 21 | -0.074931 | -26.167 |
| w24 | 31 | -0.008345 | 57.235 |
| w25 | 13 | 0.004048 | -10.421 |
| w26 | 16 | -0.07227 | -27.055 |
| w27 | 23 | 0.210342 | 92.28 |
| w28 | 6 | 0.054462 | -1.922 |
| w29 | 26 | -0.081348 | -12.836 |
| w30 | 14 | 0.018314 | -19.613 |
| w31 | 15 | -0.1377 | -23.664 |
| w32 | 11 | -0.040754 | -21.75 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 8 | -0.120785 | -21.842 |
| w22 | 23 | -0.012013 | 20.195 |
| w23 | 13 | -0.130227 | -30.612 |
| w24 | 27 | 0.195065 | 212.63 |
| w25 | 16 | -0.026262 | -4.709 |
| w26 | 13 | -0.045869 | -14.539 |
| w27 | 42 | 0.022278 | 51.267 |
| w28 | 6 | 0.081406 | -0.741 |
| w29 | 40 | -0.143329 | -12.431 |
| w30 | 13 | 0.199442 | 16.668 |
| w31 | 16 | -0.199302 | -29.426 |
| w32 | 17 | -0.015607 | -17.795 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 12 | -0.080685 | -27.649 |
| w24 | 31 | 0.003486 | 151.551 |
| w25 | 14 | 0.039312 | 27.996 |
| w26 | 12 | -0.261611 | -16.6 |
| w27 | 24 | 0.074092 | 25.197 |
| w28 | 5 | 0.054131 | -6.485 |
| w29 | 37 | -0.135522 | -17.022 |
| w30 | 25 | -0.033742 | -12.852 |
| w31 | 17 | 0.011315 | -9.417 |
| w32 | 16 | 0.132847 | 67.17 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 29 | -0.034852 | 13.106 |
| w26 | 14 | -0.004998 | -4.18 |
| w27 | 38 | 0.058905 | 109.506 |
| w28 | 13 | 0.129686 | 11.255 |
| w29 | 31 | -0.077901 | -13.338 |
| w30 | 8 | -0.104317 | -17.21 |
| w31 | 13 | -0.226473 | -23.966 |
| w32 | 14 | 0.086005 | 15.541 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 33 | 0.065874 | 42.298 |
| w7 | 13 | 0.055228 | 0.453 |
| w8 | 15 | -0.167624 | -23.883 |
| w9 | 11 | -0.097735 | -41.167 |
| w10 | 20 | 0.12739 | 31.632 |
| w11 | 30 | 0.033856 | 10.106 |
| w12 | 13 | -0.050186 | -24.958 |
| w13 | 21 | 0.138611 | 85.259 |
| w14 | 33 | 0.035075 | 48.977 |
| w15 | 22 | -0.012432 | -3.855 |
| w16 | 31 | 0.14515 | 74.492 |
| w17 | 15 | 0.015586 | -8.502 |
| w18 | 25 | -0.051854 | -2.692 |
| w19 | 13 | 0.174698 | 30.83 |
| w20 | 12 | 0.046432 | -10.34 |
| w21 | 17 | -0.119328 | -25.82 |
| w22 | 25 | -0.036611 | -10.045 |
| w23 | 21 | -0.108335 | -29.534 |
| w24 | 31 | -0.00681 | 11.228 |
| w25 | 10 | -0.075336 | -9.529 |
| w26 | 29 | 0.148607 | 37.074 |
| w27 | 21 | -0.035497 | 8.179 |
| w28 | 11 | 0.045164 | -1.478 |
| w29 | 20 | 0.038494 | 8.702 |
| w30 | 32 | 0.13644 | 255.413 |
| w31 | 6 | 0.095362 | 14.005 |
| w32 | 23 | 0.07073 | 52.977 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 18 | 0.168369 | 81.733 |
| w7 | 9 | -0.006249 | -1.075 |
| w8 | 8 | -0.074873 | -20.345 |
| w9 | 17 | 0.00983 | -35.864 |
| w10 | 22 | 0.02284 | 29.985 |
| w11 | 26 | 0.088051 | 20.971 |
| w12 | 10 | -0.101624 | -23.519 |
| w13 | 12 | 0.094469 | 67.952 |
| w14 | 49 | -0.08411 | 30.647 |
| w15 | 45 | -0.106081 | 4.31 |
| w16 | 30 | 0.006552 | 23.896 |
| w17 | 11 | 0.016487 | 0.536 |
| w18 | 15 | -0.182726 | -22.491 |
| w19 | 21 | 0.048051 | -3.05 |
| w20 | 12 | -0.013696 | -10.985 |
| w21 | 28 | -0.214891 | -21.75 |
| w22 | 18 | 0.03511 | 7.385 |
| w23 | 34 | -0.014273 | -13.505 |
| w24 | 41 | -0.102685 | 6.095 |
| w25 | 12 | -0.195559 | -24.576 |
| w26 | 23 | 0.006664 | 18.725 |
| w27 | 27 | -0.095546 | -2.155 |
| w28 | 43 | -0.041854 | 17.915 |
| w29 | 18 | 0.207124 | 38.963 |
| w30 | 40 | -0.08263 | 24.256 |
| w31 | 9 | 0.223416 | 52.423 |
| w32 | 28 | -0.01264 | 32.351 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 18 | -0.061971 | -7.63 |
| w18 | 43 | -0.108481 | 7.277 |
| w19 | 9 | -0.041574 | -22.631 |
| w20 | 19 | -0.143516 | -23.099 |
| w21 | 10 | -0.174138 | -18.149 |
| w22 | 20 | 0.058935 | 25.022 |
| w23 | 14 | -0.144259 | -31.549 |
| w24 | 25 | -0.029301 | 20.201 |
| w25 | 11 | -0.015121 | 4.143 |
| w26 | 9 | -0.027661 | -10.555 |
| w27 | 35 | 0.131865 | 135.455 |
| w28 | 8 | 0.128025 | 15.462 |
| w29 | 28 | -0.035646 | -5.227 |
| w30 | 4 | -0.029636 | -9.365 |
| w31 | 12 | -0.124589 | -27.929 |
| w32 | 22 | -0.005377 | 25.38 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.115278 | -20.876 |
| w19 | 15 | -0.12209 | -20.473 |
| w20 | 11 | -0.002173 | -9.595 |
| w21 | 10 | -0.185882 | -18.485 |
| w22 | 24 | -0.024026 | 15.163 |
| w23 | 28 | -0.087514 | -18.253 |
| w24 | 37 | -0.030616 | 44.964 |
| w25 | 17 | -0.07102 | -6.329 |
| w26 | 24 | 0.037146 | 29.516 |
| w27 | 41 | -0.01916 | 26.2 |
| w28 | 6 | -0.00858 | -7.407 |
| w29 | 39 | -0.030325 | 21.02 |
| w30 | 7 | -0.072605 | -11.954 |
| w31 | 16 | -0.23499 | -24.589 |
| w32 | 23 | 0.020307 | 27.899 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 11 | 0.041923 | -18.185 |
| w21 | 29 | 0.023344 | -5.226 |
| w22 | 38 | 0.026778 | 77.444 |
| w23 | 10 | -0.088532 | -10.182 |
| w24 | 31 | 0.166022 | 257.361 |
| w25 | 16 | -0.1505 | -15.744 |
| w26 | 18 | -0.092193 | -19.587 |
| w27 | 42 | -0.003602 | 5.848 |
| w28 | 5 | 0.056429 | -4.974 |
| w29 | 37 | -0.068723 | 0.302 |
| w30 | 7 | -0.07431 | -13.84 |
| w31 | 13 | -0.088347 | -16.068 |
| w32 | 16 | 0.093746 | 43.11 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 23 | 0.026869 | 30.247 |
| w23 | 24 | -0.156349 | -20.347 |
| w24 | 24 | -0.088706 | 50.522 |
| w25 | 15 | -0.047944 | -13.953 |
| w26 | 13 | -0.162584 | -24.012 |
| w27 | 28 | 0.015133 | 29.895 |
| w28 | 4 | -0.102007 | -17.836 |
| w29 | 32 | -0.061023 | 9.682 |
| w30 | 5 | -0.046086 | -6.094 |
| w31 | 10 | -0.125261 | -26.578 |
| w32 | 26 | -0.092511 | -9.276 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 5 | 0.032771 | 0.336 |
| w29 | 35 | -0.151056 | -11.153 |
| w30 | 13 | -0.015813 | -16.862 |
| w31 | 11 | -0.041717 | -20.498 |
| w32 | 28 | 0.017949 | 38.726 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | 0.066111 | -3.522 |
| w19 | 14 | -0.097149 | -35.293 |
| w20 | 10 | -0.026019 | -18.506 |
| w21 | 11 | -0.156125 | -27.187 |
| w22 | 18 | 0.091417 | 55.518 |
| w23 | 18 | -0.026799 | -29.0 |
| w24 | 25 | -0.114984 | 52.865 |
| w25 | 17 | 0.035867 | -11.457 |
| w26 | 14 | -0.063484 | -19.289 |
| w27 | 35 | 0.106478 | 54.929 |
| w28 | 5 | 0.055079 | -3.723 |
| w29 | 32 | -0.166132 | -26.999 |
| w30 | 13 | -0.06557 | -17.639 |
| w31 | 12 | 0.041304 | -6.767 |
| w32 | 13 | 0.090028 | 7.074 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 22 | -0.08485 | -14.837 |
| w19 | 14 | -0.015774 | -18.654 |
| w20 | 11 | -0.051003 | -27.489 |
| w21 | 10 | -0.045456 | -22.161 |
| w22 | 15 | 0.186381 | 159.659 |
| w23 | 17 | -0.113722 | -23.053 |
| w24 | 34 | 0.001838 | 75.119 |
| w25 | 20 | 0.110743 | 25.724 |
| w26 | 6 | -0.148044 | -17.912 |
| w27 | 28 | 0.136071 | 48.896 |
| w28 | 6 | 0.102869 | 1.817 |
| w29 | 27 | -0.131946 | -20.061 |
| w30 | 8 | -0.030293 | -23.308 |
| w31 | 12 | -0.117224 | -24.838 |
| w32 | 16 | 0.033839 | -11.483 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 28 | -0.054357 | -12.098 |
| w30 | 21 | -0.033121 | -7.439 |
| w31 | 16 | 0.123997 | 24.336 |
| w32 | 16 | 0.012203 | 4.313 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 26 | 0.089329 | 92.702 |
| w16 | 20 | 0.052328 | 389.712 |
| w17 | 19 | 0.064361 | 3.767 |
| w18 | 21 | -0.164309 | -24.92 |
| w19 | 16 | -0.081483 | -14.523 |
| w20 | 11 | -0.015371 | -21.508 |
| w21 | 11 | 0.24458 | 70.036 |
| w22 | 23 | -0.210615 | -16.816 |
| w23 | 18 | -0.004289 | -9.302 |
| w24 | 26 | 0.0618 | 41.756 |
| w25 | 24 | 0.111436 | 35.67 |
| w26 | 10 | -0.076505 | -11.866 |
| w27 | 34 | 0.16875 | 197.021 |
| w28 | 4 | 0.034192 | -2.985 |
| w29 | 24 | -0.024055 | 5.344 |
| w30 | 14 | 0.013134 | -11.042 |
| w31 | 15 | -0.127496 | -10.265 |
| w32 | 16 | 0.017323 | -11.497 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 224 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 18 | 0.216808 | 110.912 |
| w26 | 13 | 0.06449 | 11.508 |
| w27 | 39 | 0.046035 | 74.165 |
| w28 | 7 | 0.13805 | 5.755 |
| w29 | 21 | 0.083472 | 13.185 |
| w30 | 11 | -0.056913 | -21.341 |
| w31 | 13 | -0.124761 | -12.75 |
| w32 | 14 | 0.0147 | -3.178 |

