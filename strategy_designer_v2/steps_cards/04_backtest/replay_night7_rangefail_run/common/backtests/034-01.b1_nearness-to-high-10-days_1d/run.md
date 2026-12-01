# Backtest of 034-01.b1_nearness-to-high-10-days_1d

- Plan: `../../../../../03_test_plan/replay_night7_rangefail_run/plans/034-01.b1_nearness-to-high-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 23 | -0.113166 | 2.045 |
| w2 | 28 | 0.154396 | -4.339 |
| w3 | 28 | 0.003744 | 59.562 |
| w4 | 34 | 0.023271 | -26.894 |
| w5 | 33 | 0.022765 | 55.86 |
| w6 | 25 | 0.176938 | 74.468 |
| w7 | 4 | 0.023532 | -1.011 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.028151 | -1.245 |
| w11 | 30 | 0.016161 | 7.313 |
| w12 | 6 | 0.144485 | 4.93 |
| w13 | 4 | 0.027468 | 3.148 |
| w14 | 24 | -0.070849 | 7.989 |
| w15 | 26 | 0.082682 | 103.946 |
| w16 | 33 | 0.089963 | 6.784 |
| w17 | 6 | 0.060969 | 5.682 |
| w18 | 7 | 0.017783 | -4.323 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.123806 | -1.117 |
| w23 | 18 | 0.001231 | -3.954 |
| w24 | 12 | -0.069014 | 11.878 |
| w25 | 28 | 0.023381 | 27.502 |
| w26 | 12 | -0.008276 | -7.173 |
| w27 | 14 | 0.064497 | -4.987 |
| w28 | 18 | -0.177399 | -6.133 |
| w29 | 26 | 0.010509 | -6.646 |
| w30 | 15 | -0.007001 | -16.17 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.110741 | 0.0 |
| w2 | 15 | 0.109937 | -16.669 |
| w3 | 0 | None | 0.0 |
| w4 | 3 | -0.012738 | 2.89 |
| w5 | 33 | 0.01561 | 16.054 |
| w6 | 23 | 0.132431 | 62.981 |
| w7 | 13 | 0.016492 | -1.184 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | 0.054663 | 6.45 |
| w11 | 25 | 0.00775 | 1.594 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.07041 | 2.295 |
| w14 | 6 | -0.069212 | -3.313 |
| w15 | 16 | -0.008246 | 2.886 |
| w16 | 27 | 0.041325 | -0.488 |
| w17 | 5 | 0.042055 | -8.159 |
| w18 | 5 | 0.091981 | 4.735 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.013715 | -4.18 |
| w22 | 19 | 0.012765 | 7.741 |
| w23 | 5 | 0.010809 | -8.946 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | -0.103277 | -6.152 |
| w26 | 9 | -0.02767 | 0.965 |
| w27 | 7 | 0.037444 | 5.943 |
| w28 | 16 | -0.092907 | -7.038 |
| w29 | 6 | -0.034626 | -0.033 |
| w30 | 10 | -0.245362 | -16.477 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 9 | -0.007818 | -1.435 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.139717 | 3.659 |
| w14 | 4 | -0.046845 | -5.581 |
| w15 | 20 | 0.218007 | 146.268 |
| w16 | 17 | 0.077945 | 23.882 |
| w17 | 7 | -0.068307 | 2.536 |
| w18 | 7 | -0.007715 | -0.57 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.064109 | 0.0 |
| w22 | 2 | -0.012253 | -0.474 |
| w23 | 19 | -0.038778 | -13.9 |
| w24 | 7 | -0.067374 | -2.918 |
| w25 | 3 | -0.046018 | 0.67 |
| w26 | 1 | -0.038722 | -0.433 |
| w27 | 7 | 0.197429 | 11.269 |
| w28 | 19 | -0.109534 | 0.807 |
| w29 | 11 | -0.198052 | -4.476 |
| w30 | 10 | -0.061011 | -7.806 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | 0.056842 | 0.678 |
| w11 | 25 | -0.060612 | -4.105 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.087976 | 4.252 |
| w14 | 2 | -0.030466 | -1.971 |
| w15 | 8 | -0.018689 | 2.456 |
| w16 | 30 | 0.09329 | 20.749 |
| w17 | 4 | 0.008916 | -1.864 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.007768 | -5.984 |
| w23 | 10 | 0.027954 | -2.064 |
| w24 | 26 | -0.094436 | -10.84 |
| w25 | 18 | 0.140288 | 20.062 |
| w26 | 13 | 0.012263 | -6.387 |
| w27 | 6 | 0.114196 | -0.792 |
| w28 | 6 | -0.138273 | 0.244 |
| w29 | 13 | -0.172816 | 7.843 |
| w30 | 17 | -0.144866 | -13.093 |
| w31 | 4 | 0.02677 | -0.986 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 15 | 0.209684 | 148.063 |
| w5 | 24 | 0.172822 | 76.874 |
| w6 | 26 | 0.092089 | 27.019 |
| w7 | 11 | 0.137609 | 7.159 |
| w8 | 0 | -0.052387 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.001442 | -0.566 |
| w11 | 20 | 0.085687 | 18.687 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.215415 | 6.474 |
| w14 | 24 | -0.049262 | -3.651 |
| w15 | 31 | -0.046313 | 6.23 |
| w16 | 26 | -0.002086 | 27.317 |
| w17 | 16 | 0.027818 | -0.033 |
| w18 | 23 | -0.072667 | -4.431 |
| w19 | 3 | 0.11338 | 2.412 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.077058 | -3.372 |
| w23 | 22 | -0.117702 | -3.368 |
| w24 | 11 | -0.133666 | 2.342 |
| w25 | 21 | 0.061559 | 17.924 |
| w26 | 16 | 0.064724 | 0.956 |
| w27 | 7 | -0.016881 | -1.126 |
| w28 | 8 | -0.201655 | -1.894 |
| w29 | 13 | -0.103755 | 1.454 |
| w30 | 13 | -0.164082 | -8.05 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.086594 | -0.17 |
| w14 | 19 | -0.016848 | 21.74 |
| w15 | 12 | -0.060745 | 3.051 |
| w16 | 36 | 0.137626 | 44.4 |
| w17 | 22 | 0.028556 | 33.273 |
| w18 | 14 | -0.121737 | -8.165 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.09294 | -3.012 |
| w23 | 5 | -0.051465 | -8.548 |
| w24 | 8 | 0.127194 | 38.096 |
| w25 | 23 | 0.114426 | 12.216 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.092279 | 3.042 |
| w28 | 13 | -0.054753 | 5.313 |
| w29 | 1 | -0.012389 | -0.015 |
| w30 | 11 | -0.122243 | -6.405 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 24 | -0.043049 | -6.32 |
| w16 | 26 | 0.050129 | 12.995 |
| w17 | 10 | -0.073916 | 1.059 |
| w18 | 19 | -0.150189 | 6.68 |
| w19 | 6 | -0.067287 | -2.256 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.060888 | 1.667 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.215693 | -2.423 |
| w25 | 14 | 0.058827 | 8.054 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.069443 | 0.334 |
| w28 | 7 | -0.248524 | -2.316 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | -0.228197 | 2.834 |
| w18 | 20 | -0.162426 | -5.365 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.078899 | 17.665 |
| w25 | 14 | 0.168911 | 23.907 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.012725 | -1.482 |
| w28 | 7 | -0.019567 | 0.55 |
| w29 | 1 | -0.094694 | -1.357 |
| w30 | 5 | -0.117994 | -4.287 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 15 | -0.051646 | -2.816 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.177887 | -1.116 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | -0.083101 | -2.278 |
| w23 | 32 | -0.01635 | -8.731 |
| w24 | 35 | -0.06303 | 1.876 |
| w25 | 24 | 0.09821 | 6.79 |
| w26 | 10 | -0.006068 | -6.364 |
| w27 | 30 | 0.08093 | 10.02 |
| w28 | 25 | -0.247 | -3.834 |
| w29 | 25 | -0.058177 | 24.761 |
| w30 | 15 | -0.101012 | -2.939 |
| w31 | 7 | 0.002298 | 0.48 |
| w32 | 35 | 0.115722 | -23.683 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.101197 | -3.738 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.037553 | 18.501 |
| w25 | 18 | 0.116568 | 14.311 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.033723 | 0.008 |
| w28 | 6 | -0.18152 | 1.822 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 1 | 0.046108 | 2.42 |
| w24 | 7 | 0.163001 | 25.297 |
| w25 | 26 | 0.098083 | 6.333 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.003969 | -2.456 |
| w28 | 6 | -0.116999 | 2.913 |
| w29 | 1 | -0.064975 | -0.67 |
| w30 | 14 | 0.160619 | -0.206 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | 0.076046 | -4.662 |
| w25 | 17 | 0.042671 | 37.009 |
| w26 | 7 | 0.066568 | 6.53 |
| w27 | 6 | 0.066229 | -0.787 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.053988 | 0.731 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.032168 | -1.612 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 29 | -0.014391 | -12.147 |
| w28 | 7 | -0.03204 | 2.222 |
| w29 | 6 | -0.120922 | -2.953 |
| w30 | 7 | -0.045721 | -7.195 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 9 | 0.12316 | 8.335 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.074862 | 2.597 |
| w14 | 18 | -0.095153 | 15.711 |
| w15 | 4 | -0.01382 | -2.563 |
| w16 | 26 | 0.02585 | 10.763 |
| w17 | 4 | 0.09686 | -8.317 |
| w18 | 6 | 0.028117 | -2.443 |
| w19 | 3 | 0.10726 | 2.219 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.146546 | -1.595 |
| w25 | 1 | 0.06607 | -3.177 |
| w26 | 6 | 0.14202 | 8.951 |
| w27 | 17 | -0.020797 | 0.548 |
| w28 | 3 | 0.014369 | 2.509 |
| w29 | 1 | -0.026631 | -2.716 |
| w30 | 23 | 0.114423 | 135.462 |
| w31 | 8 | 0.014291 | -1.286 |
| w32 | 15 | 0.073364 | 16.461 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 25 | -0.02935 | -12.471 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.105624 | 7.181 |
| w14 | 22 | -0.184817 | 17.857 |
| w15 | 24 | -0.121646 | 11.655 |
| w16 | 25 | -0.066249 | 21.15 |
| w17 | 7 | 0.132507 | -0.368 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.062871 | 1.166 |
| w20 | 2 | 0.098493 | 5.584 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.072781 | -4.101 |
| w23 | 6 | -0.027819 | 0.173 |
| w24 | 13 | -0.161049 | -11.49 |
| w25 | 1 | 0.131688 | 2.512 |
| w26 | 12 | 0.018145 | -9.479 |
| w27 | 8 | 0.000307 | -5.654 |
| w28 | 31 | 0.010267 | 3.778 |
| w29 | 27 | 0.169953 | 14.804 |
| w30 | 16 | -0.213325 | -6.202 |
| w31 | 8 | 0.312714 | -6.328 |
| w32 | 3 | 0.124721 | 13.383 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 6 | 0.114919 | 0.845 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.003686 | -0.634 |
| w23 | 2 | -0.063392 | 0.892 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.082964 | 3.538 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.08222 | -1.28 |
| w28 | 11 | 0.030675 | -1.565 |
| w29 | 13 | -0.111352 | -4.692 |
| w30 | 4 | -0.158069 | -2.952 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.057191 | -0.044 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.09136 | -1.566 |
| w23 | 0 | None | 0.0 |
| w24 | 14 | -0.239057 | -13.294 |
| w25 | 19 | 0.069548 | 11.24 |
| w26 | 0 | None | 0.0 |
| w27 | 24 | -0.045369 | 8.729 |
| w28 | 12 | -0.099565 | 0.036 |
| w29 | 19 | 0.025625 | -10.686 |
| w30 | 6 | -0.184297 | -3.588 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 20 | -0.06289 | 2.276 |
| w23 | 29 | -0.03913 | -10.717 |
| w24 | 24 | 0.147765 | 106.573 |
| w25 | 20 | -0.137772 | -1.122 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.046122 | 2.137 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.041838 | -0.03 |
| w30 | 7 | -0.032646 | -6.901 |
| w31 | 0 | None | 0.0 |
| w32 | 17 | -0.026372 | -10.983 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 8 | -0.211316 | -4.598 |
| w25 | 18 | -0.010996 | -5.043 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.025996 | -3.432 |
| w28 | 16 | -0.238054 | -8.484 |
| w29 | 1 | 0.039025 | 0.161 |
| w30 | 8 | -0.200842 | -4.117 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.077191 | -5.405 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.060682 | -1.744 |
| w23 | 1 | 0.033667 | 3.274 |
| w24 | 8 | -0.123911 | 10.257 |
| w25 | 16 | 0.137438 | 19.419 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.118645 | 2.919 |
| w28 | 4 | -0.213277 | 1.709 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | -0.005471 | -3.589 |
| w23 | 7 | 0.010674 | -0.451 |
| w24 | 6 | -0.134377 | 3.191 |
| w25 | 24 | 0.137683 | 38.636 |
| w26 | 9 | 0.06853 | 3.664 |
| w27 | 2 | 0.075813 | 0.771 |
| w28 | 8 | -0.32002 | -0.528 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 16 | 0.041155 | 5.547 |
| w18 | 1 | -0.087968 | -2.363 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | 0.047308 | 0.323 |
| w22 | 6 | -0.045519 | -2.675 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | 0.011653 | 3.037 |
| w25 | 22 | 0.128481 | 46.699 |
| w26 | 10 | -0.039854 | 0.907 |
| w27 | 11 | 0.301843 | 41.422 |
| w28 | 11 | -0.099808 | 0.132 |
| w29 | 0 | -0.054819 | 0.0 |
| w30 | 10 | 0.011117 | -3.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 5 | 0.01743 | -3.834 |
| w28 | 5 | -0.092542 | 3.014 |
| w29 | 2 | 0.097003 | -1.405 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

