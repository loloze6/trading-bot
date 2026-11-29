# Backtest of 002-03_price-cross-above-long-sma.d1_above-average-drift-near-highs.e1_near-high-drift-ten-days.g1_volatility-scaled-momentum-above-average_1d

- Plan: `../../../../../03_test_plan/demo_run/plans/002-03_price-cross-above-long-sma.d1_above-average-drift-near-highs.e1_near-high-drift-ten-days.g1_volatility-scaled-momentum-above-average_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 43 | 0.069243 | 14.501 |
| w2 | 30 | 0.070246 | 45.236 |
| w3 | 60 | -0.015693 | 65.012 |
| w4 | 37 | 0.001174 | 7.975 |
| w5 | 41 | 0.0134 | 57.237 |
| w6 | 45 | 0.102357 | 99.527 |
| w7 | 13 | -0.048371 | -6.006 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | -0.031986 | 0.643 |
| w11 | 35 | 0.090852 | 62.902 |
| w12 | 16 | 0.009839 | -1.352 |
| w13 | 16 | -0.033785 | -1.162 |
| w14 | 43 | 0.041118 | 23.621 |
| w15 | 51 | 0.015093 | 88.621 |
| w16 | 45 | 0.025433 | 24.063 |
| w17 | 20 | -0.110124 | -14.921 |
| w18 | 28 | 0.063847 | 6.764 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 37 | -0.057047 | 19.181 |
| w23 | 23 | 0.031392 | -2.906 |
| w24 | 33 | 0.026134 | 33.492 |
| w25 | 39 | 0.079549 | 42.277 |
| w26 | 31 | 0.009422 | 2.759 |
| w27 | 35 | 0.030117 | 33.686 |
| w28 | 21 | -0.068892 | -10.615 |
| w29 | 43 | -0.006926 | 3.725 |
| w30 | 19 | -0.001683 | -8.226 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.177284 | 25.023 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | -0.065276 | -3.93 |
| w2 | 27 | -0.041962 | -3.697 |
| w3 | 13 | -0.124057 | -17.424 |
| w4 | 43 | 0.116517 | 67.318 |
| w5 | 47 | -0.074099 | 21.311 |
| w6 | 41 | 0.115388 | 83.881 |
| w7 | 16 | -0.083897 | -13.675 |
| w8 | 5 | -0.071439 | -3.6 |
| w9 | 0 | None | 0.0 |
| w10 | 27 | -0.081137 | 0.693 |
| w11 | 40 | -0.020996 | -3.443 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.008746 | 4.915 |
| w14 | 15 | -0.00225 | 2.168 |
| w15 | 43 | -0.061905 | 4.597 |
| w16 | 45 | 0.019338 | 20.801 |
| w17 | 10 | 0.055435 | 7.33 |
| w18 | 20 | -0.116625 | -19.358 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 20 | -0.139761 | -19.173 |
| w22 | 48 | -0.000685 | 2.601 |
| w23 | 24 | -0.125588 | -25.647 |
| w24 | 4 | -0.279477 | -18.651 |
| w25 | 30 | 0.023179 | 16.827 |
| w26 | 12 | -0.06057 | -5.01 |
| w27 | 21 | 0.032162 | 13.938 |
| w28 | 17 | -0.072874 | -9.891 |
| w29 | 18 | 0.012144 | 9.282 |
| w30 | 15 | -0.163862 | -28.778 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.11818 | -10.313 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 400 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 8 | -0.119269 | -11.248 |
| w10 | 0 | None | 0.0 |
| w11 | 21 | -0.066285 | -10.831 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.039636 | 10.5 |
| w14 | 9 | 0.221567 | 48.734 |
| w15 | 26 | 0.236122 | 172.132 |
| w16 | 37 | 0.047131 | 70.009 |
| w17 | 18 | 0.092248 | 16.572 |
| w18 | 26 | -0.013532 | -6.545 |
| w19 | 0 | None | 0.0 |
| w21 | 6 | -0.151268 | -3.536 |
| w22 | 25 | -0.051351 | -3.797 |
| w23 | 25 | -0.034354 | 2.916 |
| w24 | 23 | 0.008887 | 16.178 |
| w25 | 18 | -0.049078 | -6.73 |
| w26 | 16 | -0.002725 | 1.475 |
| w27 | 33 | 0.318663 | 254.81 |
| w28 | 39 | -0.085606 | -9.331 |
| w29 | 19 | 0.117119 | 37.816 |
| w30 | 15 | -0.028045 | -7.847 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.063106 | -6.752 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 4 | -0.060261 | -3.899 |
| w11 | 38 | -0.029124 | -7.327 |
| w12 | 4 | -0.025167 | -4.094 |
| w13 | 16 | -0.034052 | -2.582 |
| w14 | 11 | 0.018945 | 1.087 |
| w15 | 31 | -0.153263 | -29.121 |
| w16 | 42 | 0.097167 | 68.357 |
| w17 | 17 | 0.016174 | 0.437 |
| w18 | 12 | -0.18764 | -21.549 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 38 | -0.127383 | -15.146 |
| w23 | 14 | 0.276225 | 69.451 |
| w24 | 36 | -0.139836 | -19.624 |
| w25 | 31 | 0.145024 | 74.305 |
| w26 | 19 | -0.120742 | -15.16 |
| w27 | 20 | -0.015799 | 2.09 |
| w28 | 9 | -0.181778 | -11.63 |
| w29 | 51 | -0.171645 | -15.707 |
| w30 | 55 | -0.221 | -32.464 |
| w31 | 14 | -0.076994 | -10.127 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 43 | 0.059056 | 126.713 |
| w5 | 41 | 0.111298 | 87.201 |
| w6 | 39 | -0.001002 | 35.593 |
| w7 | 24 | 0.019116 | 12.688 |
| w8 | 7 | 0.008966 | -0.728 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.028409 | -2.562 |
| w11 | 35 | 0.133774 | 39.216 |
| w12 | 1 | -0.022745 | -4.394 |
| w13 | 18 | 0.043935 | 36.045 |
| w14 | 47 | -0.003488 | 42.877 |
| w15 | 50 | -0.117053 | -4.929 |
| w16 | 50 | 0.024604 | 69.787 |
| w17 | 31 | 0.118536 | 51.218 |
| w18 | 42 | -0.043488 | -7.807 |
| w19 | 1 | -0.0481 | -3.032 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 38 | -0.053287 | 10.054 |
| w23 | 30 | -0.107558 | -15.713 |
| w24 | 36 | -0.085709 | 1.292 |
| w25 | 36 | 0.133913 | 57.432 |
| w26 | 14 | 0.038419 | 1.625 |
| w27 | 23 | -0.012272 | 5.742 |
| w28 | 7 | -0.0836 | -5.594 |
| w29 | 27 | 0.042322 | 48.379 |
| w30 | 16 | -0.085593 | -10.876 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.080842 | 11.467 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 14 | 0.02868 | 14.735 |
| w14 | 44 | 0.002496 | 26.31 |
| w15 | 42 | -0.047604 | 0.225 |
| w16 | 45 | 0.13697 | 91.544 |
| w17 | 46 | 0.127666 | 89.461 |
| w18 | 12 | -0.048859 | -7.792 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | -0.174548 | -14.86 |
| w23 | 8 | -0.231198 | -18.38 |
| w24 | 20 | 0.179067 | 93.361 |
| w25 | 28 | 0.053191 | 3.849 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.30149 | 125.519 |
| w28 | 20 | -0.210121 | -16.343 |
| w29 | 16 | 0.006237 | 4.33 |
| w30 | 15 | 0.014992 | -4.917 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.04 | -2.735 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 43 | -0.112365 | -16.78 |
| w16 | 51 | 0.04008 | 43.0 |
| w17 | 17 | 0.009184 | 2.896 |
| w18 | 37 | -0.035608 | -2.049 |
| w19 | 18 | -0.049151 | -9.719 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.037988 | -7.435 |
| w22 | 25 | -0.103087 | -11.297 |
| w23 | 0 | None | 0.0 |
| w24 | 28 | -0.109325 | -7.404 |
| w25 | 23 | 0.08533 | 9.246 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.009711 | 3.184 |
| w28 | 7 | -0.151863 | -3.852 |
| w29 | 13 | -0.126578 | -17.555 |
| w30 | 6 | -0.003174 | -3.407 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.025042 | -2.263 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 20 | -0.069359 | -12.865 |
| w18 | 45 | 0.008866 | 8.516 |
| w19 | 3 | -0.048706 | -4.359 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.161886 | -20.202 |
| w22 | 2 | -0.200653 | -4.32 |
| w23 | 0 | None | 0.0 |
| w24 | 25 | 0.017333 | 23.399 |
| w25 | 27 | 0.1109 | 17.906 |
| w26 | 0 | -0.122603 | 0.0 |
| w27 | 12 | 0.245413 | 109.442 |
| w28 | 12 | -0.192465 | -8.184 |
| w29 | 11 | -0.015986 | -1.539 |
| w30 | 14 | -0.148668 | -15.145 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.179026 | -17.434 |

- TRXUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 21 | 0.003079 | -0.676 |
| w18 | 39 | -0.141763 | -22.646 |
| w19 | 0 | None | 0.0 |
| w20 | 32 | -0.232449 | -26.636 |
| w21 | 0 | None | 0.0 |
| w22 | 36 | -0.284034 | -36.959 |
| w23 | 43 | -0.038455 | -3.981 |
| w24 | 62 | -0.099577 | 22.278 |
| w25 | 35 | 0.094412 | 27.806 |
| w26 | 40 | 0.068919 | 36.308 |
| w27 | 41 | -0.032884 | 43.387 |
| w28 | 43 | -0.114085 | -18.222 |
| w29 | 54 | -0.053098 | 18.895 |
| w30 | 16 | -0.031452 | -4.641 |
| w31 | 26 | -0.10979 | -7.105 |
| w32 | 49 | -0.00734 | -1.21 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 1 | -0.072897 | -0.91 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 35 | -0.323938 | -30.836 |
| w23 | 0 | None | 0.0 |
| w24 | 27 | -0.019249 | 15.798 |
| w25 | 30 | 0.125092 | 18.159 |
| w26 | 5 | -0.081881 | -7.257 |
| w27 | 17 | 0.035063 | 5.83 |
| w28 | 3 | -0.22543 | -3.815 |
| w29 | 1 | -0.156731 | -6.48 |
| w30 | 18 | -0.001878 | -8.518 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 1 | -0.053533 | -0.302 |
| w24 | 23 | 0.237835 | 106.297 |
| w25 | 28 | -0.010106 | -3.393 |
| w26 | 9 | -0.091728 | -9.266 |
| w27 | 24 | 0.041246 | 17.848 |
| w28 | 5 | -0.168357 | -6.603 |
| w29 | 14 | -0.081675 | -10.361 |
| w30 | 9 | 0.095057 | 6.636 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 32 | -0.124276 | -4.318 |
| w25 | 46 | -0.023613 | 12.522 |
| w26 | 22 | -0.027045 | -7.425 |
| w27 | 17 | -0.01217 | 0.76 |
| w28 | 7 | -0.141346 | -5.973 |
| w29 | 6 | -0.150848 | -13.728 |
| w30 | 20 | -0.022321 | -6.845 |
| w31 | 0 | None | 0.0 |
| w32 | 29 | -0.015402 | 12.412 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 37 | 0.016831 | 42.443 |
| w28 | 14 | -0.031537 | -4.238 |
| w29 | 21 | -0.050305 | -5.425 |
| w30 | 15 | -0.016411 | -10.413 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 17 | -0.10465 | -8.215 |
| w8 | 1 | -0.211954 | -6.089 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 24 | 0.04013 | 4.894 |
| w12 | 0 | None | 0.0 |
| w13 | 23 | -0.079739 | -6.661 |
| w14 | 48 | -0.025683 | 15.019 |
| w15 | 37 | -0.135016 | -24.258 |
| w16 | 34 | 0.100806 | 65.166 |
| w17 | 13 | -0.002929 | -3.072 |
| w18 | 24 | -0.212142 | -30.586 |
| w19 | 17 | -0.043592 | -3.579 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | -0.167033 | -20.838 |
| w25 | 21 | 0.008721 | -3.279 |
| w26 | 28 | 0.013259 | 8.616 |
| w27 | 45 | -0.056753 | 8.259 |
| w28 | 1 | -0.191788 | -1.679 |
| w29 | 35 | -0.164922 | -22.786 |
| w30 | 49 | 0.141706 | 155.439 |
| w31 | 8 | -0.096886 | -11.816 |
| w32 | 41 | 0.039021 | 47.644 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.120578 | -12.049 |
| w11 | 43 | -0.002371 | 2.689 |
| w12 | 3 | -0.110748 | -5.437 |
| w13 | 26 | -0.035263 | 2.311 |
| w14 | 39 | -0.052706 | 18.12 |
| w15 | 52 | -0.103035 | -3.917 |
| w16 | 47 | 0.035623 | 51.708 |
| w17 | 32 | -0.064665 | -13.735 |
| w18 | 10 | -0.151237 | -14.332 |
| w19 | 25 | -0.12247 | -16.378 |
| w20 | 3 | -0.130092 | -3.643 |
| w21 | 7 | -0.024139 | -2.285 |
| w22 | 41 | -0.05353 | -11.75 |
| w23 | 12 | 0.06479 | 3.745 |
| w24 | 38 | -0.077369 | -9.07 |
| w25 | 9 | -0.119359 | -23.493 |
| w26 | 28 | 0.045395 | 14.726 |
| w27 | 46 | -0.047772 | -11.806 |
| w28 | 53 | -0.02887 | 14.065 |
| w29 | 35 | 0.070088 | 15.815 |
| w30 | 49 | -0.201998 | -17.023 |
| w31 | 9 | 0.003009 | -4.548 |
| w32 | 25 | 0.095014 | 46.091 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | -0.12278 | -8.055 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | -0.162308 | -14.69 |
| w23 | 5 | -0.086736 | -5.677 |
| w24 | 14 | -0.234043 | -18.57 |
| w25 | 22 | 0.104115 | 13.53 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.242267 | 98.934 |
| w28 | 18 | -0.083838 | -10.393 |
| w29 | 27 | 0.128338 | 28.872 |
| w30 | 15 | -0.084393 | -11.865 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.008508 | 5.817 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.111085 | -7.762 |
| w22 | 33 | -0.108869 | -10.361 |
| w23 | 14 | -0.053376 | -5.982 |
| w24 | 44 | -0.059366 | 10.188 |
| w25 | 28 | 0.000795 | -4.409 |
| w26 | 25 | -0.104446 | -9.316 |
| w27 | 42 | -0.002646 | 24.797 |
| w28 | 10 | -0.038358 | -4.723 |
| w29 | 56 | -0.201916 | -16.601 |
| w30 | 7 | -0.024004 | -4.345 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.145792 | 25.759 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 38 | -0.017792 | 74.039 |
| w23 | 32 | -0.019624 | -5.68 |
| w24 | 49 | 0.117896 | 156.316 |
| w25 | 29 | -0.093574 | -16.394 |
| w26 | 0 | None | 0.0 |
| w27 | 22 | -0.009168 | 0.699 |
| w28 | 7 | -0.177756 | -9.393 |
| w29 | 10 | 0.000951 | 1.492 |
| w30 | 15 | -0.003699 | -7.539 |
| w31 | 0 | None | 0.0 |
| w32 | 38 | -0.081142 | -3.791 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 27 | -0.124346 | -13.426 |
| w25 | 37 | -0.114913 | -21.168 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.021101 | 7.643 |
| w28 | 20 | -0.09994 | -10.783 |
| w29 | 7 | -0.059194 | -5.705 |
| w30 | 13 | -0.06267 | -5.749 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.0208 | -3.65 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 10 | 0.043484 | -2.832 |
| w31 | 0 | None | 0.0 |
| w32 | 28 | -0.22831 | -29.87 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 31 | -0.195547 | -18.498 |
| w23 | 2 | -0.02413 | -0.163 |
| w24 | 26 | -0.037085 | 10.095 |
| w25 | 27 | 0.094977 | 18.14 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | 0.012043 | -0.289 |
| w28 | 6 | -0.153068 | -4.819 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.189358 | -9.795 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.145328 | -6.115 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 38 | 0.003739 | 26.213 |
| w23 | 14 | -0.216487 | -19.839 |
| w24 | 35 | -0.094831 | 1.82 |
| w25 | 31 | 0.124836 | 42.517 |
| w26 | 21 | -0.062964 | -8.508 |
| w27 | 18 | -0.049014 | -4.991 |
| w28 | 5 | -0.168691 | -4.725 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.033989 | -8.81 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 22 | -0.110532 | -15.031 |
| w31 | 6 | 0.044732 | 2.488 |
| w32 | 13 | -0.044881 | -10.523 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 28 | 0.011895 | 2.892 |
| w18 | 4 | -0.150552 | -7.408 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 12 | 0.067461 | 28.583 |
| w22 | 32 | -0.10575 | -12.451 |
| w23 | 8 | -0.117471 | -11.025 |
| w24 | 30 | -0.151347 | -22.541 |
| w25 | 33 | 0.170287 | 89.586 |
| w26 | 19 | -0.07741 | -9.106 |
| w27 | 24 | 0.18696 | 83.537 |
| w28 | 15 | -0.170816 | -12.887 |
| w29 | 10 | -0.044342 | -5.212 |
| w30 | 10 | 0.029275 | -4.251 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.151214 | -14.746 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 400 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 31 | 0.134327 | 52.902 |
| w28 | 5 | -0.103253 | -4.802 |
| w29 | 20 | -0.085559 | -12.078 |
| w30 | 10 | 0.034435 | -0.74 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.11615 | -11.434 |

