# Backtest of 060-01.g1.d2_wide-day-close-location-graded-fade_1d

- Plan: `../../../../../03_test_plan/night8_risingagitated_run/plans/060-01.g1.d2_wide-day-close-location-graded-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.038411 | 0.896 |
| w2 | 1 | 0.009835 | 0.018 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | -0.020389 | -1.338 |
| w8 | 0 | None | 0.0 |
| w9 | 6 | 0.130335 | 12.947 |
| w10 | 1 | 0.035091 | 0.533 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | -0.204345 | -7.991 |
| w13 | 7 | 0.03816 | 1.242 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.092831 | 7.888 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | 0.063838 | 7.775 |
| w21 | 9 | 0.093314 | 6.718 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.091751 | 3.946 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.051781 | 2.362 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | 0.025903 | 2.638 |
| w31 | 9 | 0.064911 | 6.904 |
| w32 | 4 | -0.07837 | -3.527 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 2 | -0.047797 | -1.676 |
| w8 | 0 | None | 0.0 |
| w9 | 11 | 0.028792 | 2.137 |
| w10 | 2 | 0.000823 | -0.508 |
| w11 | 1 | -0.000973 | -0.138 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.097407 | 4.563 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | -0.1013 | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | -0.06862 | -2.349 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.032699 | 0.97 |
| w24 | 2 | 0.003624 | -0.595 |
| w25 | 0 | None | 0.0 |
| w26 | 10 | 0.105567 | 8.714 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.111133 | 5.787 |
| w29 | 1 | 0.031273 | 0.415 |
| w30 | 3 | -0.023638 | -0.978 |
| w31 | 4 | 0.067829 | 3.353 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 4 | 0.060193 | 4.276 |
| w13 | 7 | 0.139723 | 12.366 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 2 | 0.113433 | 2.606 |
| w17 | 3 | 0.148036 | 5.593 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.079767 | 2.558 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.013245 | 0.028 |
| w25 | 2 | -0.128472 | -3.575 |
| w26 | 1 | -0.021193 | -0.744 |
| w27 | 1 | 0.000951 | -0.526 |
| w28 | 6 | 0.108992 | 5.969 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.018746 | 1.576 |
| w31 | 4 | 0.091214 | 3.747 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 4 | 0.053698 | 1.808 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.029615 | 0.751 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | -0.067456 | -0.544 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | -0.039807 | -3.85 |
| w21 | 4 | -0.055766 | -2.597 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.071615 | 3.833 |
| w24 | 5 | -0.123082 | -4.724 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.02956 | 0.749 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.043552 | 1.85 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.196181 | 8.453 |
| w31 | 1 | 0.026121 | 0.55 |
| w32 | 9 | -0.025595 | 0.152 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 15 | 0.031482 | 9.211 |
| w10 | 3 | 0.109399 | 3.33 |
| w11 | 0 | None | 0.0 |
| w12 | 2 | -0.011923 | -0.632 |
| w13 | 5 | 0.078379 | 3.591 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.11494 | 3.548 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.028676 | -1.481 |
| w20 | 11 | 0.059919 | 8.215 |
| w21 | 4 | 0.053998 | 2.089 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.114962 | 10.906 |
| w27 | 7 | 0.040633 | 0.61 |
| w28 | 13 | 0.294438 | 42.053 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.045586 | -2.284 |
| w31 | 7 | 0.074627 | 6.234 |
| w32 | 4 | -0.077733 | -4.316 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.04038 | -0.456 |
| w20 | 4 | -0.004761 | -0.266 |
| w21 | 1 | 0.075544 | 2.056 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.091369 | -1.376 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.213288 | -11.783 |
| w26 | 8 | 0.130737 | 10.369 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.02979 | 4.472 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.037173 | -1.066 |
| w31 | 9 | 0.120109 | 8.313 |
| w32 | 9 | -0.173515 | -15.965 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 3 | -0.073643 | -7.933 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.010939 | 0.28 |
| w21 | 1 | 0.068222 | 1.83 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.155542 | -2.655 |
| w26 | 15 | 0.042253 | 4.204 |
| w27 | 7 | -0.02698 | -6.534 |
| w28 | 13 | 0.095879 | 7.557 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.115354 | -4.935 |
| w31 | 1 | -0.006395 | -0.335 |
| w32 | 2 | 0.005295 | -0.055 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.098102 | 4.039 |
| w21 | 1 | 0.05556 | 1.407 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.130614 | 8.338 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.181491 | -4.051 |
| w26 | 7 | 0.149582 | 9.345 |
| w27 | 0 | None | 0.0 |
| w28 | 15 | -0.034583 | -5.027 |
| w29 | 1 | -0.054133 | -2.781 |
| w30 | 1 | 0.029002 | 0.848 |
| w31 | 4 | 0.087312 | 3.312 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | -0.014688 | -0.341 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.058868 | -4.44 |
| w26 | 1 | -0.07441 | -1.376 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.068811 | 2.52 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.059802 | -2.371 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.015094 | -0.815 |
| w26 | 12 | -0.067381 | -4.868 |
| w27 | 0 | None | 0.0 |
| w28 | 11 | 0.17243 | 13.769 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.060732 | -4.012 |
| w31 | 7 | 0.021459 | 1.904 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 9 | 0.06318 | 7.029 |
| w27 | 1 | 0.053125 | 0.88 |
| w28 | 12 | 0.172916 | 18.382 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.043669 | 1.735 |
| w31 | 4 | 0.0455 | 2.45 |
| w32 | 4 | 0.11863 | 8.713 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 14 | 0.211828 | 23.346 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.149308 | -9.122 |
| w31 | 6 | 0.080259 | 4.615 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 7 | -0.043291 | -1.274 |
| w31 | 4 | 0.046086 | 2.595 |
| w32 | 1 | -0.128866 | -3.666 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | 0.046663 | 0.327 |
| w11 | 0 | None | 0.0 |
| w12 | 8 | 0.124824 | 8.048 |
| w13 | 13 | 0.062159 | -0.722 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.025862 | -1.013 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.069933 | -1.827 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.09732 | 4.71 |
| w21 | 3 | -0.101443 | -3.788 |
| w22 | 1 | 0.139423 | 4.984 |
| w23 | 4 | -0.093102 | -3.974 |
| w24 | 0 | None | 0.0 |
| w25 | 10 | -0.064331 | -7.88 |
| w26 | 4 | -0.158529 | -15.965 |
| w27 | 2 | -0.047514 | -4.425 |
| w28 | 9 | 0.039884 | 1.908 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | -0.004234 | -1.218 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 0 | None | 0.0 |
| w12 | 0 | -0.011145 | 0.0 |
| w13 | 6 | 0.032773 | 0.37 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | -0.017354 | -1.134 |
| w20 | 4 | -0.02868 | -2.399 |
| w21 | 1 | 0.017085 | 0.411 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.095184 | -6.769 |
| w25 | 9 | -0.024743 | -2.564 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.163226 | -9.717 |
| w30 | 1 | -0.009284 | -1.269 |
| w31 | 3 | -0.020729 | -0.968 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.012559 | -0.162 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.102824 | 0.484 |
| w26 | 11 | 0.157466 | 15.193 |
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.074576 | 4.199 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.042073 | 2.18 |
| w31 | 2 | 0.074968 | 2.411 |
| w32 | 1 | 0.003267 | -0.278 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.063101 | 0.875 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | 0.144598 | 13.062 |
| w29 | 3 | 0.065566 | 0.838 |
| w30 | 8 | 0.041174 | 5.09 |
| w31 | 6 | 0.047579 | 2.83 |
| w32 | 2 | -0.032529 | -3.286 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 3 | -0.003046 | -0.244 |
| w26 | 6 | -0.062797 | -5.207 |
| w27 | 1 | 0.035617 | 0.661 |
| w28 | 7 | 0.237635 | 17.419 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.013665 | 1.66 |
| w31 | 4 | -0.055404 | -3.841 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.137857 | 4.224 |
| w28 | 4 | 0.208995 | 9.493 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.037102 | 2.184 |
| w31 | 4 | 0.033058 | 1.861 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 3 | -0.055158 | -6.239 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | 0.117664 | 9.551 |
| w27 | 1 | 0.022859 | 0.231 |
| w28 | 8 | 0.112047 | 7.876 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.296037 | -12.32 |
| w31 | 8 | 0.051697 | 3.497 |
| w32 | 6 | -0.010051 | -0.703 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | 0.012273 | 1.33 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.08064 | 4.687 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.083021 | -3.514 |
| w31 | 3 | 0.107201 | 4.67 |
| w32 | 1 | 0.157215 | 7.29 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | -0.045707 | -1.086 |
| w21 | 1 | 0.006136 | 0.039 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.097721 | -8.357 |
| w27 | 1 | 0.012317 | -0.273 |
| w28 | 14 | 0.146159 | 16.829 |
| w29 | 1 | -0.004611 | -0.231 |
| w30 | 5 | 0.03006 | 1.928 |
| w31 | 5 | 0.180323 | 9.517 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 8 | -0.077721 | -3.857 |
| w31 | 2 | 0.047026 | 1.34 |
| w32 | 0 | None | 0.0 |

