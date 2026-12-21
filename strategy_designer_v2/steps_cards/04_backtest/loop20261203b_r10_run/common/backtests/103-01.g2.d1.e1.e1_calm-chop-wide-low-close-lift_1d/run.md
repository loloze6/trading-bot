# Backtest of 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d

- Plan: `../../../../../03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d.md`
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
| w10 | 15 | 0.050899 | 8.683 |
| w11 | 0 | None | 0.0 |
| w12 | 25 | 0.022323 | -2.77 |
| w13 | 29 | -0.043579 | -11.083 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 49 | 0.131898 | 21.771 |
| w19 | 13 | -0.068373 | -7.216 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 17 | 0.002727 | 17.055 |
| w23 | 8 | -0.136211 | -13.445 |
| w24 | 27 | 0.097977 | 35.508 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 27 | -0.174937 | -24.299 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | 0.364402 | 21.559 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.250988 | 0.0 |
| w2 | 0 | 0.11973 | 0.0 |
| w3 | 0 | -0.00344 | 0.0 |
| w4 | 6 | -0.126855 | -12.585 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 10 | 0.070799 | 3.323 |
| w8 | 22 | -0.061601 | -13.149 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 17 | -0.023794 | -0.936 |
| w14 | 19 | 0.119305 | 20.889 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 56 | 0.012241 | 2.671 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 13 | -0.036336 | -13.481 |
| w22 | 19 | 0.137978 | 25.906 |
| w23 | 38 | 0.169087 | 47.434 |
| w24 | 23 | -0.062329 | -6.093 |
| w25 | 34 | 0.100247 | 16.732 |
| w26 | 0 | None | 0.0 |
| w27 | 24 | 0.064414 | 24.983 |
| w28 | 0 | None | 0.0 |
| w29 | 16 | 0.193885 | 36.889 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 9 | -0.074355 | -9.338 |

- XRPUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 16 | 0.07705 | 0.942 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.055015 | 3.338 |
| w14 | 18 | 0.189949 | 31.892 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.101988 | 8.128 |
| w18 | 66 | 0.058709 | -1.508 |
| w19 | 9 | -0.014139 | -3.052 |
| w21 | 0 | -0.221198 | 0.0 |
| w22 | 0 | 0.00647 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | -0.016737 | 2.168 |
| w25 | 31 | 0.104506 | 7.473 |
| w26 | 10 | 0.067177 | 4.67 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 15 | 0.131494 | 22.731 |
| w30 | 28 | 0.023183 | -1.039 |
| w31 | 0 | None | 0.0 |
| w32 | 11 | 0.025183 | -0.188 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 10 | -0.058685 | -3.963 |
| w11 | 2 | -0.068136 | -3.648 |
| w12 | 31 | -0.091655 | -28.158 |
| w13 | 16 | -0.01219 | -1.184 |
| w14 | 18 | 0.10461 | 14.316 |
| w15 | 50 | 0.102058 | 27.945 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 41 | -0.227663 | -38.173 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 44 | 0.098938 | 16.172 |
| w23 | 27 | 0.180592 | 33.951 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 32 | -0.04277 | -13.319 |
| w27 | 17 | 0.069907 | 9.31 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | 0.105542 | 4.24 |
| w30 | 38 | 0.104882 | 10.632 |
| w31 | 7 | 0.009587 | -12.124 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 36 | -0.144007 | 4.897 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 7 | 0.11221 | 5.929 |
| w8 | 32 | 0.01762 | -6.163 |
| w9 | 0 | None | 0.0 |
| w10 | 10 | -0.065646 | -3.887 |
| w11 | 16 | -0.037884 | -3.931 |
| w12 | 27 | 0.01054 | -9.869 |
| w13 | 18 | 0.107213 | 33.81 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 34 | -0.189019 | -30.836 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 13 | -0.016548 | -2.986 |
| w24 | 24 | 0.009855 | 9.861 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 12 | 0.117756 | 17.514 |

- ADAUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 9 | 0.029792 | 4.538 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 18 | -0.094832 | -15.847 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 59 | -0.013775 | 18.803 |
| w23 | 29 | -0.193094 | -33.698 |
| w24 | 17 | 0.051127 | 22.953 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.22182 | 27.918 |
| w28 | 0 | None | 0.0 |
| w29 | 37 | 0.078802 | 11.125 |
| w30 | 10 | 0.013565 | -0.63 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | 0.343746 | 33.163 |
| w16 | 9 | -0.097115 | -7.889 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.038612 | -4.95 |
| w19 | 67 | 0.076644 | -5.539 |
| w20 | 0 | None | 0.0 |
| w21 | 50 | -0.020427 | -13.646 |
| w22 | 58 | 0.005816 | -3.692 |
| w23 | 19 | 0.053881 | -1.436 |
| w24 | 18 | 0.003107 | 8.1 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 40 | -0.021238 | -6.885 |
| w30 | 31 | 0.084062 | -2.911 |
| w31 | 0 | None | 0.0 |
| w32 | 29 | -0.11226 | -21.812 |

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 18 | 0.23359 | 55.788 |
| w19 | 25 | -0.097114 | -19.503 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.135847 | -23.95 |
| w22 | 10 | -0.145042 | -13.666 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.026479 | 10.114 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.203499 | 46.089 |
| w28 | 0 | None | 0.0 |
| w29 | 34 | 0.07832 | 11.261 |
| w30 | 30 | 0.05953 | -8.329 |
| w31 | 0 | None | 0.0 |
| w32 | 37 | -0.130851 | -26.878 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 41 | 0.037319 | 2.712 |
| w19 | 3 | -0.035816 | -1.824 |
| w20 | 15 | 0.107234 | 5.89 |
| w21 | 6 | -0.071777 | -0.808 |
| w22 | 31 | -0.042319 | 5.529 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.161146 | 30.615 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | 0.137673 | 7.71 |
| w31 | 39 | -0.12723 | -13.849 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 17 | -0.163177 | -20.647 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 81 | 0.113936 | 10.529 |
| w23 | 19 | 0.040688 | -1.619 |
| w24 | 15 | -0.006049 | 7.436 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.039764 | 4.147 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.019808 | -2.635 |
| w30 | 30 | -0.006622 | -15.436 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 17 | 0.016117 | -1.686 |
| w24 | 9 | 0.074812 | 31.468 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.113783 | 15.884 |
| w28 | 0 | None | 0.0 |
| w29 | 32 | -0.01193 | 0.97 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 17 | -0.057846 | -7.972 |
| w27 | 26 | 0.084215 | 18.307 |
| w28 | 8 | -0.087729 | -5.805 |
| w29 | 36 | -0.008273 | -4.731 |
| w30 | 36 | 0.009384 | -2.545 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | 0.045276 | 20.141 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | 0.098586 | 11.0 |
| w30 | 30 | -0.049936 | -18.636 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 17 | 0.018573 | -4.936 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 17 | 0.139837 | 7.871 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 9 | 0.055362 | -5.252 |
| w16 | 7 | 0.019586 | 13.738 |
| w17 | 0 | None | 0.0 |
| w18 | 37 | -0.009441 | 1.999 |
| w19 | 53 | 0.013518 | -5.97 |
| w20 | 7 | -0.001126 | -7.684 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 45 | 0.152604 | 16.361 |
| w25 | 9 | -0.02603 | -3.347 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 46 | 0.030718 | 5.516 |
| w30 | 4 | -0.003495 | 5.691 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | -0.080079 | -5.262 |
| w9 | 0 | None | 0.0 |
| w10 | 26 | -0.047215 | -4.969 |
| w11 | 17 | 0.126332 | 29.048 |
| w12 | 18 | -0.106052 | -16.006 |
| w13 | 25 | 0.053864 | 17.183 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 48 | -0.089954 | -17.401 |
| w19 | 25 | -0.210425 | -32.54 |
| w20 | 2 | 0.128097 | 6.632 |
| w21 | 17 | 0.011867 | -1.14 |
| w22 | 54 | 0.116189 | 25.333 |
| w23 | 82 | -0.092514 | -29.889 |
| w24 | 29 | 0.03268 | 7.394 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 49 | 0.117014 | 30.445 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | 0.026848 | -6.543 |

- CRVUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 19 | 0.076354 | 7.821 |
| w23 | 32 | 0.051656 | -14.621 |
| w24 | 37 | 0.106572 | 19.599 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.109372 | 30.422 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | 0.069495 | 10.63 |
| w30 | 17 | -0.11777 | -6.838 |
| w31 | 0 | None | 0.0 |
| w32 | 18 | 0.100213 | 29.189 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 20 | -0.137176 | -21.932 |
| w22 | 65 | 0.06316 | 25.565 |
| w23 | 62 | -0.133412 | -23.629 |
| w24 | 31 | 0.066855 | 23.588 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.059091 | -8.491 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.063952 | 14.845 |
| w30 | 14 | 0.000859 | -1.049 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | 0.28831 | 2.991 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | 0.072305 | 30.819 |
| w23 | 0 | None | 0.0 |
| w24 | 32 | -0.084475 | 14.332 |
| w25 | 2 | 0.173306 | 3.162 |
| w26 | 0 | None | 0.0 |
| w27 | 23 | 0.144852 | 12.736 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.02238 | 2.323 |
| w30 | 12 | -0.072855 | -14.79 |
| w31 | 0 | None | 0.0 |
| w32 | 17 | 0.144931 | 20.475 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 23 | 0.051423 | 19.775 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | -0.074893 | -3.701 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 38 | 0.009249 | -2.317 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 48 | 0.038391 | -17.71 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.115436 | -9.075 |

- FILUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 24 | 0.212044 | 34.088 |
| w23 | 0 | None | 0.0 |
| w24 | 18 | 0.033758 | 13.619 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | 0.105829 | 19.014 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 13 | -0.066813 | -6.604 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | 0.01918 | -0.663 |
| w23 | 39 | -0.087997 | -19.04 |
| w24 | 19 | 0.200365 | 27.523 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 18 | 0.116556 | 20.971 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 22 | -0.005672 | -16.049 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 13 | -0.204857 | -19.644 |
| w32 | 19 | -0.13053 | -16.644 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 35 | -0.003138 | -7.376 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.620212 | 42.669 |
| w22 | 39 | -0.00414 | -1.271 |
| w23 | 33 | -0.205749 | -27.808 |
| w24 | 25 | 0.009248 | -6.545 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.046969 | 13.903 |
| w28 | 0 | None | 0.0 |
| w29 | 33 | 0.000892 | -0.237 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.000937 | -6.238 |

- PEPEUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 55 | -0.058585 | -6.834 |
| w30 | 39 | -0.049521 | -18.803 |
| w31 | 0 | None | 0.0 |
| w32 | 10 | -0.030193 | -4.973 |

