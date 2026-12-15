# Backtest of 103-02.g1.d1.b1_wide-day-lift-more-coins_1d

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.b1_wide-day-lift-more-coins_1d.md`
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
| w10 | 9 | 0.019954 | 3.368 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | 0.020093 | 0.681 |
| w13 | 14 | -0.009556 | -2.014 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | 0.00394 | 7.972 |
| w19 | 6 | 0.008478 | -3.276 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | 0.036446 | 21.024 |
| w23 | 8 | -0.106971 | -17.437 |
| w24 | 12 | 0.073079 | 15.198 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 18 | -0.143911 | -11.106 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.415209 | 25.986 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.096375 | 0.0 |
| w2 | 0 | 0.117249 | 0.0 |
| w3 | 0 | -0.130896 | 0.0 |
| w4 | 6 | -0.09871 | -7.122 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | -0.050534 | -4.561 |
| w8 | 11 | -0.018412 | -3.132 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 14 | -0.020541 | 0.194 |
| w14 | 10 | 0.058319 | 14.759 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | 0.057634 | 13.025 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 7 | 0.008556 | -11.2 |
| w22 | 7 | 0.217606 | 26.301 |
| w23 | 25 | 0.099811 | 36.784 |
| w24 | 10 | -0.055851 | -13.043 |
| w25 | 28 | 0.067385 | 26.824 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.034722 | 21.302 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | 0.156549 | 22.43 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.063789 | -8.071 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.069705 | -10.348 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.080882 | 8.379 |
| w14 | 10 | 0.282326 | 50.114 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.098964 | 3.068 |
| w18 | 37 | -0.008639 | 4.24 |
| w19 | 4 | 0.032931 | -0.364 |
| w21 | 0 | -0.239713 | 0.0 |
| w22 | 0 | -0.082434 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | 0.06045 | 9.425 |
| w25 | 11 | 0.020453 | -6.63 |
| w26 | 2 | 0.018934 | -0.458 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.19115 | 29.013 |
| w30 | 10 | 0.055799 | 0.671 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.043523 | 4.202 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 7 | -0.001172 | -0.438 |
| w11 | 0 | -0.078046 | 0.0 |
| w12 | 11 | -0.006266 | -6.867 |
| w13 | 6 | -0.056403 | -4.919 |
| w14 | 11 | -0.00407 | 2.996 |
| w15 | 25 | 0.135571 | 28.641 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | -0.162028 | -29.929 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | 0.054369 | 12.76 |
| w23 | 5 | 0.228986 | 35.073 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 21 | 0.002228 | -1.662 |
| w27 | 11 | 0.016409 | 3.684 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.023369 | 3.249 |
| w30 | 17 | -0.128753 | -13.886 |
| w31 | 6 | 0.006666 | -6.533 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 11 | -0.133565 | -6.696 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 3 | -0.037665 | -3.379 |
| w8 | 16 | 0.120756 | 17.367 |
| w9 | 0 | None | 0.0 |
| w10 | 5 | -0.100098 | -3.383 |
| w11 | 7 | -0.002714 | -1.04 |
| w12 | 8 | -0.087357 | -11.991 |
| w13 | 14 | 0.086214 | 29.223 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 22 | -0.126247 | -14.265 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.000318 | -8.529 |
| w24 | 12 | -0.070366 | -8.568 |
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
| w15 | 5 | 0.128261 | 20.007 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | -0.163112 | -19.86 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 26 | -0.001349 | 6.611 |
| w23 | 6 | -0.178869 | -28.964 |
| w24 | 12 | 0.09107 | 41.069 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.37 | 53.196 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.130185 | 7.54 |
| w30 | 4 | 0.021608 | 6.278 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | 0.141078 | 15.61 |
| w16 | 11 | -0.132779 | -6.849 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | 0.074694 | 3.841 |
| w19 | 27 | 0.053406 | 6.423 |
| w20 | 0 | None | 0.0 |
| w21 | 22 | 0.105562 | 7.41 |
| w22 | 36 | 0.068839 | 23.341 |
| w23 | 7 | 0.00885 | 2.237 |
| w24 | 14 | 0.007375 | 6.02 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | 0.002898 | -4.234 |
| w30 | 11 | 0.053067 | -3.768 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | -0.188056 | -14.463 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 12 | 0.174269 | 38.647 |
| w19 | 10 | -0.086193 | -13.595 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.129016 | -27.278 |
| w22 | 4 | -0.109063 | -3.091 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.010507 | 13.526 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.140171 | 36.496 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.048349 | 7.921 |
| w30 | 13 | 0.10681 | 2.502 |
| w31 | 0 | None | 0.0 |
| w32 | 17 | -0.024135 | -9.523 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 13 | 0.01932 | 1.508 |
| w19 | 0 | None | 0.0 |
| w20 | 11 | -0.072714 | -12.008 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | 0.074892 | 18.234 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.39377 | 30.467 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | 0.084693 | 3.765 |
| w31 | 25 | -0.148244 | -12.628 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 10 | -0.07164 | -12.123 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 32 | -0.01595 | -4.083 |
| w23 | 4 | -0.036391 | 0.096 |
| w24 | 9 | 0.014063 | 12.36 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | -0.037129 | -3.221 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.036135 | -2.457 |
| w30 | 15 | 0.005626 | -6.062 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 5 | -0.023406 | 2.315 |
| w24 | 3 | 0.177321 | 33.575 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.10206 | 18.869 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | 0.014505 | -6.426 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.013212 | -4.307 |
| w27 | 16 | -0.041581 | -1.09 |
| w28 | 1 | -0.078974 | -2.93 |
| w29 | 12 | 0.041084 | -0.219 |
| w30 | 16 | 0.076984 | 16.924 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | -0.031621 | 14.399 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.102584 | 12.305 |
| w30 | 11 | -0.006481 | -0.468 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 7 | -0.006491 | -4.24 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | 0.046858 | -1.169 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.100793 | -6.008 |
| w16 | 5 | 0.010351 | 9.594 |
| w17 | 0 | None | 0.0 |
| w18 | 21 | 0.036955 | 5.944 |
| w19 | 29 | -0.100582 | -17.896 |
| w20 | 5 | -0.062384 | -4.664 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 24 | 0.17373 | 11.919 |
| w25 | 5 | 0.134262 | 3.865 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 13 | 0.02738 | 2.749 |
| w30 | 2 | -0.005985 | 6.291 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 3 | -0.010024 | -1.963 |
| w9 | 0 | None | 0.0 |
| w10 | 9 | -0.152275 | -12.693 |
| w11 | 10 | -0.026565 | 0.002 |
| w12 | 7 | -0.126275 | -5.618 |
| w13 | 15 | -0.016901 | 2.061 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | -0.052604 | -14.687 |
| w19 | 14 | -0.116773 | -22.327 |
| w20 | 0 | 0.064869 | 0.0 |
| w21 | 4 | 0.022573 | 1.531 |
| w22 | 28 | 0.093611 | 18.643 |
| w23 | 34 | 0.020179 | -8.699 |
| w24 | 16 | 0.007714 | -1.199 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 29 | 0.177769 | 31.188 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.131212 | -13.836 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.093917 | 11.277 |
| w23 | 20 | 0.101693 | -0.216 |
| w24 | 22 | -0.078941 | -2.569 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.074992 | 31.758 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.250154 | 36.126 |
| w30 | 2 | -0.339449 | -6.176 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.201071 | 36.114 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.16952 | -29.385 |
| w22 | 28 | 0.072196 | 18.209 |
| w23 | 25 | -0.178296 | -17.949 |
| w24 | 15 | 0.119203 | 29.713 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.084616 | -7.421 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.071417 | 2.984 |
| w30 | 5 | 0.080143 | 8.613 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.323663 | 21.697 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.021523 | 3.728 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | -0.040279 | 8.934 |
| w25 | 2 | 0.163046 | 3.162 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.059426 | 5.305 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.099567 | -9.132 |
| w30 | 7 | 0.015606 | -0.71 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | 0.070263 | 15.179 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 15 | -0.020604 | 0.794 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.063149 | 12.043 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | 0.062386 | 15.524 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 25 | 0.062286 | -6.906 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.152886 | -10.167 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 13 | 0.137644 | 14.832 |
| w23 | 0 | None | 0.0 |
| w24 | 15 | -0.032919 | 6.599 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | 0.070019 | 20.871 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.160604 | -5.502 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.005108 | 1.094 |
| w23 | 11 | -0.078638 | -15.493 |
| w24 | 11 | 0.077389 | 22.24 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 20 | -0.033886 | -2.114 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.026457 | -6.086 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 7 | -0.056191 | -4.432 |
| w32 | 13 | -0.078673 | -13.089 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 15 | -0.000383 | -5.765 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.620212 | 42.669 |
| w22 | 26 | 0.036554 | 11.581 |
| w23 | 14 | -0.1856 | -24.024 |
| w24 | 16 | -0.041377 | -2.656 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.133714 | 22.268 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.087165 | -3.815 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.030164 | -0.052 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 25 | 0.022733 | 4.1 |
| w30 | 25 | 0.009398 | 1.673 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.006887 | -0.605 |

