# Backtest of 074-01.b1.b1.b1.b1.d2_agitated-downtrend-bounce-fade_1d

- Plan: `../../../../../03_test_plan/night9_chopdeep_run/plans/074-01.b1.b1.b1.b1.d2_agitated-downtrend-bounce-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.033621 | 0.948 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 5 | -0.018983 | -1.2 |
| w8 | 0 | None | 0.0 |
| w9 | 3 | 0.091377 | 7.327 |
| w10 | 1 | 0.038741 | 0.461 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | -0.203102 | -7.393 |
| w13 | 5 | 0.079249 | 4.007 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | 0.067748 | 4.472 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.046818 | 5.975 |
| w21 | 6 | 0.124466 | 9.854 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.08076 | 3.404 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.01053 | -0.614 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -6.4e-05 | 0.616 |
| w31 | 6 | 0.141392 | 13.914 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 1 | -0.057445 | -1.732 |
| w8 | 0 | None | 0.0 |
| w9 | 2 | 0.135336 | 6.911 |
| w10 | 1 | 0.065486 | 1.698 |
| w11 | 1 | -0.000973 | -0.102 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | 0.094566 | 4.386 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 4 | 0.041464 | 2.619 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.005752 | -0.985 |
| w25 | 0 | None | 0.0 |
| w26 | 7 | 0.087539 | 7.11 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.063349 | 3.944 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.020886 | -0.478 |
| w31 | 1 | -0.022311 | -0.609 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 3 | 0.068161 | 3.697 |
| w13 | 5 | 0.138021 | 11.784 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.122579 | 4.993 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.0449 | 1.289 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.080079 | 4.468 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.011213 | 1.014 |
| w31 | 2 | 0.076972 | 3.412 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.031733 | 0.804 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | 0.033649 | 0.863 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | -0.025982 | -3.72 |
| w21 | 3 | -0.051621 | -2.765 |
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.071615 | 3.789 |
| w24 | 1 | -0.121999 | -3.209 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.052789 | 3.264 |
| w27 | 0 | None | 0.0 |
| w28 | 1 | -0.020963 | -0.912 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.203936 | 11.075 |
| w31 | 1 | 0.026121 | 0.609 |
| w32 | 3 | -0.10126 | -5.698 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 12 | 0.037952 | 9.782 |
| w10 | 3 | 0.128559 | 4.016 |
| w11 | 0 | None | 0.0 |
| w12 | 1 | 0.065362 | 1.974 |
| w13 | 5 | 0.080756 | 3.692 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 1 | 0.107182 | 2.356 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.030289 | -1.461 |
| w20 | 7 | 0.062591 | 8.819 |
| w21 | 3 | 0.050279 | 2.588 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | 0.071683 | 5.279 |
| w27 | 5 | 0.062232 | 2.167 |
| w28 | 8 | 0.252876 | 32.139 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.047213 | -2.219 |
| w31 | 3 | 0.058457 | 4.397 |
| w32 | 1 | -0.103762 | -4.202 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | 2.8e-05 | -0.617 |
| w21 | 1 | 0.075544 | 2.929 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.197324 | -10.258 |
| w26 | 6 | 0.136148 | 11.248 |
| w27 | 0 | None | 0.0 |
| w28 | 6 | 0.053166 | 8.378 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.032192 | -0.7 |
| w31 | 5 | 0.090278 | 6.586 |
| w32 | 4 | -0.171215 | -12.47 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.074451 | -7.79 |
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.003242 | -0.505 |
| w21 | 1 | 0.068222 | 2.352 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | None | -0.146 |
| w26 | 8 | 0.030794 | 3.39 |
| w27 | 5 | -0.037449 | -8.478 |
| w28 | 8 | 0.086873 | 7.238 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.038157 | -2.198 |
| w31 | 1 | -0.006395 | -0.448 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.12967 | 5.493 |
| w21 | 1 | 0.05556 | 1.489 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.183159 | 9.52 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.181491 | -3.912 |
| w26 | 4 | 0.106486 | 6.6 |
| w27 | 0 | None | 0.0 |
| w28 | 10 | -0.149007 | -16.48 |
| w29 | 1 | -0.054133 | -3.17 |
| w30 | 1 | 0.029002 | 1.214 |
| w31 | 2 | 0.056543 | 2.356 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | -0.014688 | -0.36 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | -0.063304 | -4.081 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.071564 | 3.277 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.049781 | -1.885 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.045217 | 1.074 |
| w26 | 7 | -0.130499 | -11.573 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.149893 | 12.764 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.059135 | -3.94 |
| w31 | 5 | -0.018141 | -2.185 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 7 | 0.047261 | 4.244 |
| w27 | 1 | 0.053125 | 1.436 |
| w28 | 9 | 0.17343 | 20.349 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.044835 | 1.956 |
| w31 | 3 | 0.043807 | 2.661 |
| w32 | 2 | 0.070211 | 3.328 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.26389 | 29.749 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.158136 | -9.191 |
| w31 | 3 | 0.063085 | 3.592 |
| w32 | 0 | None | 0.0 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 5 | -0.062903 | -3.179 |
| w31 | 2 | 0.030543 | 1.693 |
| w32 | 1 | -0.128866 | -3.43 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 3 | 0.114399 | 6.923 |
| w13 | 8 | 0.06138 | -1.124 |
| w14 | 0 | None | 0.0 |
| w15 | 1 | -0.062975 | -2.697 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.069968 | -2.471 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.094164 | 6.181 |
| w21 | 3 | -0.093825 | -4.766 |
| w22 | 1 | 0.139423 | 4.031 |
| w23 | 1 | -0.059444 | -2.342 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | -0.009356 | -2.543 |
| w26 | 3 | -0.09136 | -7.996 |
| w27 | 2 | -0.020077 | -3.537 |
| w28 | 3 | 0.043884 | 2.853 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | 0.088262 | 8.679 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.049401 | 1.555 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.035741 | -1.535 |
| w20 | 3 | -0.052053 | -4.617 |
| w21 | 1 | 0.018145 | 0.365 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.07549 | -4.613 |
| w25 | 5 | -0.004184 | -0.52 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.043341 | -2.116 |
| w30 | 1 | -0.009284 | -1.05 |
| w31 | 2 | -0.016095 | -0.789 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 1 | 0.008192 | 0.442 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.174394 | 16.779 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.124953 | 9.825 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.101451 | 3.076 |
| w31 | 1 | 0.074614 | 2.368 |
| w32 | 1 | 0.005195 | -0.313 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.109705 | 3.782 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.131878 | 12.187 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.0089 | 0.859 |
| w31 | 2 | 0.014748 | 0.828 |
| w32 | 2 | -0.032133 | -3.285 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 2 | 0.001978 | -0.07 |
| w26 | 3 | -0.060758 | -4.428 |
| w27 | 1 | 0.035617 | 0.939 |
| w28 | 4 | 0.254948 | 18.508 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.051202 | -2.176 |
| w31 | 3 | -0.069186 | -4.508 |
| w32 | 0 | None | 0.0 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 1 | 0.111624 | 3.676 |
| w28 | 3 | 0.20666 | 11.154 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.006735 | 0.032 |
| w31 | 2 | 0.014892 | 0.778 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | -0.049497 | -4.144 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.064779 | 4.882 |
| w27 | 1 | 0.022859 | 0.366 |
| w28 | 4 | 0.126149 | 7.954 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | 0.001075 | 0.005 |
| w31 | 7 | 0.037883 | 3.023 |
| w32 | 1 | 0.049275 | 1.177 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.044767 | 4.301 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.054415 | 3.564 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.113215 | -4.889 |
| w31 | 2 | 0.08447 | 3.617 |
| w32 | 1 | 0.157215 | 7.29 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 790 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | 0.000801 | 0.236 |
| w21 | 1 | 0.006136 | 0.043 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 9 | -0.098453 | -10.087 |
| w27 | 1 | 0.012317 | -0.362 |
| w28 | 10 | 0.186602 | 23.746 |
| w29 | 1 | -0.004611 | -0.329 |
| w30 | 3 | 0.009132 | 0.948 |
| w31 | 3 | 0.13567 | 7.19 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 4 | -0.067731 | -3.557 |
| w31 | 1 | 0.019079 | 0.577 |
| w32 | 0 | None | 0.0 |

