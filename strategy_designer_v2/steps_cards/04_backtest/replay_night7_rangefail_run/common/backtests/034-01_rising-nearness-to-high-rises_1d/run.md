# Backtest of 034-01_rising-nearness-to-high-rises_1d

- Plan: `../../../../../03_test_plan/replay_night7_rangefail_run/plans/034-01_rising-nearness-to-high-rises_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 51 | -0.113166 | 0.511 |
| w2 | 35 | 0.154396 | 34.947 |
| w3 | 49 | 0.003744 | 31.015 |
| w4 | 47 | 0.023271 | -21.144 |
| w5 | 49 | 0.022765 | 17.088 |
| w6 | 40 | 0.176938 | 54.146 |
| w7 | 5 | 0.023532 | 0.584 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.028151 | -3.409 |
| w11 | 47 | 0.016161 | 18.441 |
| w12 | 7 | 0.144485 | 4.9 |
| w13 | 6 | 0.027468 | 4.537 |
| w14 | 33 | -0.070849 | 4.045 |
| w15 | 48 | 0.082682 | 54.783 |
| w16 | 40 | 0.089963 | 15.829 |
| w17 | 8 | 0.060969 | -2.091 |
| w18 | 13 | 0.017783 | 0.619 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | -0.123806 | -8.799 |
| w23 | 24 | 0.001231 | 2.475 |
| w24 | 21 | -0.069014 | 8.214 |
| w25 | 41 | 0.023381 | 4.043 |
| w26 | 16 | -0.008276 | -2.437 |
| w27 | 23 | 0.064497 | 11.846 |
| w28 | 16 | -0.177399 | -9.04 |
| w29 | 39 | 0.010509 | -1.677 |
| w30 | 17 | -0.007001 | -1.394 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.110741 | 0.0 |
| w2 | 23 | 0.109937 | 3.795 |
| w3 | 0 | None | 0.0 |
| w4 | 7 | -0.012738 | 0.564 |
| w5 | 42 | 0.01561 | 15.078 |
| w6 | 32 | 0.132431 | 61.833 |
| w7 | 13 | 0.016492 | -0.243 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 15 | 0.054663 | 7.6 |
| w11 | 28 | 0.00775 | 5.386 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.07041 | 1.314 |
| w14 | 8 | -0.069212 | -3.484 |
| w15 | 24 | -0.008246 | 8.932 |
| w16 | 34 | 0.041325 | 11.378 |
| w17 | 8 | 0.042055 | 1.612 |
| w18 | 4 | 0.091981 | 3.975 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.013715 | -0.021 |
| w22 | 30 | 0.012765 | 2.108 |
| w23 | 4 | 0.010809 | -1.217 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.103277 | -4.391 |
| w26 | 11 | -0.02767 | -0.584 |
| w27 | 9 | 0.037444 | 5.369 |
| w28 | 18 | -0.092907 | -5.906 |
| w29 | 11 | -0.034626 | -3.019 |
| w30 | 15 | -0.245362 | -16.163 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | -0.007818 | 0.282 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.139717 | 3.503 |
| w14 | 5 | -0.046845 | -1.659 |
| w15 | 33 | 0.218007 | 111.703 |
| w16 | 26 | 0.077945 | 24.604 |
| w17 | 13 | -0.068307 | -4.88 |
| w18 | 8 | -0.007715 | -0.57 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.064109 | 0.0 |
| w22 | 5 | -0.012253 | -1.622 |
| w23 | 25 | -0.038778 | -17.661 |
| w24 | 9 | -0.067374 | -2.172 |
| w25 | 3 | -0.046018 | -1.211 |
| w26 | 2 | -0.038722 | -0.457 |
| w27 | 9 | 0.197429 | 14.221 |
| w28 | 21 | -0.109534 | -3.175 |
| w29 | 18 | -0.198052 | -7.695 |
| w30 | 14 | -0.061011 | -2.82 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | 0.056842 | 0.678 |
| w11 | 41 | -0.060612 | 1.863 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.087976 | 4.034 |
| w14 | 3 | -0.030466 | -1.209 |
| w15 | 10 | -0.018689 | 0.82 |
| w16 | 40 | 0.09329 | 13.724 |
| w17 | 7 | 0.008916 | -1.425 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.007768 | -5.523 |
| w23 | 8 | 0.027954 | -2.483 |
| w24 | 29 | -0.094436 | -5.929 |
| w25 | 29 | 0.140288 | 25.164 |
| w26 | 13 | 0.012263 | 0.691 |
| w27 | 7 | 0.114196 | 4.683 |
| w28 | 11 | -0.138273 | -5.527 |
| w29 | 25 | -0.172816 | -8.936 |
| w30 | 22 | -0.144866 | -10.693 |
| w31 | 7 | 0.02677 | -0.095 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 27 | 0.209684 | 113.277 |
| w5 | 37 | 0.172822 | 60.535 |
| w6 | 38 | 0.092089 | 11.961 |
| w7 | 13 | 0.137609 | 6.775 |
| w8 | 0 | -0.052387 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.001442 | -0.573 |
| w11 | 36 | 0.085687 | 25.161 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.215415 | 8.239 |
| w14 | 43 | -0.049262 | 27.102 |
| w15 | 43 | -0.046313 | -20.361 |
| w16 | 46 | -0.002086 | 29.003 |
| w17 | 20 | 0.027818 | 9.054 |
| w18 | 38 | -0.072667 | -0.234 |
| w19 | 3 | 0.11338 | 3.982 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | -0.077058 | -3.52 |
| w23 | 28 | -0.117702 | -6.065 |
| w24 | 13 | -0.133666 | -0.736 |
| w25 | 40 | 0.061559 | 8.244 |
| w26 | 18 | 0.064724 | 3.498 |
| w27 | 12 | -0.016881 | -2.641 |
| w28 | 10 | -0.201655 | -6.475 |
| w29 | 19 | -0.103755 | -1.336 |
| w30 | 15 | -0.164082 | -8.048 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.086594 | -1.026 |
| w14 | 37 | -0.016848 | 27.025 |
| w15 | 22 | -0.060745 | 1.221 |
| w16 | 48 | 0.137626 | 29.919 |
| w17 | 31 | 0.028556 | 23.675 |
| w18 | 23 | -0.121737 | -6.062 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.09294 | -5.771 |
| w23 | 5 | -0.051465 | -4.5 |
| w24 | 17 | 0.127194 | 27.777 |
| w25 | 28 | 0.114426 | 16.876 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.092279 | 2.25 |
| w28 | 16 | -0.054753 | -7.682 |
| w29 | 1 | -0.012389 | -0.015 |
| w30 | 11 | -0.122243 | -2.352 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 27 | -0.043049 | -5.046 |
| w16 | 42 | 0.050129 | 8.79 |
| w17 | 12 | -0.073916 | -0.538 |
| w18 | 23 | -0.150189 | -3.448 |
| w19 | 7 | -0.067287 | -1.373 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.060888 | -1.089 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.215693 | -3.429 |
| w25 | 26 | 0.058827 | 4.714 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.069443 | 0.998 |
| w28 | 7 | -0.248524 | -2.373 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | -0.228197 | -5.999 |
| w18 | 28 | -0.162426 | -12.855 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | 0.078899 | 5.763 |
| w25 | 22 | 0.168911 | 16.487 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.012725 | -1.482 |
| w28 | 6 | -0.019567 | -0.434 |
| w29 | 3 | -0.094694 | -0.582 |
| w30 | 5 | -0.117994 | -3.245 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 25 | -0.051646 | -10.77 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.177887 | 1.832 |
| w21 | 0 | None | 0.0 |
| w22 | 21 | -0.083101 | 4.277 |
| w23 | 44 | -0.01635 | -0.35 |
| w24 | 52 | -0.06303 | -0.192 |
| w25 | 38 | 0.09821 | 9.466 |
| w26 | 13 | -0.006068 | 1.76 |
| w27 | 42 | 0.08093 | 32.266 |
| w28 | 37 | -0.247 | -8.553 |
| w29 | 52 | -0.058177 | -0.29 |
| w30 | 15 | -0.101012 | -4.519 |
| w31 | 10 | 0.002298 | -2.771 |
| w32 | 50 | 0.115722 | -11.291 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.101197 | -3.914 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.037553 | 4.461 |
| w25 | 32 | 0.116568 | 14.049 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.033723 | -0.422 |
| w28 | 8 | -0.18152 | -2.624 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 1 | 0.046108 | 1.735 |
| w24 | 14 | 0.163001 | 25.507 |
| w25 | 36 | 0.098083 | 13.238 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.003969 | 2.342 |
| w28 | 8 | -0.116999 | -2.012 |
| w29 | 1 | -0.064975 | -0.67 |
| w30 | 14 | 0.160619 | 10.592 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 15 | 0.076046 | 13.676 |
| w25 | 28 | 0.042671 | 20.522 |
| w26 | 13 | 0.066568 | 2.376 |
| w27 | 7 | 0.066229 | 1.104 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.053988 | -3.131 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | -0.032168 | -3.751 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 37 | -0.014391 | 2.467 |
| w28 | 14 | -0.03204 | 0.678 |
| w29 | 12 | -0.120922 | -1.282 |
| w30 | 12 | -0.045721 | -4.834 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 12 | 0.12316 | 8.268 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.074862 | 3.07 |
| w14 | 39 | -0.095153 | 6.498 |
| w15 | 6 | -0.01382 | -3.805 |
| w16 | 33 | 0.02585 | 10.896 |
| w17 | 6 | 0.09686 | -1.517 |
| w18 | 8 | 0.028117 | 1.402 |
| w19 | 2 | 0.10726 | 2.477 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.146546 | 1.669 |
| w25 | 2 | 0.06607 | -2.937 |
| w26 | 6 | 0.14202 | 8.936 |
| w27 | 25 | -0.020797 | 5.138 |
| w28 | 3 | 0.014369 | 2.658 |
| w29 | 1 | -0.026631 | -1.999 |
| w30 | 34 | 0.114423 | 73.652 |
| w31 | 9 | 0.014291 | 2.323 |
| w32 | 19 | 0.073364 | 21.746 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 34 | -0.02935 | -2.924 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.105624 | 4.888 |
| w14 | 43 | -0.184817 | 2.99 |
| w15 | 40 | -0.121646 | 0.159 |
| w16 | 33 | -0.066249 | 5.711 |
| w17 | 8 | 0.132507 | 8.644 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.062871 | 1.166 |
| w20 | 2 | 0.098493 | -0.593 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.072781 | -4.278 |
| w23 | 5 | -0.027819 | 0.526 |
| w24 | 19 | -0.161049 | -5.062 |
| w25 | 1 | 0.131688 | 2.54 |
| w26 | 16 | 0.018145 | -3.08 |
| w27 | 10 | 0.000307 | 1.362 |
| w28 | 41 | 0.010267 | 1.62 |
| w29 | 25 | 0.169953 | 24.538 |
| w30 | 31 | -0.213325 | -14.224 |
| w31 | 11 | 0.312714 | 23.302 |
| w32 | 5 | 0.124721 | 11.538 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 7 | 0.114919 | 0.345 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.003686 | 0.692 |
| w23 | 4 | -0.063392 | 1.058 |
| w24 | 0 | None | 0.0 |
| w25 | 9 | 0.082964 | 2.857 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.08222 | -2.396 |
| w28 | 11 | 0.030675 | 1.302 |
| w29 | 15 | -0.111352 | -6.3 |
| w30 | 5 | -0.158069 | -4.101 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.057191 | -0.044 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.09136 | -4.267 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | -0.239057 | -15.219 |
| w25 | 20 | 0.069548 | -0.178 |
| w26 | 0 | None | 0.0 |
| w27 | 35 | -0.045369 | -6.911 |
| w28 | 12 | -0.099565 | -0.515 |
| w29 | 19 | 0.025625 | -3.95 |
| w30 | 5 | -0.184297 | -0.502 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 28 | -0.06289 | 4.908 |
| w23 | 33 | -0.03913 | -6.951 |
| w24 | 33 | 0.147765 | 70.829 |
| w25 | 32 | -0.137772 | -9.073 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.046122 | 1.609 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.041838 | -0.03 |
| w30 | 8 | -0.032646 | -4.505 |
| w31 | 0 | None | 0.0 |
| w32 | 20 | -0.026372 | -8.111 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | -0.211316 | -5.032 |
| w25 | 23 | -0.010996 | 4.333 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.025996 | -6.149 |
| w28 | 15 | -0.238054 | -12.327 |
| w29 | 1 | 0.039025 | 0.161 |
| w30 | 11 | -0.200842 | -8.886 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.077191 | -4.103 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.060682 | 2.016 |
| w23 | 1 | 0.033667 | 0.826 |
| w24 | 13 | -0.123911 | -2.13 |
| w25 | 30 | 0.137438 | 10.221 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.118645 | 2.919 |
| w28 | 9 | -0.213277 | -3.662 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | -0.005471 | -1.431 |
| w23 | 7 | 0.010674 | 0.469 |
| w24 | 13 | -0.134377 | -5.455 |
| w25 | 34 | 0.137683 | 14.151 |
| w26 | 9 | 0.06853 | 2.002 |
| w27 | 3 | 0.075813 | 2.284 |
| w28 | 8 | -0.32002 | -8.027 |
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
| w17 | 22 | 0.041155 | 3.716 |
| w18 | 1 | -0.087968 | -2.647 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 6 | 0.047308 | 0.616 |
| w22 | 10 | -0.045519 | -1.686 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | 0.011653 | 2.922 |
| w25 | 33 | 0.128481 | 38.464 |
| w26 | 13 | -0.039854 | -0.294 |
| w27 | 11 | 0.301843 | 41.231 |
| w28 | 14 | -0.099808 | -7.817 |
| w29 | 0 | -0.054819 | 0.0 |
| w30 | 9 | 0.011117 | 0.224 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 8 | 0.01743 | 0.203 |
| w28 | 7 | -0.092542 | 1.602 |
| w29 | 1 | 0.097003 | 0.733 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

