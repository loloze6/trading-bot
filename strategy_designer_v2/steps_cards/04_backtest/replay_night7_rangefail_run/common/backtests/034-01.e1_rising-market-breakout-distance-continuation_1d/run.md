# Backtest of 034-01.e1_rising-market-breakout-distance-continuation_1d

- Plan: `../../../../../03_test_plan/replay_night7_rangefail_run/plans/034-01.e1_rising-market-breakout-distance-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 12 | -0.030376 | 0.97 |
| w2 | 15 | 0.15552 | 34.975 |
| w3 | 28 | 0.062017 | 18.527 |
| w4 | 25 | -0.060484 | -17.705 |
| w5 | 21 | -0.004243 | 27.17 |
| w6 | 27 | 0.169642 | 44.502 |
| w7 | 0 | 0.009026 | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.022045 | -3.588 |
| w11 | 23 | 0.048175 | 35.55 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 14 | -0.057954 | 4.308 |
| w15 | 28 | 0.073216 | 31.497 |
| w16 | 16 | 0.079031 | 23.735 |
| w17 | 0 | -0.021225 | 0.0 |
| w18 | 2 | -0.135257 | -2.508 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.079094 | 4.783 |
| w23 | 6 | 0.023736 | -0.252 |
| w24 | 7 | 0.116922 | 10.649 |
| w25 | 19 | -0.004351 | 13.213 |
| w26 | 2 | -0.076626 | -2.537 |
| w27 | 15 | 0.100348 | 8.717 |
| w28 | 3 | -0.058617 | -0.964 |
| w29 | 14 | -0.051145 | -1.377 |
| w30 | 4 | 0.046235 | 0.491 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 9 | 0.025294 | -3.156 |
| w3 | 0 | None | 0.0 |
| w4 | 4 | 0.01713 | 0.86 |
| w5 | 13 | -0.01872 | 0.532 |
| w6 | 18 | 0.181507 | 42.998 |
| w7 | 2 | 0.065661 | 0.063 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | 0.088418 | 7.671 |
| w11 | 8 | -0.037764 | -2.095 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | 0.002955 | -1.445 |
| w15 | 9 | 0.080862 | 10.144 |
| w16 | 21 | 0.002491 | 5.528 |
| w17 | 2 | -0.058288 | -5.777 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 14 | -0.151355 | -1.366 |
| w23 | 1 | 0.002444 | -1.389 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.119416 | -1.32 |
| w26 | 1 | -0.009587 | -1.339 |
| w27 | 4 | 0.121583 | 8.76 |
| w28 | 3 | -0.039058 | -2.714 |
| w29 | 2 | -0.019857 | -4.159 |
| w30 | 1 | -0.49182 | -8.07 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | -0.031878 | -0.372 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | -0.129326 | 0.0 |
| w15 | 8 | 0.223446 | 110.132 |
| w16 | 9 | 0.088826 | 22.314 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.359994 | -5.069 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.049479 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.12189 | -0.95 |
| w24 | 4 | -0.053392 | -2.553 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.241727 | 9.279 |
| w28 | 4 | 0.052456 | 4.401 |
| w29 | 4 | -0.068775 | 0.406 |
| w30 | 2 | 0.002592 | -0.589 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 9 | -0.043929 | 1.522 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.056823 | -2.679 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.191648 | -9.697 |
| w16 | 14 | 0.064699 | 5.899 |
| w17 | 2 | 0.000907 | -0.721 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.018843 | -3.167 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.129623 | -5.302 |
| w25 | 9 | 0.133876 | 19.336 |
| w26 | 1 | 0.03529 | -1.377 |
| w27 | 4 | -0.031755 | -1.427 |
| w28 | 0 | -0.095999 | 0.0 |
| w29 | 11 | -0.183191 | -7.636 |
| w30 | 2 | -0.140304 | -2.384 |
| w31 | 1 | -0.057365 | -1.083 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 17 | 0.27389 | 60.169 |
| w5 | 29 | 0.038538 | 41.375 |
| w6 | 17 | 0.188072 | 23.169 |
| w7 | 9 | 0.090798 | 6.91 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 11 | 0.100888 | 22.265 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 16 | -0.006524 | 33.095 |
| w15 | 16 | -0.047884 | -11.595 |
| w16 | 25 | 0.116269 | 26.686 |
| w17 | 11 | -0.09612 | 11.748 |
| w18 | 12 | -0.049545 | 0.587 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.014221 | 2.748 |
| w23 | 4 | -0.113947 | -2.881 |
| w24 | 7 | 0.002812 | 2.007 |
| w25 | 13 | 0.015985 | 16.165 |
| w26 | 2 | 0.081661 | 1.749 |
| w27 | 3 | -0.079613 | -0.505 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.002392 | 0.11 |
| w30 | 1 | -0.13343 | -1.237 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 1 | -0.142888 | -2.998 |
| w14 | 18 | -0.024437 | 29.62 |
| w15 | 8 | -0.058318 | -5.458 |
| w16 | 23 | 0.158088 | 29.561 |
| w17 | 15 | 0.054051 | 18.078 |
| w18 | 1 | -0.136505 | -1.575 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.022093 | -0.684 |
| w24 | 8 | 0.182448 | 11.392 |
| w25 | 12 | 0.066249 | 6.372 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.016921 | 0.385 |
| w28 | 1 | -0.035107 | -1.203 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.06537 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.099548 | -1.196 |
| w16 | 16 | 0.0346 | 15.503 |
| w17 | 2 | 0.020289 | -2.167 |
| w18 | 7 | -0.192422 | -3.115 |
| w19 | 0 | -0.157009 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.162156 | 0.307 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.083883 | -5.224 |
| w25 | 10 | -0.03253 | -1.858 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 2 | -0.035879 | -3.481 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.083804 | 3.805 |
| w25 | 15 | 0.116903 | 1.624 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.000186 | 3.081 |
| w28 | 2 | 0.062985 | 0.02 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 12 | -0.150696 | -8.182 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.222132 | -4.11 |
| w23 | 15 | 0.067602 | -3.987 |
| w24 | 24 | 0.033792 | 10.675 |
| w25 | 20 | 0.019852 | 0.937 |
| w26 | 4 | 0.011367 | 0.881 |
| w27 | 21 | 0.035024 | 22.033 |
| w28 | 3 | 0.024039 | -0.017 |
| w29 | 25 | -0.137275 | -9.086 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.049388 | -3.782 |
| w32 | 23 | 0.049946 | -2.098 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.229821 | -3.156 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | -0.051012 | 1.975 |
| w25 | 17 | 0.087713 | 1.04 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.021676 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 11 | 0.074724 | 24.053 |
| w25 | 9 | 0.028236 | 0.297 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.107198 | -1.636 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.021017 | 1.161 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.123905 | 21.697 |
| w25 | 14 | -0.132208 | 0.774 |
| w26 | 3 | -0.0608 | -2.292 |
| w27 | 1 | -0.037442 | -3.809 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.092217 | 0.0 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 19 | 0.065181 | 8.607 |
| w28 | 3 | 0.038001 | -0.521 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.113431 | -1.976 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 2 | 0.096392 | 1.586 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.02235 | -0.282 |
| w14 | 12 | -0.059395 | -0.99 |
| w15 | 0 | None | 0.0 |
| w16 | 15 | 0.041351 | 9.683 |
| w17 | 1 | 0.056631 | 0.681 |
| w18 | 2 | -0.105722 | 1.041 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | -0.040027 | 0.0 |
| w26 | 5 | 0.130933 | 3.604 |
| w27 | 9 | -0.025121 | 7.076 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 29 | 0.060869 | 59.384 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.093429 | 25.181 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | 0.00559 | -1.607 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 18 | -0.227115 | -2.915 |
| w15 | 15 | -0.141895 | -6.26 |
| w16 | 21 | -0.107639 | 3.341 |
| w17 | 3 | 0.025233 | -0.884 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.046496 | -6.419 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.169383 | -1.905 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.057471 | -0.738 |
| w27 | 2 | -0.007662 | -0.772 |
| w28 | 9 | 0.147381 | 5.91 |
| w29 | 12 | 0.092434 | 8.699 |
| w30 | 10 | -0.23581 | -9.141 |
| w31 | 4 | 0.267333 | 22.979 |
| w32 | 3 | 0.105947 | 12.68 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 2 | -0.082348 | -1.006 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.045302 | -0.375 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.024626 | -0.541 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.092455 | -1.968 |
| w28 | 1 | None | -0.024 |
| w29 | 5 | -0.101338 | -1.828 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.102082 | -0.893 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.079007 | -4.831 |
| w25 | 9 | 0.04745 | 1.13 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.061284 | 7.862 |
| w28 | 1 | -0.099114 | -1.802 |
| w29 | 9 | 0.026713 | -2.668 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 11 | -0.099031 | 3.322 |
| w23 | 7 | -0.018178 | -1.762 |
| w24 | 24 | 0.128699 | 57.984 |
| w25 | 5 | -0.124271 | -6.544 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.076604 | 0.038 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.091628 | -0.895 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.116046 | -6.532 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 4 | -0.171034 | -2.105 |
| w25 | 8 | -0.164382 | -7.147 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.086839 | -2.412 |
| w28 | 1 | -0.150434 | -3.346 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.090884 | -0.66 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.149551 | -0.691 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.041303 | -0.149 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.199934 | -1.64 |
| w25 | 10 | 0.068336 | 3.811 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.009871 | -1.123 |
| w23 | 2 | 0.023362 | -0.351 |
| w24 | 6 | -0.106004 | -0.219 |
| w25 | 13 | 0.06657 | 13.472 |
| w26 | 1 | -0.016524 | 0.287 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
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
| w17 | 7 | 0.045194 | 0.484 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.034705 | -0.622 |
| w22 | 2 | -0.072271 | -0.304 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.02149 | -1.649 |
| w25 | 12 | 0.079307 | 34.499 |
| w26 | 2 | -0.041319 | -0.281 |
| w27 | 10 | 0.382377 | 37.398 |
| w28 | 1 | -0.075737 | -2.188 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.138055 | 1.523 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 3 | 0.047091 | -1.226 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

