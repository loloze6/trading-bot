# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 1 | 0.062057 | -0.344 |
| w2 | 4 | 0.115149 | 5.988 |
| w3 | 1 | 0.036399 | 3.268 |
| w4 | 4 | 7.4e-05 | 1.461 |
| w5 | 12 | 0.13667 | 22.63 |
| w6 | 6 | 0.140494 | 34.426 |
| w7 | 8 | -0.111605 | -6.456 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.017145 | 0.0 |
| w10 | 2 | 0.13069 | 1.597 |
| w11 | 8 | 0.13965 | 28.284 |
| w12 | 0 | 0.071408 | 0.0 |
| w13 | 6 | 0.182491 | 15.335 |
| w14 | 4 | -0.002447 | 9.601 |
| w15 | 4 | -0.112481 | 0.084 |
| w16 | 7 | -0.129634 | 10.999 |
| w17 | 4 | 0.220879 | 12.188 |
| w18 | 0 | 0.133741 | 0.0 |
| w19 | 6 | -0.038554 | 3.371 |
| w20 | 1 | -0.024073 | -1.467 |
| w21 | 5 | -0.005962 | -1.522 |
| w22 | 0 | -0.062722 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.104699 | 10.857 |
| w25 | 1 | 0.047189 | 3.625 |
| w26 | 7 | 0.089027 | 2.46 |
| w27 | 1 | 0.100023 | 1.378 |
| w28 | 6 | -0.037431 | 8.844 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.123591 | -7.158 |
| w31 | 9 | 0.253698 | 19.947 |
| w32 | 2 | 0.055189 | -5.83 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.027932 | 0.0 |
| w4 | 5 | 0.052065 | 8.358 |
| w5 | 7 | -0.072686 | 9.534 |
| w6 | 4 | 0.040664 | -1.833 |
| w7 | 6 | -0.153811 | -8.113 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.139561 | 0.0 |
| w10 | 8 | 0.060782 | 2.786 |
| w11 | 6 | 0.135517 | 23.904 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.103179 | 4.824 |
| w14 | 3 | 0.086442 | 1.962 |
| w15 | 6 | -0.062246 | -13.092 |
| w16 | 10 | -0.218783 | -0.967 |
| w17 | 4 | 0.397638 | 25.475 |
| w18 | 3 | -0.062362 | -0.071 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.020716 | -3.358 |
| w21 | 8 | -0.032351 | 8.493 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.027854 | -1.05 |
| w24 | 0 | -0.017347 | 0.0 |
| w25 | 5 | 0.188784 | 4.727 |
| w26 | 4 | 0.168523 | 16.524 |
| w27 | 7 | -0.011417 | -3.218 |
| w28 | 13 | -0.081494 | 6.591 |
| w29 | 1 | 0.093756 | 0.87 |
| w30 | 2 | -0.103479 | -2.436 |
| w31 | 3 | -0.111991 | 4.67 |
| w32 | 1 | 0.051099 | 1.891 |

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 770 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | 0.186895 | 0.0 |
| w13 | 10 | 0.088122 | 5.059 |
| w14 | 2 | 0.064266 | -1.719 |
| w15 | 8 | 0.227683 | 4.53 |
| w16 | 7 | -0.07581 | -1.265 |
| w17 | 3 | 0.265332 | 9.947 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | -0.199597 | -8.481 |
| w21 | 0 | 0.157815 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.015978 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.051949 | -0.441 |
| w26 | 5 | -0.084913 | 13.592 |
| w27 | 6 | 0.000996 | 5.826 |
| w28 | 13 | 0.033117 | 15.464 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.025627 | -2.666 |
| w32 | 1 | 0.047387 | 1.722 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | 0.111426 | 3.237 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.095185 | 6.049 |
| w16 | 9 | 0.049206 | 11.335 |
| w17 | 4 | 0.367511 | 25.824 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.061126 | -10.053 |
| w21 | 7 | 0.074367 | -1.572 |
| w22 | 0 | -0.12333 | 0.0 |
| w23 | 5 | 0.208118 | 10.758 |
| w24 | 5 | 0.051355 | 1.214 |
| w25 | 10 | 0.040558 | -4.99 |
| w26 | 5 | 0.255181 | 12.69 |
| w27 | 2 | 0.095594 | 1.385 |
| w28 | 5 | -0.060609 | 2.419 |
| w29 | 2 | 0.005741 | -1.49 |
| w30 | 2 | 0.040537 | 0.514 |
| w31 | 2 | 0.031953 | 5.097 |
| w32 | 4 | 0.044871 | -1.959 |

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 6 | -0.164474 | -4.356 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.106329 | 0.0 |
| w10 | 8 | 0.161993 | 4.543 |
| w11 | 3 | -0.040793 | -5.904 |
| w12 | 4 | 0.211661 | 16.031 |
| w13 | 11 | 0.078583 | 8.476 |
| w14 | 1 | -0.051476 | -0.235 |
| w15 | 3 | -0.074027 | -9.157 |
| w16 | 5 | 0.040428 | 15.717 |
| w17 | 2 | 0.352576 | 20.931 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.049013 | 5.7 |
| w20 | 5 | -0.052803 | -13.132 |
| w21 | 9 | 0.045952 | -0.239 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.001042 | 6.4 |
| w25 | 5 | 0.073168 | 9.104 |
| w26 | 6 | 0.068009 | -5.205 |
| w27 | 6 | 0.003045 | 3.508 |
| w28 | 11 | -0.053972 | -3.101 |
| w29 | 2 | -0.035475 | 1.242 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.097778 | -7.196 |
| w32 | 4 | 0.066533 | -2.526 |

- ADAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 7 | -0.020384 | 15.671 |
| w17 | 2 | 0.208242 | 16.826 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | 0.03769 | 0.0 |
| w20 | 2 | -0.128515 | 0.051 |
| w21 | 4 | -0.043577 | 1.778 |
| w22 | 2 | 0.025985 | 1.312 |
| w23 | 1 | -0.013053 | 2.202 |
| w24 | 5 | 0.107846 | 5.721 |
| w25 | 10 | 0.186079 | 14.916 |
| w26 | 6 | 0.177407 | 14.446 |
| w27 | 7 | -0.051941 | 9.127 |
| w28 | 12 | -0.019955 | -4.474 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | 0.042252 | 0.0 |
| w31 | 3 | 0.008935 | 0.342 |
| w32 | 6 | 0.043071 | -4.318 |

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.02211 | 2.07 |
| w19 | 2 | 0.061804 | -0.716 |
| w20 | 3 | -0.043401 | -4.724 |
| w21 | 6 | 0.044524 | -2.61 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.042033 | -3.377 |
| w25 | 11 | 0.101104 | 6.658 |
| w26 | 5 | 0.033153 | -9.724 |
| w27 | 10 | 0.120665 | 9.311 |
| w28 | 10 | -0.035499 | 0.042 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.04512 | -0.369 |
| w31 | 5 | -0.049465 | -5.811 |
| w32 | 3 | 0.072505 | -6.298 |

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | -0.345077 | -5.225 |
| w21 | 3 | -0.046668 | 1.027 |
| w22 | 6 | -0.03392 | 26.543 |
| w23 | 2 | 0.018558 | -0.579 |
| w24 | 6 | -0.032437 | 0.506 |
| w25 | 9 | 0.22004 | 23.442 |
| w26 | 3 | 0.168101 | 14.048 |
| w27 | 7 | 0.10343 | 12.762 |
| w28 | 16 | 0.067215 | 3.521 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | 0.064529 | 8.2 |
| w32 | 1 | 0.030606 | 1.026 |

- TRXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | 0.064152 | 0.0 |
| w21 | 3 | 0.046062 | 2.925 |
| w22 | 2 | 0.016536 | 0.701 |
| w23 | 2 | -0.025937 | 5.294 |
| w24 | 1 | -0.291273 | -2.533 |
| w25 | 4 | -0.104573 | -5.337 |
| w26 | 4 | -0.034528 | -4.124 |
| w27 | 4 | -0.063435 | -10.406 |
| w28 | 6 | 0.128122 | 1.22 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.039581 | -0.537 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.01953 | 1.893 |
| w25 | 9 | 0.220204 | 21.777 |
| w26 | 6 | 0.198866 | 7.544 |
| w27 | 3 | 0.128658 | 4.058 |
| w28 | 9 | -0.00758 | -7.312 |
| w29 | 3 | -0.074502 | -4.963 |
| w30 | 3 | -0.037828 | -5.724 |
| w31 | 9 | -0.015272 | 2.037 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 12 | 0.106988 | 3.273 |
| w27 | 2 | 0.008795 | -0.456 |
| w28 | 13 | 0.048737 | 14.248 |
| w29 | 2 | -0.013606 | 0.315 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.070733 | -0.507 |
| w32 | 2 | 0.065069 | 2.59 |

- NEARUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.097569 | -0.62 |
| w28 | 11 | 0.017877 | -9.519 |
| w29 | 3 | 0.019277 | -2.04 |
| w30 | 1 | -0.007784 | 2.285 |
| w31 | 6 | 0.010024 | 1.403 |
| w32 | 3 | 0.0373 | -2.377 |

- SUIUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 1 | -0.085782 | -2.541 |
| w31 | 4 | 0.016615 | -5.681 |
| w32 | 5 | 0.060056 | -2.718 |

- ZECUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 7 | -0.025809 | 5.387 |
| w12 | 4 | 0.125722 | 4.633 |
| w13 | 7 | 0.129839 | 7.844 |
| w14 | 7 | -0.019228 | 9.009 |
| w15 | 4 | 0.184371 | 5.625 |
| w16 | 7 | 0.021573 | 8.964 |
| w17 | 5 | 0.236994 | 29.31 |
| w18 | 0 | -0.016351 | 0.0 |
| w19 | 2 | 0.070901 | 0.516 |
| w20 | 1 | -0.025565 | -5.466 |
| w21 | 3 | -0.027327 | 11.708 |
| w22 | 2 | -0.009935 | 3.255 |
| w23 | 6 | 0.079145 | -2.657 |
| w24 | 1 | None | -0.15 |
| w25 | 15 | 0.130146 | 4.319 |
| w26 | 7 | -0.029634 | 16.493 |
| w27 | 3 | -0.037624 | 2.777 |
| w28 | 10 | -0.076415 | -8.954 |
| w29 | 4 | -0.119992 | -0.426 |
| w30 | 4 | -0.140557 | -13.157 |
| w31 | 6 | 0.006677 | -3.311 |
| w32 | 2 | 0.012404 | -1.832 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 7 | 0.078448 | 10.658 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | 0.156291 | 12.981 |
| w14 | 2 | 0.069668 | -3.193 |
| w15 | 1 | -0.09344 | -0.788 |
| w16 | 7 | 0.069609 | 36.264 |
| w17 | 4 | 0.029063 | 3.197 |
| w18 | 0 | 0.007861 | 0.0 |
| w19 | 3 | 0.086586 | 3.363 |
| w20 | 0 | -0.062088 | 0.0 |
| w21 | 4 | -0.090759 | 4.59 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.055276 | 4.123 |
| w26 | 4 | 0.099945 | 7.191 |
| w27 | 6 | -0.04601 | -0.012 |
| w28 | 6 | 0.066957 | 8.448 |
| w29 | 0 | 0.054348 | 0.0 |
| w30 | 4 | 0.044255 | 1.324 |
| w31 | 11 | 0.074486 | 1.007 |
| w32 | 0 | -0.125215 | 0.0 |

- CRVUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | 0.085192 | -3.404 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.0958 | -4.368 |
| w25 | 8 | 0.109281 | 7.293 |
| w26 | 10 | 0.21735 | 17.118 |
| w27 | 5 | 0.108666 | 13.3 |
| w28 | 14 | 0.1114 | 13.891 |
| w29 | 1 | -0.025441 | 0.149 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.028191 | -0.017 |
| w32 | 6 | 0.159143 | 0.969 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | -0.074192 | -2.979 |
| w24 | 5 | -0.071797 | -2.347 |
| w25 | 7 | 0.165839 | 26.802 |
| w26 | 6 | 0.051567 | 19.545 |
| w27 | 7 | 0.097038 | 2.858 |
| w28 | 10 | 0.095535 | -3.34 |
| w29 | 2 | -0.091599 | 0.501 |
| w30 | 2 | -0.032403 | 0.184 |
| w31 | 3 | -0.004419 | 3.702 |
| w32 | 5 | 0.017406 | 2.341 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 8 | 0.239694 | 1.431 |
| w26 | 8 | 0.184698 | 16.81 |
| w27 | 5 | 0.071671 | -3.124 |
| w28 | 10 | 0.04513 | -3.096 |
| w29 | 0 | -0.082788 | 0.0 |
| w30 | 2 | -0.052334 | 0.0 |
| w31 | 4 | -0.082797 | -8.946 |
| w32 | 5 | 0.085785 | -4.728 |

- LDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 4 | 0.131864 | -2.127 |
| w28 | 7 | 0.019952 | -3.626 |
| w29 | 6 | -0.144945 | -10.202 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | 0.028453 | 5.393 |
| w32 | 2 | 0.045634 | 0.662 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 770 days asked).
- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.055947 | 6.854 |
| w23 | 0 | 0.003116 | 0.0 |
| w24 | 6 | -0.030505 | -3.014 |
| w25 | 9 | 0.080739 | -2.227 |
| w26 | 9 | 0.206899 | 8.312 |
| w27 | 6 | 0.060341 | 0.525 |
| w28 | 9 | -0.002918 | -6.054 |
| w29 | 0 | -0.022564 | 0.0 |
| w30 | 3 | -0.063743 | -7.315 |
| w31 | 7 | 0.005931 | 5.344 |
| w32 | 5 | -0.000392 | -6.13 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | -0.024498 | 0.0 |
| w24 | 2 | -0.055941 | 0.665 |
| w25 | 9 | 0.071844 | 5.205 |
| w26 | 12 | 0.214984 | 18.304 |
| w27 | 3 | 0.199178 | 10.093 |
| w28 | 9 | 0.039508 | -3.827 |
| w29 | 2 | 0.005999 | 2.48 |
| w30 | 0 | -0.01274 | 0.0 |
| w31 | 4 | -0.009046 | -0.98 |
| w32 | 2 | 0.036468 | 0.654 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 770 days asked).
- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | 0.064259 | -0.789 |
| w21 | 7 | 0.010839 | -12.836 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.02287 | -0.255 |
| w25 | 10 | 0.02346 | -10.378 |
| w26 | 13 | 0.206376 | 6.997 |
| w27 | 2 | 0.061804 | 29.311 |
| w28 | 11 | -0.004015 | -2.889 |
| w29 | 2 | -0.021476 | 0.218 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.049274 | -0.416 |
| w32 | 1 | 0.035037 | 1.042 |

- PEPEUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 10 | -0.005962 | -3.09 |
| w32 | 2 | 0.089462 | 3.007 |

