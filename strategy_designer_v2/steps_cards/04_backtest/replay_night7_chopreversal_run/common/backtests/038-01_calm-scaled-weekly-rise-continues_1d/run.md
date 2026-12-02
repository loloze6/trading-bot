# Backtest of 038-01_calm-scaled-weekly-rise-continues_1d

- Plan: `../../../../../03_test_plan/replay_night7_chopreversal_run/plans/038-01_calm-scaled-weekly-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 53 | 0.037625 | 62.287 |
| w4 | 1 | -0.015524 | -20.02 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 26 | 0.122526 | 3.695 |
| w9 | 29 | 0.008871 | -22.174 |
| w10 | 18 | 0.189876 | 44.034 |
| w11 | 4 | 0.120459 | 46.488 |
| w12 | 14 | 0.00344 | -2.559 |
| w13 | 30 | -0.027263 | -0.326 |
| w14 | 22 | 0.091168 | 25.868 |
| w15 | 46 | -0.01981 | 44.516 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 33 | 0.01312 | -2.952 |
| w19 | 23 | -0.0155 | -8.251 |
| w20 | 1 | -0.179294 | -4.227 |
| w21 | 21 | -0.038122 | -24.628 |
| w22 | 33 | 0.138894 | 95.299 |
| w23 | 28 | -0.021598 | -19.393 |
| w24 | 34 | 0.055476 | 51.666 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.177626 | -11.286 |
| w28 | 10 | -0.009317 | -11.612 |
| w29 | 22 | 0.035184 | 10.278 |
| w30 | 28 | 0.087771 | 6.636 |
| w31 | 5 | -0.078842 | -16.588 |
| w32 | 23 | 0.286759 | 31.899 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.136377 | 0.0 |
| w4 | 3 | -0.019917 | -5.974 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.043595 | -2.214 |
| w7 | 6 | -0.02757 | -1.337 |
| w8 | 27 | -0.005627 | -16.719 |
| w9 | 23 | -0.004243 | -23.456 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 27 | -0.046934 | -11.145 |
| w13 | 24 | 0.027087 | 13.884 |
| w14 | 24 | 0.074906 | 28.896 |
| w15 | 1 | -0.133768 | -9.071 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 27 | 0.015167 | 10.019 |
| w19 | 35 | 0.016675 | -5.192 |
| w20 | 1 | -0.127282 | -14.08 |
| w21 | 32 | -0.024046 | -4.754 |
| w22 | 34 | -0.041243 | -4.559 |
| w23 | 11 | 0.051506 | 1.635 |
| w24 | 33 | 0.00377 | 7.388 |
| w25 | 27 | 0.004948 | -2.209 |
| w26 | 5 | 0.050416 | 0.08 |
| w27 | 10 | 0.035946 | 8.67 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.067667 | 35.301 |
| w30 | 10 | -0.047517 | -11.023 |
| w31 | 27 | -0.008986 | -20.068 |
| w32 | 33 | 0.082364 | 0.05 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 19 | 0.007457 | 7.795 |
| w14 | 12 | 0.221594 | 73.984 |
| w15 | 15 | 0.172165 | 95.753 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.045935 | 3.686 |
| w18 | 27 | -0.062827 | -9.336 |
| w19 | 28 | 0.068135 | -0.311 |
| w21 | 0 | 0.016323 | 0.0 |
| w22 | 0 | -0.080112 | 0.0 |
| w23 | 0 | -0.001 | 0.0 |
| w24 | 19 | 0.076398 | 19.199 |
| w25 | 20 | 0.033361 | 8.157 |
| w26 | 11 | 0.217152 | 25.345 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.148894 | 51.849 |
| w30 | 31 | -0.067868 | -17.022 |
| w31 | 1 | -0.000971 | -2.169 |
| w32 | 24 | 0.205929 | 41.359 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 16 | 0.062951 | 18.394 |
| w15 | 22 | 0.022392 | -24.013 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 32 | -0.110423 | -26.453 |
| w19 | 29 | 0.041509 | -19.794 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.050472 | -4.502 |
| w22 | 43 | 0.081652 | 28.589 |
| w23 | 12 | 0.334683 | 65.537 |
| w24 | 6 | -0.123507 | -2.224 |
| w25 | 3 | -0.12125 | -13.372 |
| w26 | 11 | -0.027244 | -11.715 |
| w27 | 20 | -0.002497 | 6.757 |
| w28 | 0 | None | 0.0 |
| w29 | 30 | -0.179784 | -9.545 |
| w30 | 33 | -0.084892 | -10.616 |
| w31 | 2 | -0.068318 | -13.438 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 22 | 0.006246 | -18.527 |
| w9 | 7 | -0.062309 | -6.357 |
| w10 | 5 | -0.132277 | -12.319 |
| w11 | 32 | 0.153219 | 41.202 |
| w12 | 30 | 0.004638 | 0.17 |
| w13 | 22 | 0.034278 | 44.324 |
| w14 | 16 | 0.138983 | 56.923 |
| w15 | 6 | -0.169085 | -21.916 |
| w16 | 4 | 0.355623 | 56.953 |
| w17 | 0 | None | 0.0 |
| w18 | 37 | -0.082989 | 5.565 |
| w19 | 32 | 0.079855 | 1.102 |
| w20 | 5 | -0.116589 | -4.904 |
| w21 | 1 | -0.025767 | -17.3 |
| w22 | 28 | -0.101895 | -1.591 |
| w23 | 27 | -0.165775 | -31.218 |
| w24 | 32 | -0.023166 | 18.574 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.020232 | -1.462 |
| w31 | 8 | -0.089988 | -18.79 |
| w32 | 28 | 0.115021 | 29.138 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | -0.087953 | -15.804 |
| w19 | 20 | 0.135256 | 4.057 |
| w20 | 1 | -0.185814 | -8.072 |
| w21 | 17 | 0.042172 | -12.917 |
| w22 | 40 | 0.006644 | 24.123 |
| w23 | 23 | -0.128248 | -25.108 |
| w24 | 31 | 0.246644 | 229.758 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.029191 | -2.843 |
| w27 | 7 | 0.272803 | 54.617 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | 0.11794 | 45.211 |
| w30 | 25 | -0.05544 | -22.022 |
| w31 | 10 | -0.080494 | -13.184 |
| w32 | 26 | 0.10162 | 1.959 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 23 | -0.082256 | -16.963 |
| w20 | 17 | -0.056125 | -2.411 |
| w21 | 34 | 0.037936 | 0.701 |
| w22 | 27 | -0.00995 | -0.76 |
| w23 | 26 | -0.132999 | -23.087 |
| w24 | 32 | 0.057002 | 23.048 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.060185 | -13.985 |
| w27 | 13 | -0.047392 | 0.743 |
| w28 | 0 | None | 0.0 |
| w29 | 28 | -0.050867 | -4.261 |
| w30 | 10 | -0.057176 | -20.991 |
| w31 | 30 | 0.061344 | 1.955 |
| w32 | 36 | -0.104042 | -20.757 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 25 | 0.043175 | -1.443 |
| w22 | 13 | -0.118249 | -13.482 |
| w23 | 20 | -0.016305 | -26.186 |
| w24 | 34 | 0.051271 | 76.512 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.014675 | -0.24 |
| w27 | 26 | 0.111817 | 57.765 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.154393 | 32.189 |
| w30 | 27 | -0.096671 | -26.198 |
| w31 | 19 | 0.14093 | 7.986 |
| w32 | 18 | -0.108815 | -29.041 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 24 | 0.004161 | 17.576 |
| w23 | 27 | -0.072926 | -15.843 |
| w24 | 48 | -0.179595 | 8.464 |
| w25 | 17 | -0.093427 | -14.543 |
| w26 | 24 | 0.185489 | 23.868 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 36 | -0.070366 | 15.635 |
| w30 | 38 | -0.014221 | -18.809 |
| w31 | 50 | -0.019302 | 21.454 |
| w32 | 54 | 0.040516 | 5.303 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 26 | -0.068096 | -29.677 |
| w24 | 38 | 0.082597 | 46.38 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.020074 | -10.068 |
| w27 | 31 | 0.065085 | 41.506 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.01959 | 1.142 |
| w30 | 15 | 0.012444 | -20.296 |
| w31 | 0 | 0.031154 | 0.0 |
| w32 | 28 | -0.01639 | -15.492 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 36 | 0.063031 | 40.285 |
| w28 | 0 | None | 0.0 |
| w29 | 25 | 0.011945 | 16.222 |
| w30 | 13 | 0.08272 | 5.691 |
| w31 | 27 | -0.03949 | -5.311 |
| w32 | 32 | 0.034301 | -0.341 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 9 | -0.058907 | -3.788 |
| w30 | 22 | -0.035375 | -15.345 |
| w31 | 26 | 0.026792 | -2.148 |
| w32 | 9 | 0.092467 | 34.109 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 11 | -0.032986 | -5.698 |
| w32 | 29 | 0.090299 | 16.232 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 22 | -0.082301 | -13.937 |
| w13 | 5 | 0.245437 | 57.553 |
| w14 | 15 | 0.121032 | 46.55 |
| w15 | 1 | -0.017595 | -0.504 |
| w16 | 4 | 0.146328 | 38.523 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | 0.044498 | 2.881 |
| w19 | 28 | -0.062565 | -5.939 |
| w20 | 0 | None | 0.0 |
| w21 | 30 | -0.085332 | -20.173 |
| w22 | 34 | -0.15306 | -18.346 |
| w23 | 31 | -0.010247 | -13.868 |
| w24 | 51 | -0.058163 | -1.947 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.112124 | -7.756 |
| w30 | 17 | 0.155588 | 98.66 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.107882 | 37.692 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 32 | -0.034418 | -14.337 |
| w13 | 23 | 0.042584 | 29.405 |
| w14 | 22 | 0.044033 | 43.836 |
| w15 | 7 | -0.206781 | -13.098 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | -0.052878 | -8.79 |
| w19 | 17 | -0.157149 | -27.98 |
| w20 | 0 | None | 0.0 |
| w21 | 44 | -0.09551 | -18.666 |
| w22 | 38 | -0.01053 | -1.435 |
| w23 | 22 | 0.177157 | 11.748 |
| w24 | 48 | -0.036628 | 12.293 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 22 | 0.073598 | 5.873 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.139157 | 24.243 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.39889 | -10.57 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 25 | -0.072028 | -15.681 |
| w24 | 47 | 0.01329 | 23.693 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.129174 | 71.261 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.185313 | 41.174 |
| w30 | 15 | 0.012296 | -16.493 |
| w31 | 27 | -0.047578 | -13.145 |
| w32 | 32 | -0.045612 | 5.558 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 36 | -0.048899 | 16.871 |
| w25 | 3 | 0.043037 | 5.134 |
| w26 | 2 | -0.040363 | -10.863 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 27 | -0.074599 | 2.68 |
| w30 | 23 | -0.109568 | -22.951 |
| w31 | 11 | 0.060014 | -21.033 |
| w32 | 27 | 0.207258 | 31.992 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 24 | -0.000195 | 11.988 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | -0.032629 | 8.582 |
| w30 | 10 | 0.009897 | -12.183 |
| w31 | 33 | -0.01734 | -2.005 |
| w32 | 19 | 0.058448 | 18.978 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.129721 | 36.947 |
| w30 | 10 | -0.088391 | -8.276 |
| w31 | 24 | -0.040836 | -9.953 |
| w32 | 35 | 0.212512 | 36.715 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 41 | -0.055227 | 25.237 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.044262 | -7.185 |
| w27 | 41 | 0.068972 | 29.825 |
| w28 | 0 | None | 0.0 |
| w29 | 29 | -0.081063 | -10.409 |
| w30 | 16 | -0.012138 | -12.613 |
| w31 | 5 | -0.013962 | -4.405 |
| w32 | 21 | -0.084395 | -19.079 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 23 | 0.094116 | 64.581 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.013959 | -3.799 |
| w27 | 41 | 0.062806 | 27.697 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.00912 | -2.492 |
| w30 | 18 | -0.118177 | -31.253 |
| w31 | 23 | -0.06898 | -10.923 |
| w32 | 24 | 0.115534 | 0.775 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | 0.385932 | 104.201 |
| w22 | 20 | -0.107506 | 1.215 |
| w23 | 38 | -0.082882 | -18.144 |
| w24 | 36 | 0.017269 | 18.582 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.005931 | 4.027 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | 0.063541 | 25.856 |
| w30 | 18 | 0.066464 | -9.855 |
| w31 | 31 | 0.009725 | 4.6 |
| w32 | 29 | 0.083431 | 0.398 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 5 | 0.001679 | 0.771 |
| w32 | 36 | 0.135156 | 21.333 |

