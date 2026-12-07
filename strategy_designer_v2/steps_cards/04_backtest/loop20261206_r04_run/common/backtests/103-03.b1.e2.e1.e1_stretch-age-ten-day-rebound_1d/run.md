# Backtest of 103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound_1d

- Plan: `../../../../../03_test_plan/loop20261206_r04_run/plans/103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | None | 0.0 |
| w7 | 1 | 0.117028 | 20.237 |
| w8 | 2 | 0.08612 | -6.178 |
| w9 | 0 | None | 0.0 |
| w10 | 6 | -0.054531 | 7.489 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.076362 | 17.516 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.113153 | 26.455 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | 0.116886 | -9.464 |
| w21 | 1 | 0.104597 | 11.001 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.046154 | 8.804 |
| w28 | 7 | 0.179922 | 12.861 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.120099 | 18.789 |
| w32 | 2 | 0.045727 | 6.437 |

- LTCUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.02736 | 12.575 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | 0.030582 | 9.183 |
| w14 | 4 | -0.0473 | 4.084 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 9 | 0.085581 | 27.259 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 8 | 0.105323 | 1.414 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | -0.021681 | -4.508 |
| w24 | 1 | -0.015811 | 1.472 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.049196 | 2.577 |
| w27 | 1 | -0.065898 | -1.195 |
| w28 | 5 | 0.017041 | -0.489 |
| w29 | 2 | 0.110144 | 12.233 |
| w30 | 5 | -0.00739 | -6.156 |
| w31 | 3 | 0.04667 | -2.801 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 1320 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.104413 | 15.941 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | -0.046408 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.052708 | -2.075 |
| w32 | 2 | 0.035669 | 12.097 |

- BCHUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.074008 | 34.428 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.061965 | -22.355 |
| w21 | 2 | 0.00269 | -5.41 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | -0.000815 | -0.822 |
| w27 | 1 | -0.040047 | 0.753 |
| w28 | 5 | 0.090822 | 13.605 |
| w29 | 2 | 0.138746 | 10.311 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | 0.017818 | -6.849 |
| w32 | 10 | 0.120677 | 28.39 |

- ETHUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.117589 | 2.776 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 0.196735 | 32.696 |
| w21 | 11 | -0.039093 | -14.904 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.011101 | -3.018 |
| w27 | 2 | -0.083001 | 1.624 |
| w28 | 7 | 0.054587 | -7.887 |
| w29 | 1 | 0.047468 | 40.07 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | 0.100485 | 8.968 |
| w32 | 2 | 0.025636 | 2.469 |

- ADAUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.008289 | -9.506 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.033169 | 3.45 |
| w29 | 3 | 0.137723 | 15.302 |
| w30 | 5 | -0.099324 | -6.603 |
| w31 | 2 | 0.115276 | 8.76 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.007404 | -28.822 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.053343 | -6.167 |
| w29 | 1 | 0.04717 | 7.029 |
| w30 | 7 | -0.007257 | -16.153 |
| w31 | 3 | 0.203225 | 20.949 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 7 | -0.087659 | -25.83 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.084232 | 7.585 |
| w29 | 1 | -0.052686 | -8.156 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 5 | -0.056385 | -1.92 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | 0.048974 | -14.382 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.052369 | -26.681 |
| w31 | 11 | 0.032319 | -6.889 |
| w32 | 1 | 0.151933 | 15.776 |

- AVAXUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 9 | -0.022659 | -17.214 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 1 of 32 windows run. 31 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28, w29, w30, w31 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w32 | 0 | None | 0.0 |

- SUIUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1320 days asked).
- ZECUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.06596 | 24.771 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 17 | 0.114335 | 1.088 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.096983 | 16.316 |
| w26 | 2 | 0.070341 | 27.529 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.098911 | 2.461 |
| w29 | 2 | 0.10523 | 16.771 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | 0.190064 | 32.025 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 4 | 0.054938 | 16.508 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 6 | 0.121378 | 22.22 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.028118 | 0.106 |
| w26 | 1 | 0.06528 | 23.451 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.096797 | 28.432 |
| w32 | 6 | 0.014378 | 12.634 |

- CRVUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 5 | -0.045747 | -31.463 |
| w27 | 2 | -0.13694 | -1.493 |
| w28 | 3 | 0.139011 | 0.804 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.032499 | -5.357 |
| w29 | 2 | 0.16619 | 18.547 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.057512 | 0.714 |
| w32 | 2 | 0.010713 | -0.109 |

- INJUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 1 | 0.06351 | 19.653 |
| w30 | 9 | -0.020375 | -22.119 |
| w31 | 2 | 0.128869 | 10.067 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1320 days asked).
- FILUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 9 | 0.058286 | -11.349 |
| w29 | 2 | -0.104646 | 9.46 |
| w30 | 11 | 0.121388 | 21.434 |
| w31 | 2 | -0.157366 | -36.533 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 2 | -0.042012 | -21.842 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1320 days asked).
- DOGEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 1320 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.145499 | 28.978 |
| w27 | 1 | -0.042957 | 12.134 |
| w28 | 6 | 0.051736 | -2.338 |
| w29 | 5 | -0.081872 | 18.768 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 1320 days asked).
