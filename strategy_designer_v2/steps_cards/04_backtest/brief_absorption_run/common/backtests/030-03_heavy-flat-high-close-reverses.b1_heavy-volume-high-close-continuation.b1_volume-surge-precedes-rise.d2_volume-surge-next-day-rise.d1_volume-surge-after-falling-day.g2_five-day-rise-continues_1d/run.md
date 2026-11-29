# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g2_five-day-rise-continues_1d

- Plan: `../../../../../03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g2_five-day-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 34 | 0.104934 | 62.781 |
| w3 | 49 | 0.000107 | 47.161 |
| w4 | 48 | -0.006946 | 3.467 |
| w5 | 47 | -0.033641 | 59.263 |
| w6 | 55 | 0.102058 | 69.817 |
| w7 | 35 | 0.035714 | 6.847 |
| w8 | 29 | 0.064961 | 2.083 |
| w9 | 20 | -0.033587 | -12.993 |
| w10 | 39 | -0.013538 | 10.048 |
| w11 | 39 | 0.058645 | 66.767 |
| w12 | 25 | -0.035989 | -14.018 |
| w13 | 57 | -0.024489 | 4.84 |
| w14 | 38 | -0.015815 | 12.53 |
| w15 | 51 | 0.046789 | 50.462 |
| w16 | 47 | 0.103729 | 66.408 |
| w17 | 44 | 0.008406 | -11.859 |
| w18 | 36 | 0.090488 | -2.555 |
| w19 | 36 | -0.056529 | -2.849 |
| w20 | 41 | 0.000604 | -13.825 |
| w21 | 44 | -0.11876 | -16.644 |
| w22 | 38 | 0.074371 | 69.683 |
| w23 | 31 | -0.023521 | -9.792 |
| w24 | 55 | 0.081349 | 66.799 |
| w25 | 42 | 0.072702 | 47.116 |
| w26 | 46 | 0.004407 | 1.455 |
| w27 | 54 | 0.036598 | 35.411 |
| w28 | 45 | -0.077608 | -9.184 |
| w29 | 42 | -0.093821 | -5.077 |
| w30 | 42 | 0.053616 | -1.524 |
| w31 | 42 | -0.078086 | -13.498 |
| w32 | 34 | 0.17349 | 31.792 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 3 | -0.136164 | -3.674 |
| w4 | 34 | -0.002124 | 44.008 |
| w5 | 42 | -0.039081 | 21.344 |
| w6 | 36 | 0.121285 | 31.653 |
| w7 | 25 | -0.01674 | 5.043 |
| w8 | 25 | -0.014098 | -6.273 |
| w9 | 31 | -0.014031 | -16.194 |
| w10 | 34 | -0.072852 | 4.408 |
| w11 | 37 | 0.070904 | 8.821 |
| w12 | 31 | -0.083925 | -18.147 |
| w13 | 51 | -0.031824 | 7.585 |
| w14 | 34 | 0.034938 | 14.72 |
| w15 | 43 | -0.021608 | -2.516 |
| w16 | 53 | 0.003543 | 31.52 |
| w17 | 35 | 0.007139 | 14.654 |
| w18 | 36 | -0.018504 | -10.411 |
| w19 | 35 | 0.003546 | 3.342 |
| w20 | 34 | -0.078526 | -20.737 |
| w21 | 40 | -0.077807 | -3.362 |
| w22 | 54 | -0.108618 | -9.519 |
| w23 | 28 | 0.019251 | 2.142 |
| w24 | 40 | -0.178372 | -11.846 |
| w25 | 41 | 0.026642 | 19.068 |
| w26 | 30 | 0.036944 | 0.901 |
| w27 | 51 | -0.00826 | 27.102 |
| w28 | 41 | -0.012715 | -13.698 |
| w29 | 45 | -0.034976 | 4.444 |
| w30 | 31 | -0.132313 | -15.802 |
| w31 | 38 | -0.114602 | -15.137 |
| w32 | 31 | 0.069169 | 8.207 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 924 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 47 | -0.081124 | -5.933 |
| w14 | 36 | 0.217248 | 55.345 |
| w15 | 45 | 0.212205 | 91.115 |
| w16 | 43 | 0.051251 | 73.215 |
| w17 | 30 | -0.050504 | 7.643 |
| w18 | 19 | -0.02585 | -3.771 |
| w19 | 28 | -0.049664 | -0.518 |
| w21 | 0 | -0.006417 | 0.0 |
| w22 | 0 | -0.034461 | 0.0 |
| w23 | 4 | -0.032802 | -0.841 |
| w24 | 41 | -0.005342 | 18.827 |
| w25 | 39 | -0.104818 | -19.144 |
| w26 | 39 | 0.091051 | 22.228 |
| w27 | 39 | 0.303508 | 249.75 |
| w28 | 37 | -0.069067 | -8.831 |
| w29 | 34 | 0.115652 | 25.912 |
| w30 | 26 | 0.010058 | -4.643 |
| w31 | 29 | -0.023285 | -7.686 |
| w32 | 28 | 0.143094 | 29.095 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 43 | -0.03761 | 1.385 |
| w15 | 42 | -0.110778 | -29.909 |
| w16 | 51 | 0.072465 | 51.378 |
| w17 | 32 | -0.013368 | 8.976 |
| w18 | 37 | -0.03933 | -13.463 |
| w19 | 33 | 0.067655 | 6.224 |
| w20 | 31 | -0.086277 | -21.791 |
| w21 | 40 | -0.200213 | -16.087 |
| w22 | 45 | -0.007066 | 17.919 |
| w23 | 30 | 0.257541 | 95.097 |
| w24 | 42 | -0.008967 | -1.624 |
| w25 | 35 | 0.170024 | 90.068 |
| w26 | 35 | -0.031039 | -7.161 |
| w27 | 46 | -0.039576 | 5.779 |
| w28 | 34 | -0.061269 | -12.323 |
| w29 | 56 | -0.279424 | -27.396 |
| w30 | 46 | -0.118008 | -10.208 |
| w31 | 36 | -0.111865 | -12.811 |
| w32 | 23 | 0.220564 | 42.332 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 36 | -0.018932 | -8.736 |
| w9 | 28 | 0.009944 | -1.304 |
| w10 | 40 | 0.040011 | 5.584 |
| w11 | 38 | 0.106632 | 31.655 |
| w12 | 36 | -0.003579 | -7.946 |
| w13 | 61 | -0.031157 | 23.889 |
| w14 | 42 | 0.134422 | 67.908 |
| w15 | 50 | -0.124494 | -13.213 |
| w16 | 56 | -0.080666 | 49.875 |
| w17 | 44 | -0.02673 | 18.234 |
| w18 | 40 | -0.065452 | -12.903 |
| w19 | 36 | 0.037737 | 5.106 |
| w20 | 38 | 0.03644 | -10.745 |
| w21 | 38 | 0.004173 | 0.69 |
| w22 | 48 | -0.036103 | 19.044 |
| w23 | 35 | -0.114029 | -13.259 |
| w24 | 43 | -0.028258 | 25.064 |
| w25 | 40 | 0.151286 | 81.132 |
| w26 | 35 | 0.121531 | 11.435 |
| w27 | 51 | -0.058259 | 6.287 |
| w28 | 31 | -0.086983 | -22.389 |
| w29 | 40 | -0.002244 | 49.473 |
| w30 | 30 | -0.051228 | -11.048 |
| w31 | 39 | -0.109139 | -17.515 |
| w32 | 32 | 0.091932 | 20.471 |

- ADAUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 50 | -0.049586 | 15.312 |
| w18 | 20 | -0.120262 | -19.095 |
| w19 | 27 | 0.132293 | 19.639 |
| w20 | 40 | -0.099115 | -25.106 |
| w21 | 28 | -0.047661 | -11.252 |
| w22 | 55 | -0.035918 | 21.41 |
| w23 | 27 | -0.106912 | -9.461 |
| w24 | 50 | 0.134324 | 141.714 |
| w25 | 43 | 0.057293 | 0.355 |
| w26 | 26 | 0.048016 | -3.217 |
| w27 | 39 | 0.251797 | 115.663 |
| w28 | 26 | -0.122186 | -17.566 |
| w29 | 40 | 0.087665 | 18.256 |
| w30 | 22 | -0.095975 | -13.048 |
| w31 | 40 | -0.147996 | -20.627 |
| w32 | 30 | 0.180469 | 29.937 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 30 | 0.008933 | -0.686 |
| w20 | 40 | -0.056447 | -16.508 |
| w21 | 39 | -0.116096 | -19.545 |
| w22 | 45 | -0.026085 | 11.606 |
| w23 | 25 | -0.118247 | -22.199 |
| w24 | 53 | -0.126078 | -13.841 |
| w25 | 39 | 0.074539 | 3.825 |
| w26 | 35 | -0.078243 | -21.442 |
| w27 | 44 | 0.045516 | 10.018 |
| w28 | 34 | -0.113269 | -21.859 |
| w29 | 39 | -0.048649 | -7.821 |
| w30 | 20 | -0.023244 | -8.344 |
| w31 | 42 | 0.142386 | 12.128 |
| w32 | 34 | 0.037783 | -2.787 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 31 | -0.04288 | -17.493 |
| w22 | 45 | -0.129309 | -15.588 |
| w23 | 27 | -0.053858 | -19.157 |
| w24 | 47 | -0.005956 | 26.747 |
| w25 | 43 | 0.105296 | 15.604 |
| w26 | 27 | 0.067494 | 5.987 |
| w27 | 33 | 0.168059 | 83.342 |
| w28 | 34 | -0.02846 | -10.048 |
| w29 | 34 | 0.12426 | 24.166 |
| w30 | 20 | -0.002771 | -5.772 |
| w31 | 35 | 0.057373 | 1.11 |
| w32 | 28 | -0.019478 | -12.255 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 44 | -0.117553 | 0.547 |
| w23 | 60 | -0.121766 | -16.883 |
| w24 | 60 | -0.158049 | 5.311 |
| w25 | 49 | 0.097297 | 22.71 |
| w26 | 57 | 0.11593 | 46.815 |
| w27 | 45 | 0.155828 | 170.943 |
| w28 | 48 | -0.223119 | -14.117 |
| w29 | 49 | -0.140331 | -0.781 |
| w30 | 33 | -0.028511 | -11.505 |
| w31 | 61 | -0.129773 | 3.249 |
| w32 | 52 | 0.068826 | 10.698 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 28 | -0.085888 | -16.016 |
| w24 | 42 | 0.037145 | 46.198 |
| w25 | 47 | 0.100388 | 10.926 |
| w26 | 35 | -0.004947 | -7.659 |
| w27 | 40 | 0.129067 | 31.97 |
| w28 | 34 | -0.104544 | -16.407 |
| w29 | 36 | 0.011913 | -1.796 |
| w30 | 27 | -0.052521 | -11.066 |
| w31 | 24 | -0.125668 | -24.227 |
| w32 | 31 | 0.071364 | -2.216 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 44 | -0.032208 | 5.541 |
| w28 | 33 | -0.111188 | -18.661 |
| w29 | 42 | -0.049565 | -8.591 |
| w30 | 36 | 0.026918 | -1.57 |
| w31 | 37 | -0.094614 | -14.641 |
| w32 | 33 | -0.026292 | 1.608 |

- NEARUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 36 | -0.099394 | -21.196 |
| w29 | 40 | -0.008494 | -8.54 |
| w30 | 27 | -0.055779 | -9.082 |
| w31 | 42 | 0.013435 | -6.672 |
| w32 | 38 | -0.013087 | 12.261 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 29 | 0.004001 | -6.43 |
| w32 | 32 | 0.080394 | 16.961 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 34 | -0.088884 | -24.124 |
| w13 | 51 | 0.126996 | 70.332 |
| w14 | 49 | -0.064369 | 2.098 |
| w15 | 36 | -0.147109 | -34.233 |
| w16 | 47 | 0.105771 | 82.336 |
| w17 | 34 | -0.066716 | -6.235 |
| w18 | 45 | 0.01813 | -6.253 |
| w19 | 36 | 0.046667 | 12.654 |
| w20 | 36 | 0.006536 | -11.564 |
| w21 | 28 | -0.077841 | -14.032 |
| w22 | 53 | -0.093809 | -2.946 |
| w23 | 36 | -0.091813 | -24.937 |
| w24 | 56 | -0.207196 | -21.547 |
| w25 | 46 | 0.163373 | 26.61 |
| w26 | 33 | 0.20449 | 50.8 |
| w27 | 44 | 0.028628 | 35.966 |
| w28 | 37 | -0.152747 | -18.054 |
| w29 | 33 | -0.045581 | -1.541 |
| w30 | 49 | 0.04385 | 117.884 |
| w31 | 28 | -0.0765 | -11.834 |
| w32 | 48 | 0.05729 | 28.072 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 35 | -0.070128 | -14.103 |
| w13 | 47 | 0.036969 | 38.138 |
| w14 | 51 | -0.14776 | -4.137 |
| w15 | 53 | -0.126435 | -12.499 |
| w16 | 54 | 0.002547 | 74.437 |
| w17 | 51 | -0.076376 | -8.143 |
| w18 | 34 | -0.014949 | -12.533 |
| w19 | 43 | -0.137113 | -15.688 |
| w20 | 51 | -0.052393 | -13.455 |
| w21 | 43 | -0.282953 | -19.008 |
| w22 | 48 | -0.165833 | -18.878 |
| w23 | 32 | 0.168025 | 3.581 |
| w24 | 57 | -0.184383 | -15.452 |
| w25 | 47 | 0.001974 | -36.964 |
| w26 | 55 | -0.076244 | 0.037 |
| w27 | 44 | 0.016322 | 16.723 |
| w28 | 51 | -0.063438 | 10.957 |
| w29 | 34 | 0.034668 | 11.295 |
| w30 | 53 | -0.181842 | -6.23 |
| w31 | 39 | 0.089187 | 15.947 |
| w32 | 50 | -0.050722 | 8.132 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 38 | -0.008614 | -6.829 |
| w24 | 50 | -0.091875 | 0.042 |
| w25 | 41 | 0.108317 | 5.485 |
| w26 | 42 | -0.025083 | -12.785 |
| w27 | 39 | 0.139673 | 96.487 |
| w28 | 38 | -0.118711 | -8.784 |
| w29 | 37 | 0.107397 | 17.356 |
| w30 | 29 | -0.050952 | -8.257 |
| w31 | 33 | -0.124944 | -19.532 |
| w32 | 33 | 0.114213 | 31.79 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 42 | -0.0785 | 18.435 |
| w25 | 43 | -0.064863 | -20.832 |
| w26 | 35 | 0.108839 | 34.664 |
| w27 | 47 | -0.046076 | 22.15 |
| w28 | 39 | -0.097021 | -11.298 |
| w29 | 49 | -0.120738 | 5.045 |
| w30 | 30 | -0.043032 | -11.399 |
| w31 | 31 | -0.037436 | -8.154 |
| w32 | 40 | 0.098588 | 37.829 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 39 | -0.002559 | -5.578 |
| w27 | 43 | 0.030218 | 1.227 |
| w28 | 32 | -0.069814 | -18.825 |
| w29 | 45 | -0.058951 | -11.942 |
| w30 | 29 | 0.001811 | -5.376 |
| w31 | 39 | -0.123238 | -14.776 |
| w32 | 42 | -0.015967 | 15.573 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 32 | -0.059207 | -14.77 |
| w29 | 35 | 0.033939 | 14.157 |
| w30 | 32 | -0.072022 | -10.545 |
| w31 | 34 | -0.08025 | -12.158 |
| w32 | 30 | 0.209575 | 46.312 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 924 days asked).
- FILUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 33 | -0.125723 | -17.776 |
| w24 | 50 | -0.157411 | -1.789 |
| w25 | 45 | 0.035787 | 0.877 |
| w26 | 41 | -0.000322 | -5.276 |
| w27 | 40 | -0.005359 | 2.516 |
| w28 | 37 | -0.096219 | -14.135 |
| w29 | 34 | -0.058017 | -13.546 |
| w30 | 29 | 0.045936 | 1.906 |
| w31 | 36 | -0.124357 | -22.317 |
| w32 | 25 | 0.006445 | -4.827 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 48 | 0.019963 | 50.998 |
| w25 | 39 | 0.037836 | 30.157 |
| w26 | 29 | 0.035215 | -2.225 |
| w27 | 45 | 0.09763 | 17.479 |
| w28 | 30 | -0.047448 | -12.396 |
| w29 | 38 | -0.02163 | -4.461 |
| w30 | 16 | -0.073506 | -15.907 |
| w31 | 30 | -0.089408 | -18.959 |
| w32 | 29 | 0.137781 | 10.609 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 924 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 29 | 0.217636 | 76.252 |
| w22 | 45 | -0.129625 | 5.772 |
| w23 | 28 | -0.079838 | -12.044 |
| w24 | 36 | -0.037593 | 13.822 |
| w25 | 35 | 0.165049 | 70.111 |
| w26 | 35 | -0.080115 | -8.317 |
| w27 | 46 | 0.140463 | 79.305 |
| w28 | 30 | -0.097975 | -15.832 |
| w29 | 38 | 0.039894 | 11.519 |
| w30 | 26 | 0.099232 | 2.609 |
| w31 | 41 | -0.125053 | -16.307 |
| w32 | 30 | 0.139311 | 16.469 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 924 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 31 | -0.030344 | -4.251 |
| w32 | 30 | 0.137627 | 18.137 |

