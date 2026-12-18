# Backtest of 103-02.g1_calm-chop-width-graded-rise_1d

- Plan: `../../../../../03_test_plan/loop20261203b_r02_run/plans/103-02.g1_calm-chop-width-graded-rise_1d.md`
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
| w10 | 5 | 0.019954 | 6.198 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | 0.020093 | -4.247 |
| w13 | 14 | -0.009556 | -41.97 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | 0.00394 | 33.742 |
| w19 | 5 | 0.008478 | -1.955 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.036446 | 32.267 |
| w23 | 7 | -0.106971 | -17.63 |
| w24 | 7 | 0.073079 | 45.143 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.143911 | -9.544 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.415209 | 27.83 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.096375 | 0.0 |
| w2 | 0 | 0.117249 | 0.0 |
| w3 | 0 | -0.130896 | 0.0 |
| w4 | 5 | -0.09871 | 3.165 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | -0.050534 | 0.382 |
| w8 | 10 | -0.018412 | -9.676 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 11 | -0.020541 | -4.646 |
| w14 | 8 | 0.058319 | 21.714 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 23 | 0.057634 | 3.11 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | 0.008556 | -10.477 |
| w22 | 5 | 0.217606 | 19.88 |
| w23 | 18 | 0.099811 | 19.744 |
| w24 | 6 | -0.055851 | -19.056 |
| w25 | 22 | 0.067385 | 14.337 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.034722 | 30.33 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.156549 | 19.459 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.063789 | -10.589 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 6 | -0.069705 | -2.418 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.080882 | 2.214 |
| w14 | 12 | 0.282326 | 54.93 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.098964 | 4.608 |
| w18 | 31 | -0.008639 | 5.476 |
| w19 | 4 | 0.032931 | -3.557 |
| w21 | 0 | -0.239713 | 0.0 |
| w22 | 0 | -0.082434 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.06045 | 3.522 |
| w25 | 12 | 0.020453 | 4.958 |
| w26 | 2 | 0.018934 | 4.133 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.19115 | 39.838 |
| w30 | 8 | 0.055799 | -9.123 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.043523 | -6.642 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 4 | -0.001172 | 0.771 |
| w11 | 0 | -0.078046 | 0.0 |
| w12 | 8 | -0.006266 | -21.759 |
| w13 | 5 | -0.056403 | -0.252 |
| w14 | 9 | -0.00407 | -1.381 |
| w15 | 23 | 0.135571 | -4.776 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | -0.162028 | -39.262 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | 0.054369 | 24.579 |
| w23 | 6 | 0.228986 | 64.211 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.002228 | 0.578 |
| w27 | 5 | 0.016409 | 13.995 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.023369 | 7.407 |
| w30 | 20 | -0.128753 | 8.989 |
| w31 | 3 | 0.006666 | -11.925 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 11 | -0.133565 | 6.376 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | -0.037665 | 0.076 |
| w8 | 13 | 0.120756 | 0.801 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.100098 | -3.348 |
| w11 | 6 | -0.002714 | 4.885 |
| w12 | 9 | -0.087357 | -18.442 |
| w13 | 9 | 0.086214 | 38.802 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 17 | -0.126247 | -19.514 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.000318 | -12.556 |
| w24 | 9 | -0.070366 | -7.606 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.157787 | 14.677 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.128261 | 33.444 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 10 | -0.163112 | -24.051 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | -0.001349 | 6.251 |
| w23 | 5 | -0.178869 | -36.0 |
| w24 | 4 | 0.09107 | 32.045 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.37 | 47.787 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.130185 | 8.157 |
| w30 | 2 | 0.021608 | -0.241 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.141078 | 40.595 |
| w16 | 6 | -0.132779 | 15.952 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.074694 | 5.038 |
| w19 | 18 | 0.053406 | -9.128 |
| w20 | 0 | None | 0.0 |
| w21 | 11 | 0.105562 | -22.477 |
| w22 | 20 | 0.068839 | 19.167 |
| w23 | 6 | 0.00885 | -2.053 |
| w24 | 7 | 0.007375 | 6.661 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.002898 | -20.644 |
| w30 | 6 | 0.053067 | -20.402 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.188056 | -14.18 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | 0.174269 | 32.155 |
| w19 | 9 | -0.086193 | -18.519 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.129016 | -27.278 |
| w22 | 4 | -0.109063 | -0.684 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.010507 | 20.94 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.140171 | 42.814 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.048349 | 1.825 |
| w30 | 11 | 0.10681 | -9.972 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | -0.024135 | -30.267 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | 0.01932 | 1.446 |
| w19 | 0 | None | 0.0 |
| w20 | 9 | -0.072714 | -12.234 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.074892 | 18.106 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.39377 | 73.452 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.084693 | 6.695 |
| w31 | 14 | -0.148244 | -9.79 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | -0.07164 | -17.566 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 28 | -0.01595 | -8.994 |
| w23 | 3 | -0.036391 | -1.99 |
| w24 | 10 | 0.014063 | 8.991 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.037129 | 10.916 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.036135 | -14.725 |
| w30 | 10 | 0.005626 | -17.317 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 4 | -0.023406 | 1.674 |
| w24 | 2 | 0.177321 | 42.607 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.10206 | 24.806 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.014505 | -12.026 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.013212 | 5.484 |
| w27 | 12 | -0.041581 | 11.396 |
| w28 | 1 | -0.078974 | -2.99 |
| w29 | 10 | 0.041084 | -17.458 |
| w30 | 14 | 0.076984 | -2.565 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | -0.031621 | 19.982 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.102584 | 0.163 |
| w30 | 9 | -0.006481 | -3.356 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | -0.006491 | -12.207 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.046858 | -1.623 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.100793 | -1.978 |
| w16 | 5 | 0.010351 | 27.323 |
| w17 | 0 | None | 0.0 |
| w18 | 13 | 0.036955 | 25.595 |
| w19 | 22 | -0.100582 | -30.868 |
| w20 | 5 | -0.062384 | -11.593 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.17373 | -11.67 |
| w25 | 5 | 0.134262 | -10.777 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.02738 | -9.237 |
| w30 | 2 | -0.005985 | 1.107 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 4 | -0.010024 | -5.314 |
| w9 | 0 | None | 0.0 |
| w10 | 11 | -0.152275 | -1.913 |
| w11 | 8 | -0.026565 | 21.686 |
| w12 | 10 | -0.126275 | -13.729 |
| w13 | 9 | -0.016901 | 0.346 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 15 | -0.052604 | -18.643 |
| w19 | 10 | -0.116773 | -40.051 |
| w20 | 0 | 0.064869 | 0.0 |
| w21 | 4 | 0.022573 | 3.235 |
| w22 | 24 | 0.093611 | 27.03 |
| w23 | 23 | 0.020179 | -27.264 |
| w24 | 12 | 0.007714 | 7.752 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 28 | 0.177769 | 42.878 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.131212 | -24.193 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.093917 | 5.309 |
| w23 | 12 | 0.101693 | -32.964 |
| w24 | 18 | -0.078941 | -5.187 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.074992 | 59.023 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | 0.250154 | 35.88 |
| w30 | 4 | -0.339449 | -5.943 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.201071 | 38.524 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.16952 | -32.896 |
| w22 | 17 | 0.072196 | 8.074 |
| w23 | 22 | -0.178296 | -19.949 |
| w24 | 12 | 0.119203 | 42.705 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.084616 | -7.421 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 9 | 0.071417 | 8.699 |
| w30 | 5 | 0.080143 | -1.64 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.323663 | 11.336 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | -0.021523 | 37.303 |
| w23 | 0 | None | 0.0 |
| w24 | 13 | -0.040279 | 7.407 |
| w25 | 3 | 0.163046 | 11.408 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.059426 | 7.112 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.099567 | -5.787 |
| w30 | 7 | 0.015606 | -10.096 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | 0.070263 | 20.077 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 14 | -0.020604 | 7.642 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.063149 | -17.138 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 14 | 0.062386 | 1.514 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 15 | 0.062286 | -22.357 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.152886 | -15.29 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 11 | 0.137644 | 17.188 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.032919 | 21.287 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.070019 | 18.425 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.160604 | -4.021 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.005108 | 1.188 |
| w23 | 11 | -0.078638 | -20.181 |
| w24 | 6 | 0.077389 | 31.608 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | -0.033886 | 7.632 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.026457 | -18.194 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 6 | -0.056191 | -14.544 |
| w32 | 6 | -0.078673 | -11.582 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 12 | -0.000383 | -6.663 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.620212 | 55.497 |
| w22 | 19 | 0.036554 | 1.048 |
| w23 | 12 | -0.1856 | -25.756 |
| w24 | 11 | -0.041377 | -6.579 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.133714 | 17.155 |
| w28 | 0 | None | 0.0 |
| w29 | 10 | -0.087165 | -13.22 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.030164 | -9.58 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.022733 | -23.966 |
| w30 | 18 | 0.009398 | -25.274 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.006887 | -11.277 |

