# Backtest of 058-03.b1_calm-rise-continuation-all-coins_1d

- Plan: `../../../../../03_test_plan/night8_risingagitated_run/plans/058-03.b1_calm-rise-continuation-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | -0.083134 | -1.02 |
| w2 | 7 | 0.212318 | 44.324 |
| w3 | 38 | 0.017144 | 55.419 |
| w4 | 11 | 0.151833 | -14.101 |
| w5 | 3 | 0.054516 | 16.002 |
| w6 | 14 | -0.042874 | 4.826 |
| w7 | 0 | None | 0.0 |
| w8 | 7 | -0.047556 | -9.369 |
| w9 | 1 | -0.058763 | -6.922 |
| w10 | 7 | 0.111014 | 24.665 |
| w11 | 8 | 0.215958 | 50.182 |
| w12 | 1 | -0.008497 | -0.155 |
| w13 | 17 | -0.022701 | 0.927 |
| w14 | 14 | -0.036436 | 22.555 |
| w15 | 22 | 0.016677 | 50.22 |
| w16 | 6 | -0.083322 | -3.075 |
| w17 | 17 | 0.072859 | 9.761 |
| w18 | 16 | -0.221023 | -13.866 |
| w19 | 2 | -0.049841 | -2.001 |
| w20 | 2 | -0.017087 | -3.683 |
| w21 | 3 | -0.053688 | -27.877 |
| w22 | 19 | 0.002865 | 30.764 |
| w23 | 5 | -0.111997 | -9.893 |
| w24 | 5 | 0.183645 | 34.917 |
| w25 | 8 | 0.152368 | 39.239 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.115011 | 30.532 |
| w28 | 8 | -0.083303 | -4.351 |
| w29 | 34 | -0.057612 | -4.193 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.066904 | -3.454 |
| w32 | 12 | 0.160236 | 12.905 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.006697 | 0.0 |
| w2 | 0 | 0.077519 | 0.0 |
| w3 | 2 | 0.025675 | -5.984 |
| w4 | 0 | None | 0.0 |
| w5 | 4 | 0.013505 | 10.324 |
| w6 | 10 | 0.037115 | 42.507 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.058283 | 3.151 |
| w11 | 9 | 0.025541 | 3.625 |
| w12 | 0 | None | 0.0 |
| w13 | 15 | -0.006312 | 5.498 |
| w14 | 7 | 0.028967 | 18.215 |
| w15 | 5 | -0.041487 | 0.733 |
| w16 | 4 | 0.058677 | 7.776 |
| w17 | 6 | -0.043228 | -3.993 |
| w18 | 15 | -0.077855 | -9.794 |
| w19 | 5 | 0.013523 | -4.096 |
| w20 | 3 | -0.00311 | -0.854 |
| w21 | 11 | -0.187821 | -33.471 |
| w22 | 25 | -0.006346 | -2.031 |
| w23 | 3 | -0.045748 | -8.425 |
| w24 | 20 | -0.131555 | -13.515 |
| w25 | 2 | -0.032938 | 1.43 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.029693 | -7.528 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.112921 | -19.032 |
| w30 | 4 | -0.030992 | -1.087 |
| w31 | 2 | -0.019916 | -2.543 |
| w32 | 8 | -0.155551 | -22.446 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 5 | -0.110277 | -6.548 |
| w13 | 5 | 0.032815 | 4.657 |
| w14 | 10 | 0.179853 | 36.7 |
| w15 | 2 | 0.236464 | 117.605 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.000908 | 7.655 |
| w18 | 13 | -0.080511 | -11.048 |
| w19 | 6 | -0.008743 | -1.444 |
| w21 | 0 | -0.111171 | 0.0 |
| w22 | 0 | -0.054679 | 0.0 |
| w23 | 0 | 0.008835 | 0.0 |
| w24 | 8 | 0.107163 | 22.445 |
| w25 | 2 | -0.210484 | -7.121 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.193441 | 120.306 |
| w28 | 1 | -0.097721 | -4.287 |
| w29 | 9 | 0.064716 | 9.81 |
| w30 | 2 | -0.013897 | 0.703 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 1 | -0.073265 | -4.128 |
| w14 | 13 | -0.025304 | -0.488 |
| w15 | 6 | 0.089139 | -9.578 |
| w16 | 4 | 0.021643 | 4.127 |
| w17 | 5 | -0.043814 | -8.316 |
| w18 | 6 | -0.179101 | -18.03 |
| w19 | 6 | 0.023501 | -0.043 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.150381 | -21.666 |
| w22 | 22 | -0.016825 | -0.035 |
| w23 | 0 | -0.041078 | 0.0 |
| w24 | 3 | -0.168265 | -11.574 |
| w25 | 8 | -0.02127 | 34.583 |
| w26 | 4 | 0.023905 | -0.043 |
| w27 | 4 | -0.0464 | -5.999 |
| w28 | 3 | -0.140758 | -1.634 |
| w29 | 57 | -0.251703 | -14.068 |
| w30 | 13 | -0.088491 | -6.015 |
| w31 | 7 | 0.007467 | -1.784 |
| w32 | 2 | 0.6346 | 17.172 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 3 | -0.09324 | -8.781 |
| w8 | 2 | -0.064064 | -0.526 |
| w9 | 2 | -0.03115 | -5.141 |
| w10 | 21 | -0.059452 | -0.951 |
| w11 | 15 | 0.189015 | 50.798 |
| w12 | 3 | -0.052397 | -2.97 |
| w13 | 9 | 0.085902 | 52.806 |
| w14 | 22 | 0.156142 | 67.167 |
| w15 | 8 | 0.100407 | 35.088 |
| w16 | 13 | -0.082066 | 5.965 |
| w17 | 10 | 0.012222 | 6.013 |
| w18 | 32 | -0.048172 | -7.314 |
| w19 | 8 | 0.077706 | 6.736 |
| w20 | 1 | -0.151407 | -1.208 |
| w21 | 3 | -0.071015 | -3.186 |
| w22 | 38 | -0.106467 | 15.644 |
| w23 | 3 | -0.207128 | -12.014 |
| w24 | 6 | 0.122927 | 28.59 |
| w25 | 11 | 0.210336 | 63.805 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.115039 | -4.507 |
| w29 | 19 | 0.007126 | 38.38 |
| w30 | 4 | -0.023676 | -9.443 |
| w31 | 10 | -0.024519 | -1.818 |
| w32 | 6 | 0.289469 | 16.899 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 3 | -0.103225 | -4.38 |
| w17 | 11 | 0.111406 | 58.805 |
| w18 | 0 | -0.046763 | 0.0 |
| w19 | 4 | 0.026582 | -8.075 |
| w20 | 6 | 0.025856 | -9.628 |
| w21 | 4 | -0.054733 | -3.881 |
| w22 | 19 | -0.022144 | -4.199 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.034854 | 44.808 |
| w25 | 3 | 0.053305 | 5.176 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.217342 | 68.04 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.085557 | -10.626 |
| w30 | 4 | -0.051623 | -6.629 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.039194 | -6.362 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | -0.150143 | -7.612 |
| w19 | 9 | -0.164838 | -15.243 |
| w20 | 15 | -0.023106 | -8.912 |
| w21 | 14 | 0.054885 | -21.062 |
| w22 | 18 | -0.101763 | -7.012 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.045795 | 19.33 |
| w25 | 2 | 0.181268 | 16.679 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | -0.037336 | -6.481 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | -0.060815 | -10.718 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.009175 | -7.986 |
| w21 | 10 | -0.03946 | -24.923 |
| w22 | 2 | -0.033802 | 3.544 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.049191 | 30.654 |
| w25 | 2 | -0.008501 | 8.56 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.043477 | 33.125 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.165093 | -10.109 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.02943 | -12.539 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.027974 | 5.279 |
| w23 | 21 | -0.044174 | -7.661 |
| w24 | 26 | -0.083941 | 14.399 |
| w25 | 12 | 0.110176 | 22.778 |
| w26 | 8 | -0.098856 | -11.449 |
| w27 | 16 | 0.005024 | 27.959 |
| w28 | 0 | None | 0.0 |
| w29 | 48 | -0.093204 | 19.836 |
| w30 | 0 | None | 0.0 |
| w31 | 21 | -0.220633 | -11.991 |
| w32 | 13 | 0.074175 | 8.497 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 15 | -0.11182 | -7.816 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.133505 | 2.981 |
| w25 | 3 | 0.125367 | 9.514 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.10238 | 5.937 |
| w30 | 4 | -0.113678 | -22.175 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.00753 | -5.699 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.237445 | -23.043 |
| w30 | 6 | 0.082454 | 8.104 |
| w31 | 0 | 0.008861 | 0.0 |
| w32 | 3 | -0.005213 | -1.864 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 14 | -0.008104 | 3.705 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.034091 | -9.622 |
| w30 | 4 | -0.080639 | -17.632 |
| w31 | 10 | -0.006939 | -1.266 |
| w32 | 12 | 0.191285 | 65.953 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 1 | 0.001769 | -3.048 |
| w32 | 11 | -0.05307 | -9.356 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 11 | 0.127122 | 21.628 |
| w11 | 20 | 0.061085 | 19.576 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 30 | 0.063386 | 39.695 |
| w15 | 4 | 0.079719 | 6.254 |
| w16 | 14 | 0.001791 | 12.469 |
| w17 | 6 | -0.021965 | -5.459 |
| w18 | 14 | -0.154289 | -23.311 |
| w19 | 3 | -0.142897 | -3.885 |
| w20 | 3 | -0.048703 | -7.273 |
| w21 | 1 | -0.029488 | -1.04 |
| w22 | 17 | -0.065257 | -12.949 |
| w23 | 0 | -0.025972 | 0.0 |
| w24 | 22 | -0.1093 | -3.194 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.099932 | -16.238 |
| w28 | 1 | -0.099117 | -1.833 |
| w29 | 13 | -0.008912 | -0.153 |
| w30 | 8 | -0.091227 | 25.933 |
| w31 | 4 | 0.215604 | 8.248 |
| w32 | 17 | 0.120465 | 73.095 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 11 | 0.136627 | 19.809 |
| w12 | 0 | None | 0.0 |
| w13 | 20 | -0.025122 | 7.415 |
| w14 | 29 | -0.021735 | 17.729 |
| w15 | 23 | -0.008307 | 15.858 |
| w16 | 10 | 0.030834 | 18.263 |
| w17 | 9 | -0.028308 | -3.836 |
| w18 | 3 | -0.192293 | -8.853 |
| w19 | 14 | -0.038478 | -1.658 |
| w20 | 1 | -0.038559 | -1.432 |
| w21 | 4 | -0.249798 | -3.475 |
| w22 | 17 | 0.013418 | 3.458 |
| w23 | 3 | -0.042426 | -3.757 |
| w24 | 19 | -0.08578 | -0.671 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.013975 | 9.364 |
| w27 | 5 | 0.296256 | 19.308 |
| w28 | 6 | -0.117021 | -6.627 |
| w29 | 5 | 0.223041 | 44.443 |
| w30 | 6 | -0.190213 | -9.253 |
| w31 | 10 | 0.074395 | 29.536 |
| w32 | 28 | 0.100356 | 53.115 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 17 | 0.056043 | 32.902 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.00827 | 5.377 |
| w25 | 3 | -0.019835 | 14.243 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.042263 | 13.903 |
| w28 | 2 | 0.136136 | 0.925 |
| w29 | 21 | -0.054824 | -9.811 |
| w30 | 2 | 0.004093 | -1.385 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.225014 | 39.546 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | -0.106079 | 0.0 |
| w24 | 8 | 0.069476 | 6.485 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.08563 | -13.091 |
| w27 | 3 | -0.120122 | -5.136 |
| w28 | 0 | None | 0.0 |
| w29 | 37 | -0.095406 | 1.22 |
| w30 | 1 | -0.110856 | -1.818 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.296998 | 19.825 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 7 | 0.093759 | 1.576 |
| w26 | 2 | 0.059772 | -5.241 |
| w27 | 13 | -0.052296 | -0.707 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.075489 | -1.5 |
| w30 | 4 | 0.039776 | -1.117 |
| w31 | 4 | -0.014757 | -4.804 |
| w32 | 20 | 0.068131 | 35.295 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | -0.180927 | -9.443 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.043308 | -12.111 |
| w30 | 4 | -0.146376 | -11.806 |
| w31 | 4 | -0.077585 | -8.713 |
| w32 | 9 | 0.106951 | -1.475 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 10 | 0.003025 | 6.325 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.007783 | 27.261 |
| w25 | 5 | 0.107173 | 32.169 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.066396 | 3.938 |
| w28 | 0 | -0.165319 | 0.0 |
| w29 | 7 | -0.069804 | -13.972 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.249217 | 1.232 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | -0.132311 | 0.0 |
| w24 | 3 | 0.19994 | 71.753 |
| w25 | 3 | 0.207977 | 52.994 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.001725 | -4.177 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.027413 | 1.697 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.05774 | -9.488 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 7 | -0.037143 | -8.503 |
| w21 | 1 | 0.471689 | 82.674 |
| w22 | 2 | -0.069909 | 0.215 |
| w23 | 2 | -0.161436 | -12.258 |
| w24 | 6 | -0.056546 | -2.494 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.001202 | 23.691 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.07671 | -0.379 |
| w30 | 9 | 0.084114 | -8.363 |
| w31 | 1 | 0.0561 | 3.19 |
| w32 | 16 | -0.048648 | -16.113 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 1 | None | -0.044 |
| w32 | 11 | 0.240986 | 16.239 |

