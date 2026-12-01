# Backtest of 070-01.b1.b1_calm-decline-depth-fade_1d

- Plan: `../../../../../03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.b1.b1_calm-decline-depth-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 11 | 0.189857 | 18.947 |
| w9 | 15 | 0.080516 | 25.807 |
| w10 | 1 | -0.078295 | -2.444 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | -0.122477 | -7.559 |
| w13 | 5 | 0.068871 | 4.051 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | 0.003439 | 0.259 |
| w20 | 1 | -0.012666 | -0.092 |
| w21 | 10 | -0.086483 | -4.82 |
| w22 | 0 | 0.006236 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.059371 | 1.29 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.132361 | -5.871 |
| w31 | 2 | -0.024413 | -1.91 |
| w32 | 6 | -0.05281 | -2.786 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.028682 | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 15 | 0.199396 | 24.444 |
| w9 | 17 | 0.182255 | 33.684 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 10 | -0.076979 | -7.42 |
| w13 | 5 | -0.016298 | -2.114 |
| w14 | 2 | -0.000623 | -0.655 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.066644 | -3.755 |
| w19 | 15 | 0.122865 | 13.044 |
| w20 | 3 | 0.161333 | 13.341 |
| w21 | 9 | 0.097566 | 4.307 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | 0.070104 | 3.238 |
| w25 | 2 | 0.01637 | 0.506 |
| w26 | 1 | 0.004576 | -0.002 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.048145 | -2.85 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | -0.023735 | -1.623 |
| w32 | 17 | 0.016576 | 0.134 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 5 | 0.017254 | 0.609 |
| w14 | 4 | -0.058467 | -2.757 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 14 | 0.069835 | 7.868 |
| w21 | 0 | -0.004545 | 0.0 |
| w22 | 0 | 0.011389 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.012593 | -0.773 |
| w26 | 1 | 0.177847 | 11.899 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.042626 | -3.038 |
| w30 | 7 | -0.053472 | -2.697 |
| w31 | 1 | 0.055299 | 3.116 |
| w32 | 11 | 0.020993 | 0.119 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | -0.030242 | -2.096 |
| w15 | 2 | 0.096893 | 3.176 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 9 | -0.070582 | -6.279 |
| w19 | 16 | 0.090442 | 8.577 |
| w20 | 1 | -0.0125 | -0.302 |
| w21 | 4 | 0.040794 | 1.041 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.054189 | 3.614 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.041944 | -6.884 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.131999 | 17.055 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 12 | 0.247483 | 33.815 |
| w9 | 7 | 0.099244 | 10.708 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 14 | 0.118825 | 12.897 |
| w13 | 4 | 0.032982 | 1.362 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 7 | -0.011612 | -1.26 |
| w20 | 5 | 0.067583 | 9.468 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.00516 | -4.637 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.055626 | 4.574 |
| w32 | 10 | -0.042607 | -5.808 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 4 | -0.005898 | 0.147 |
| w19 | 17 | 0.078185 | 8.616 |
| w20 | 2 | 0.052966 | 2.556 |
| w21 | 20 | -0.040192 | -3.977 |
| w22 | 3 | -0.122237 | -10.988 |
| w23 | 3 | -0.017145 | -0.869 |
| w24 | 3 | 0.016603 | -3.359 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.142804 | 9.711 |
| w27 | 4 | -0.043169 | -11.623 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.047442 | -3.624 |
| w30 | 6 | 0.01883 | 2.859 |
| w31 | 5 | 0.061501 | 3.872 |
| w32 | 13 | -0.043613 | -7.45 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.033715 | 1.965 |
| w20 | 11 | 0.121864 | 13.939 |
| w21 | 5 | -0.04702 | -3.863 |
| w22 | 1 | -0.025166 | -0.646 |
| w23 | 15 | -0.109974 | -10.812 |
| w24 | 9 | -0.036603 | -14.208 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.050643 | -3.05 |
| w27 | 3 | -0.063934 | -7.08 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.000693 | -1.025 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | -0.033211 | -6.854 |
| w32 | 12 | -0.021422 | -4.593 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 7 | 0.021414 | 1.578 |
| w22 | 6 | -0.036445 | -3.916 |
| w23 | 13 | 0.069618 | 8.611 |
| w24 | 6 | -0.021196 | -12.735 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.10969 | 6.311 |
| w27 | 9 | 0.030707 | -5.777 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.030515 | -2.307 |
| w30 | 10 | 0.042236 | 4.599 |
| w31 | 16 | -0.012482 | -6.408 |
| w32 | 6 | -0.067603 | -5.35 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | -0.023595 | -1.177 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.072432 | -4.585 |
| w31 | 4 | -0.022129 | -2.414 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 13 | -0.063756 | -8.846 |
| w24 | 9 | -0.020129 | -16.126 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.041367 | -2.787 |
| w27 | 9 | -0.10084 | -21.995 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.076579 | -10.376 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.031154 | -0.625 |
| w32 | 14 | 0.144954 | 14.329 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 8 | -0.060521 | -11.572 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.023138 | -1.039 |
| w30 | 0 | None | 0.0 |
| w31 | 13 | -0.033077 | -2.969 |
| w32 | 17 | 0.070465 | 6.68 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.12747 | -6.171 |
| w31 | 8 | -0.071355 | -5.451 |
| w32 | 2 | -0.036886 | -4.56 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 7 | 0.041336 | 4.022 |
| w32 | 16 | 0.016197 | -0.488 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 10 | -0.064551 | -3.767 |
| w13 | 1 | -0.041094 | -1.872 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.039187 | -2.185 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.045816 | -2.262 |
| w21 | 19 | 0.085592 | 12.293 |
| w22 | 14 | 0.062784 | 4.283 |
| w23 | 11 | -0.014986 | -0.14 |
| w24 | 5 | -0.033867 | -3.731 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.140975 | 6.613 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 12 | 0.021371 | 2.619 |
| w13 | 1 | 0.017783 | 0.3 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | -0.078331 | -4.399 |
| w19 | 8 | 0.09818 | 6.505 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | 0.04366 | 1.684 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.059907 | -4.178 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 10 | 0.110849 | 9.32 |
| w24 | 8 | -0.02795 | -7.073 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | -0.100685 | -10.833 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.031689 | -1.242 |
| w30 | 4 | -0.003255 | 0.408 |
| w31 | 19 | -0.070984 | -6.913 |
| w32 | 12 | 0.093609 | 4.644 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 4 | 0.036881 | -0.608 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.003729 | 1.147 |
| w31 | 8 | -0.084809 | -6.15 |
| w32 | 12 | 0.003179 | -4.144 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 1 | 0.113068 | 4.855 |
| w27 | 5 | -0.117529 | -17.094 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | -0.057716 | -4.245 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | 0.024644 | 0.453 |
| w32 | 2 | -0.096525 | -8.245 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.041872 | -3.49 |
| w30 | 0 | None | 0.0 |
| w31 | 16 | 0.013746 | 0.744 |
| w32 | 9 | 0.093437 | 4.855 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 7 | 0.016353 | -7.58 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.081286 | 3.412 |
| w27 | 8 | -0.040525 | -11.981 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | -0.063668 | -12.18 |
| w30 | 2 | -0.003578 | -0.806 |
| w31 | 3 | 0.169592 | 6.183 |
| w32 | 9 | 0.012175 | -0.472 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 9 | -0.053686 | -17.612 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.088239 | 5.693 |
| w27 | 10 | -0.080229 | -13.34 |
| w28 | 1 | 0.070087 | 2.468 |
| w29 | 7 | -0.0441 | -6.237 |
| w30 | 15 | -0.047485 | -4.424 |
| w31 | 15 | 0.030635 | 2.285 |
| w32 | 18 | 0.100515 | 12.068 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | -0.016956 | -1.937 |
| w22 | 1 | 0.052366 | 0.785 |
| w23 | 7 | 0.1501 | 13.2 |
| w24 | 11 | 0.004655 | -3.945 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.034004 | -2.246 |
| w30 | 6 | 0.011875 | 1.831 |
| w31 | 16 | 0.041632 | 3.244 |
| w32 | 16 | -0.142551 | -16.511 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 3 | -0.042256 | -3.052 |
| w32 | 15 | 0.042971 | -0.15 |

