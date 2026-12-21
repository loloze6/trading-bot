# Backtest of 103-01.g1.b2_range-multiple-three-day-lift_1d

- Plan: `../../../../../03_test_plan/loop20261203b_r02_run/plans/103-01.g1.b2_range-multiple-three-day-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 8 | 0.019954 | 4.204 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | 0.020093 | -5.443 |
| w13 | 15 | -0.009556 | 2.885 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | 0.00394 | 11.119 |
| w19 | 5 | 0.008478 | -4.145 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.036446 | 24.926 |
| w23 | 7 | -0.106971 | -17.018 |
| w24 | 12 | 0.073079 | 40.737 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 19 | -0.143911 | -8.694 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.415209 | 22.396 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.096375 | 0.0 |
| w2 | 0 | 0.117249 | 0.0 |
| w3 | 0 | -0.130896 | 0.0 |
| w4 | 6 | -0.09871 | -5.041 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | -0.050534 | -3.557 |
| w8 | 12 | -0.018412 | -5.881 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 13 | -0.020541 | 0.927 |
| w14 | 10 | 0.058319 | 18.471 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 26 | 0.057634 | 3.768 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.008556 | -8.993 |
| w22 | 7 | 0.217606 | 22.248 |
| w23 | 22 | 0.099811 | 38.35 |
| w24 | 9 | -0.055851 | -19.935 |
| w25 | 30 | 0.067385 | 22.39 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.034722 | 30.554 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.156549 | 21.691 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.063789 | -9.467 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.069705 | -11.565 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.080882 | 5.887 |
| w14 | 11 | 0.282326 | 54.267 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.098964 | 4.934 |
| w18 | 35 | -0.008639 | 10.763 |
| w19 | 4 | 0.032931 | -3.307 |
| w21 | 0 | -0.239713 | 0.0 |
| w22 | 0 | -0.082434 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.06045 | 7.233 |
| w25 | 12 | 0.020453 | -4.443 |
| w26 | 3 | 0.018934 | -0.375 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.19115 | 30.425 |
| w30 | 9 | 0.055799 | 1.142 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.043523 | -1.778 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 7 | -0.001172 | 0.273 |
| w11 | 0 | -0.078046 | 0.0 |
| w12 | 9 | -0.006266 | -11.546 |
| w13 | 4 | -0.056403 | -0.607 |
| w14 | 12 | -0.00407 | 2.099 |
| w15 | 24 | 0.135571 | 24.16 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | -0.162028 | -30.022 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 24 | 0.054369 | 20.996 |
| w23 | 7 | 0.228986 | 56.591 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | 0.002228 | -6.844 |
| w27 | 9 | 0.016409 | 2.905 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.023369 | 4.746 |
| w30 | 21 | -0.128753 | 3.718 |
| w31 | 6 | 0.006666 | -19.357 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 9 | -0.133565 | -9.203 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | -0.037665 | -3.533 |
| w8 | 16 | 0.120756 | 15.267 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.100098 | -2.168 |
| w11 | 7 | -0.002714 | -0.925 |
| w12 | 10 | -0.087357 | -17.207 |
| w13 | 13 | 0.086214 | 36.186 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 21 | -0.126247 | -19.082 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.000318 | -7.603 |
| w24 | 11 | -0.070366 | -5.491 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.157787 | 14.239 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.128261 | 32.69 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 11 | -0.163112 | -24.501 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.001349 | 6.942 |
| w23 | 7 | -0.178869 | -31.608 |
| w24 | 9 | 0.09107 | 42.428 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.37 | 53.196 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.130185 | 6.86 |
| w30 | 2 | 0.021608 | 7.232 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | 0.141078 | 25.096 |
| w16 | 9 | -0.132779 | 1.998 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | 0.074694 | 5.008 |
| w19 | 24 | 0.053406 | -7.526 |
| w20 | 0 | None | 0.0 |
| w21 | 21 | 0.105562 | 2.128 |
| w22 | 37 | 0.068839 | 28.642 |
| w23 | 6 | 0.00885 | -0.877 |
| w24 | 14 | 0.007375 | 11.287 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.002898 | -5.605 |
| w30 | 12 | 0.053067 | -25.099 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.188056 | -10.236 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 14 | 0.174269 | 39.954 |
| w19 | 8 | -0.086193 | -15.078 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.129016 | -27.278 |
| w22 | 4 | -0.109063 | -3.277 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.010507 | 19.762 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.140171 | 36.496 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.048349 | 6.534 |
| w30 | 12 | 0.10681 | -4.715 |
| w31 | 0 | None | 0.0 |
| w32 | 19 | -0.024135 | -18.167 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | 0.01932 | -0.224 |
| w19 | 0 | None | 0.0 |
| w20 | 13 | -0.072714 | -8.301 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | 0.074892 | 23.477 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.39377 | 49.496 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.084693 | 3.089 |
| w31 | 26 | -0.148244 | 2.584 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | -0.07164 | -18.46 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 32 | -0.01595 | -6.908 |
| w23 | 5 | -0.036391 | -2.924 |
| w24 | 11 | 0.014063 | 14.888 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.037129 | 0.512 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.036135 | -4.87 |
| w30 | 14 | 0.005626 | -13.674 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.023406 | 5.329 |
| w24 | 3 | 0.177321 | 38.344 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.10206 | 17.232 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.014505 | -5.86 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.013212 | 2.265 |
| w27 | 15 | -0.041581 | 1.74 |
| w28 | 1 | -0.078974 | -2.146 |
| w29 | 12 | 0.041084 | -7.812 |
| w30 | 17 | 0.076984 | 25.56 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | -0.031621 | 15.586 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.102584 | 13.413 |
| w30 | 9 | -0.006481 | 5.892 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 7 | -0.006491 | -5.964 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.046858 | -0.843 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 7 | 0.100793 | -4.156 |
| w16 | 7 | 0.010351 | 21.645 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | 0.036955 | 10.024 |
| w19 | 29 | -0.100582 | -18.041 |
| w20 | 5 | -0.062384 | -4.39 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | 0.17373 | 4.712 |
| w25 | 5 | 0.134262 | -0.856 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.02738 | 1.195 |
| w30 | 2 | -0.005985 | 1.323 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 4 | -0.010024 | -3.959 |
| w9 | 0 | None | 0.0 |
| w10 | 12 | -0.152275 | -6.474 |
| w11 | 10 | -0.026565 | 1.859 |
| w12 | 9 | -0.126275 | -7.738 |
| w13 | 10 | -0.016901 | 8.559 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 20 | -0.052604 | -24.257 |
| w19 | 13 | -0.116773 | -26.655 |
| w20 | 0 | 0.064869 | 0.0 |
| w21 | 4 | 0.022573 | 2.097 |
| w22 | 32 | 0.093611 | 23.337 |
| w23 | 32 | 0.020179 | -14.384 |
| w24 | 14 | 0.007714 | -1.069 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 29 | 0.177769 | 30.464 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.131212 | -13.776 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.093917 | 8.932 |
| w23 | 15 | 0.101693 | -10.726 |
| w24 | 21 | -0.078941 | -1.981 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.074992 | 32.285 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.250154 | 40.921 |
| w30 | 2 | -0.339449 | 2.897 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.201071 | 35.753 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 6 | -0.16952 | -32.402 |
| w22 | 26 | 0.072196 | 19.305 |
| w23 | 25 | -0.178296 | -20.079 |
| w24 | 16 | 0.119203 | 39.367 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.084616 | -7.421 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.071417 | 3.824 |
| w30 | 5 | 0.080143 | 11.774 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.323663 | 17.679 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.021523 | 7.344 |
| w23 | 0 | None | 0.0 |
| w24 | 19 | -0.040279 | 0.213 |
| w25 | 2 | 0.163046 | 4.659 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.059426 | 1.239 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.099567 | -8.653 |
| w30 | 7 | 0.015606 | -3.464 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | 0.070263 | 21.161 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 14 | -0.020604 | 0.505 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | 0.063149 | -6.505 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | 0.062386 | 11.871 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 23 | 0.062286 | -12.404 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.152886 | -9.802 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | 0.137644 | 19.658 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.032919 | 21.316 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 17 | 0.070019 | 8.087 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.160604 | -3.242 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.005108 | 1.094 |
| w23 | 9 | -0.078638 | -13.318 |
| w24 | 8 | 0.077389 | 24.036 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | -0.033886 | -0.693 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | -0.026457 | -13.558 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 7 | -0.056191 | -8.932 |
| w32 | 12 | -0.078673 | -16.758 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 13 | -0.000383 | -3.184 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.620212 | 54.371 |
| w22 | 21 | 0.036554 | 18.427 |
| w23 | 13 | -0.1856 | -26.283 |
| w24 | 17 | -0.041377 | -2.072 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.133714 | 20.299 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | -0.087165 | 0.239 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.030164 | -5.131 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 25 | 0.022733 | -8.826 |
| w30 | 22 | 0.009398 | -11.729 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.006887 | -4.435 |

