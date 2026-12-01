# Backtest of 034-02_rising-break-swings-continues_1d

- Plan: `../../../../../03_test_plan/replay_night7_rangefail_run/plans/034-02_rising-break-swings-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | -0.030376 | 9.4 |
| w2 | 10 | 0.15552 | 42.345 |
| w3 | 27 | 0.062017 | 39.484 |
| w4 | 24 | -0.060484 | -23.939 |
| w5 | 21 | -0.004243 | 24.338 |
| w6 | 22 | 0.169642 | 65.774 |
| w7 | 0 | 0.009026 | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.022045 | -3.371 |
| w11 | 18 | 0.048175 | 29.184 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 12 | -0.057954 | 12.57 |
| w15 | 22 | 0.073216 | 50.35 |
| w16 | 12 | 0.079031 | 9.014 |
| w17 | 0 | -0.021225 | 0.0 |
| w18 | 2 | -0.135257 | -1.988 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | -0.079094 | 3.846 |
| w23 | 5 | 0.023736 | -0.818 |
| w24 | 7 | 0.116922 | 9.423 |
| w25 | 14 | -0.004351 | 9.701 |
| w26 | 3 | -0.076626 | -0.125 |
| w27 | 13 | 0.100348 | 9.134 |
| w28 | 2 | -0.058617 | -0.467 |
| w29 | 12 | -0.051145 | -1.712 |
| w30 | 3 | 0.046235 | 0.639 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 9 | 0.025294 | -4.77 |
| w3 | 0 | None | 0.0 |
| w4 | 4 | 0.01713 | 0.747 |
| w5 | 10 | -0.01872 | 12.905 |
| w6 | 16 | 0.181507 | 53.77 |
| w7 | 2 | 0.065661 | 0.288 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | 0.088418 | 8.683 |
| w11 | 7 | -0.037764 | 4.68 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 3 | 0.002955 | -2.889 |
| w15 | 9 | 0.080862 | 12.231 |
| w16 | 14 | 0.002491 | 15.69 |
| w17 | 2 | -0.058288 | -1.881 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.151355 | -4.34 |
| w23 | 1 | 0.002444 | -1.195 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.119416 | -1.445 |
| w26 | 1 | -0.009587 | -1.531 |
| w27 | 4 | 0.121583 | 9.6 |
| w28 | 3 | -0.039058 | -2.487 |
| w29 | 2 | -0.019857 | -3.589 |
| w30 | 1 | -0.49182 | -8.539 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 1 | -0.031878 | -3.153 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | -0.129326 | 0.0 |
| w15 | 6 | 0.223446 | 138.773 |
| w16 | 7 | 0.088826 | 36.661 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.359994 | -5.238 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.049479 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | -0.12189 | 2.443 |
| w24 | 4 | -0.053392 | -2.265 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.241727 | 8.507 |
| w28 | 5 | 0.052456 | 1.29 |
| w29 | 3 | -0.068775 | -0.993 |
| w30 | 2 | 0.002592 | -0.127 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 11 | -0.043929 | -1.145 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.056823 | -3.263 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.191648 | -4.341 |
| w16 | 14 | 0.064699 | 12.012 |
| w17 | 2 | 0.000907 | -1.734 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.018843 | -5.396 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.129623 | -3.572 |
| w25 | 8 | 0.133876 | 21.895 |
| w26 | 1 | 0.03529 | -1.253 |
| w27 | 2 | -0.031755 | -4.154 |
| w28 | 0 | -0.095999 | 0.0 |
| w29 | 11 | -0.183191 | -10.435 |
| w30 | 2 | -0.140304 | -4.235 |
| w31 | 1 | -0.057365 | -1.474 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 14 | 0.27389 | 149.02 |
| w5 | 24 | 0.038538 | 47.878 |
| w6 | 13 | 0.188072 | 19.914 |
| w7 | 6 | 0.090798 | 8.96 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 9 | 0.100888 | 30.465 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 12 | -0.006524 | 49.864 |
| w15 | 13 | -0.047884 | -15.293 |
| w16 | 25 | 0.116269 | 21.894 |
| w17 | 8 | -0.09612 | 11.448 |
| w18 | 14 | -0.049545 | 0.898 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.014221 | 0.969 |
| w23 | 4 | -0.113947 | -2.611 |
| w24 | 4 | 0.002812 | 0.567 |
| w25 | 13 | 0.015985 | 13.712 |
| w26 | 2 | 0.081661 | 1.287 |
| w27 | 3 | -0.079613 | -0.276 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.002392 | -0.189 |
| w30 | 1 | -0.13343 | -3.627 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 1 | -0.142888 | -3.79 |
| w14 | 16 | -0.024437 | 47.682 |
| w15 | 7 | -0.058318 | 0.849 |
| w16 | 24 | 0.158088 | 38.248 |
| w17 | 13 | 0.054051 | 25.82 |
| w18 | 1 | -0.136505 | -1.672 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | -0.022093 | -0.39 |
| w24 | 7 | 0.182448 | 33.912 |
| w25 | 10 | 0.066249 | 6.488 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.016921 | 0.615 |
| w28 | 1 | -0.035107 | -1.444 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.06537 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.099548 | -5.459 |
| w16 | 14 | 0.0346 | 14.08 |
| w17 | 2 | 0.020289 | -3.809 |
| w18 | 6 | -0.192422 | -1.02 |
| w19 | 0 | -0.157009 | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | -0.162156 | -1.285 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.083883 | -2.265 |
| w25 | 5 | -0.03253 | 6.643 |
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
| w18 | 2 | -0.035879 | -5.548 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 9 | 0.083804 | 3.139 |
| w25 | 11 | 0.116903 | 6.902 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | -0.000186 | 2.281 |
| w28 | 2 | 0.062985 | -0.318 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 12 | -0.150696 | -8.363 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.222132 | -0.785 |
| w23 | 17 | 0.067602 | -8.993 |
| w24 | 24 | 0.033792 | 5.838 |
| w25 | 18 | 0.019852 | 1.924 |
| w26 | 4 | 0.011367 | 0.051 |
| w27 | 18 | 0.035024 | 32.319 |
| w28 | 3 | 0.024039 | -2.515 |
| w29 | 24 | -0.137275 | -6.751 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.049388 | -2.899 |
| w32 | 17 | 0.049946 | -2.725 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.229821 | -2.996 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.051012 | 8.46 |
| w25 | 12 | 0.087713 | 12.727 |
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
| w24 | 9 | 0.074724 | 26.008 |
| w25 | 7 | 0.028236 | 3.448 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.107198 | -0.604 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.021017 | 2.695 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 6 | 0.123905 | 21.953 |
| w25 | 13 | -0.132208 | 15.252 |
| w26 | 3 | -0.0608 | 0.025 |
| w27 | 1 | -0.037442 | -3.002 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.092217 | 0.0 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 18 | 0.065181 | 10.658 |
| w28 | 3 | 0.038001 | -1.298 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.113431 | -2.01 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 3 | 0.096392 | 2.185 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.02235 | -2.295 |
| w14 | 7 | -0.059395 | 17.457 |
| w15 | 0 | None | 0.0 |
| w16 | 12 | 0.041351 | 15.819 |
| w17 | 2 | 0.056631 | -0.2 |
| w18 | 2 | -0.105722 | 1.262 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | -0.040027 | 0.0 |
| w26 | 4 | 0.130933 | 4.933 |
| w27 | 8 | -0.025121 | 9.101 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 22 | 0.060869 | 78.637 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.093429 | 25.169 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | 0.00559 | -0.463 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 15 | -0.227115 | 5.996 |
| w15 | 14 | -0.141895 | -4.158 |
| w16 | 17 | -0.107639 | 10.421 |
| w17 | 3 | 0.025233 | -3.562 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | -0.046496 | -9.96 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.169383 | -2.025 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.057471 | -3.695 |
| w27 | 2 | -0.007662 | -1.79 |
| w28 | 8 | 0.147381 | 10.479 |
| w29 | 11 | 0.092434 | 7.015 |
| w30 | 10 | -0.23581 | -9.816 |
| w31 | 4 | 0.267333 | 9.748 |
| w32 | 3 | 0.105947 | 12.68 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 1 | -0.082348 | -2.182 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.045302 | -4.38 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.024626 | -1.105 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.092455 | -1.214 |
| w28 | 1 | None | -0.024 |
| w29 | 5 | -0.101338 | -4.649 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.102082 | -0.538 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.079007 | -5.07 |
| w25 | 9 | 0.04745 | 8.708 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | 0.061284 | 13.957 |
| w28 | 1 | -0.099114 | -2.728 |
| w29 | 9 | 0.026713 | -5.976 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 11 | -0.099031 | -0.754 |
| w23 | 5 | -0.018178 | -3.983 |
| w24 | 18 | 0.128699 | 119.056 |
| w25 | 5 | -0.124271 | -9.331 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.076604 | -0.091 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.091628 | -1.925 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.116046 | -7.764 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 3 | -0.171034 | -4.013 |
| w25 | 9 | -0.164382 | 1.726 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.086839 | -3.057 |
| w28 | 1 | -0.150434 | -4.605 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.090884 | -1.652 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.149551 | -1.008 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.041303 | -0.095 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.199934 | 0.819 |
| w25 | 8 | 0.068336 | 3.571 |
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
| w22 | 3 | -0.009871 | -2.879 |
| w23 | 2 | 0.023362 | -1.014 |
| w24 | 5 | -0.106004 | -1.386 |
| w25 | 13 | 0.06657 | 18.383 |
| w26 | 1 | -0.016524 | 0.285 |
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
| w17 | 6 | 0.045194 | -0.609 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.034705 | -0.461 |
| w22 | 2 | -0.072271 | -0.599 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.02149 | 1.353 |
| w25 | 9 | 0.079307 | 43.729 |
| w26 | 2 | -0.041319 | 0.01 |
| w27 | 8 | 0.382377 | 40.608 |
| w28 | 1 | -0.075737 | -1.896 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | 0.138055 | 1.593 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 3 | 0.047091 | -1.194 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

