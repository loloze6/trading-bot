# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 962 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 12 | 0.156958 | 15.36 |
| w14 | 4 | -0.059331 | 3.403 |
| w15 | 5 | 0.280215 | 73.304 |
| w16 | 7 | -0.064728 | -2.605 |
| w17 | 2 | 0.275017 | 6.445 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.148132 | -4.891 |
| w21 | 6 | 0.00089 | 2.726 |
| w22 | 2 | -0.003632 | 0.129 |
| w23 | 0 | -0.051824 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.26775 | 2.164 |
| w26 | 7 | 0.039159 | -2.444 |
| w27 | 4 | 0.080789 | 11.75 |
| w28 | 15 | 0.048834 | 4.727 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.057404 | -0.927 |
| w32 | 4 | -0.036056 | -8.492 |

- SOLUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 962 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 6 | 0.162665 | 9.297 |
| w27 | 0 | -0.193161 | 0.0 |
| w28 | 11 | -0.01388 | 5.996 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.116341 | 1.518 |
| w32 | 1 | 0.030399 | 1.686 |

- DASHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 962 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 8 | 0.11123 | 4.007 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | -0.021261 | -3.983 |
| w16 | 9 | 0.066989 | 6.487 |
| w17 | 2 | 0.377356 | 16.515 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.086216 | 6.364 |
| w20 | 1 | -0.002346 | -6.724 |
| w21 | 2 | 0.00389 | 12.33 |
| w22 | 4 | 0.042375 | 1.118 |
| w23 | 4 | 0.066322 | 10.324 |
| w24 | 1 | -0.132407 | -0.264 |
| w25 | 8 | 0.162691 | 10.711 |
| w26 | 1 | 0.168775 | 11.218 |
| w27 | 3 | -0.046275 | -8.072 |
| w28 | 8 | -0.029893 | -7.208 |
| w29 | 3 | 0.028119 | 0.033 |
| w30 | 5 | -0.027768 | -5.14 |
| w31 | 6 | 0.027273 | -7.059 |
| w32 | 0 | -0.048993 | 0.0 |

- UNIUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 962 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 4 | -0.16903 | -4.576 |
| w25 | 7 | 0.072582 | 10.053 |
| w26 | 9 | 0.029626 | 16.301 |
| w27 | 4 | 0.072528 | 0.436 |
| w28 | 3 | -0.116372 | -6.216 |
| w29 | 4 | 0.018466 | -1.444 |
| w30 | 0 | 0.050665 | 0.0 |
| w31 | 5 | 0.075233 | 5.358 |
| w32 | 0 | -0.008213 | 0.0 |

- LINKUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13, w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 962 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.090376 | 16.071 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.157317 | 3.752 |
| w24 | 8 | -0.125142 | 0.1 |
| w25 | 5 | 0.048329 | -1.267 |
| w26 | 6 | 0.210333 | 8.559 |
| w27 | 3 | 0.091954 | 0.852 |
| w28 | 7 | 0.018118 | -1.002 |
| w29 | 0 | -0.190345 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.012402 | -0.137 |
| w32 | 1 | 0.038476 | 1.451 |

- FETUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 962 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 5 | -0.119118 | -1.046 |
| w29 | 2 | -0.037818 | -1.559 |
| w30 | 3 | -0.157535 | -2.189 |
| w31 | 6 | 0.152532 | 16.25 |
| w32 | 4 | 0.042415 | -4.546 |

- SHIBUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 962 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 0 | -0.112367 | 0.0 |
| w28 | 2 | -0.021744 | 4.532 |
| w29 | 2 | -0.016165 | -1.137 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | -0.032491 | -5.162 |
| w32 | 2 | 0.055837 | 1.639 |

