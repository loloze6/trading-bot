# Backtest of 092-03_light-volume-range-low-fall_1d

- Plan: `../../../../03_test_plan/night11_lowrebound_run/plans/092-03_light-volume-range-low-fall_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE as BCHUSD, ADAUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ATOMUSD, INJUSD, GRTUSD, ALGOUSD, TRXUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 3 | 0.086998 | 15.044 |
| w9 | 2 | -0.007757 | 2.714 |
| w10 | 2 | -0.014729 | -1.456 |
| w11 | 4 | 0.05103 | 6.128 |
| w12 | 2 | -0.450774 | -13.714 |
| w13 | 0 | None | 0.0 |
| w14 | 7 | 0.00115 | -1.611 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.094363 | 15.061 |
| w19 | 3 | 0.140723 | 5.145 |
| w20 | 2 | -0.07842 | -10.525 |
| w21 | 11 | 0.003743 | -8.698 |
| w22 | 5 | 0.164803 | 3.669 |
| w23 | 12 | 0.049272 | 2.712 |
| w24 | 5 | 0.083927 | 0.246 |
| w25 | 2 | -0.031952 | -1.334 |
| w26 | 4 | -0.117503 | -0.12 |
| w27 | 5 | -0.03336 | -2.618 |
| w28 | 9 | -0.094539 | 15.725 |
| w29 | 4 | -0.114887 | -11.38 |
| w30 | 2 | -0.053856 | -1.234 |
| w31 | 12 | -0.052184 | -0.192 |
| w32 | 8 | -0.065309 | -51.107 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 5 | -0.051661 | 3.391 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.051194 | 0.001 |
| w14 | 2 | -0.016488 | 7.389 |
| w15 | 2 | -0.080166 | -2.16 |
| w16 | 2 | 0.035793 | -2.763 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.163992 | 1.045 |
| w19 | 1 | 0.000466 | 1.421 |
| w20 | 4 | -0.049429 | 0.087 |
| w21 | 7 | 0.011722 | 4.696 |
| w22 | 3 | 0.025077 | 5.956 |
| w23 | 12 | -0.032997 | 8.839 |
| w24 | 10 | 0.003754 | -22.383 |
| w25 | 2 | -0.210241 | -7.035 |
| w26 | 3 | -0.080186 | 2.028 |
| w27 | 2 | -0.022406 | -3.174 |
| w28 | 4 | 0.057626 | 12.306 |
| w29 | 2 | 0.142275 | -5.54 |
| w30 | 0 | 0.119039 | 0.0 |
| w31 | 4 | -0.054375 | -0.058 |
| w32 | 7 | 0.029364 | 31.157 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 3 | 0.041317 | 2.391 |
| w6 | 2 | -0.064593 | -3.07 |
| w7 | 0 | None | 0.0 |
| w8 | 2 | -0.021572 | 3.22 |
| w9 | 4 | -0.044385 | 12.994 |
| w10 | 6 | -0.023708 | 2.603 |
| w11 | 2 | -0.130066 | 3.459 |
| w12 | 2 | -0.272793 | -16.656 |
| w13 | 2 | -0.057528 | -3.32 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.025708 | 1.595 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.05076 | -7.109 |
| w19 | 4 | 0.041938 | -6.424 |
| w20 | 6 | 0.009795 | 12.35 |
| w21 | 6 | -0.074573 | -0.455 |
| w22 | 3 | -0.010949 | 12.077 |
| w23 | 8 | 0.035454 | 7.066 |
| w24 | 10 | -0.07482 | -19.142 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.075821 | 15.07 |
| w27 | 3 | 0.06389 | -3.618 |
| w28 | 5 | -0.059748 | -7.379 |
| w29 | 8 | 0.067602 | -9.16 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.003878 | -0.383 |
| w32 | 0 | None | 0.0 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.067816 | 12.57 |
| w20 | 2 | 0.057136 | -1.419 |
| w21 | 3 | 0.086166 | 2.073 |
| w22 | 1 | None | -0.123 |
| w23 | 8 | 0.196228 | 32.639 |
| w24 | 2 | -0.090609 | -1.24 |
| w25 | 5 | 0.081784 | 4.111 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | -0.006624 | -8.64 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.038413 | 0.948 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.026259 | 2.203 |
| w32 | 7 | 0.056835 | 11.392 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | 0.008456 | 4.487 |
| w18 | 2 | -0.118135 | 3.927 |
| w19 | 2 | 0.005591 | -6.54 |
| w20 | 2 | -0.09864 | -1.471 |
| w21 | 4 | 0.242474 | 18.014 |
| w22 | 4 | -0.006107 | -2.251 |
| w23 | 8 | 0.021891 | 45.914 |
| w24 | 4 | 0.014791 | -0.165 |
| w25 | 3 | 0.089153 | 6.526 |
| w26 | 2 | 0.089765 | -0.628 |
| w27 | 7 | 0.0249 | -19.062 |
| w28 | 2 | -0.032694 | 2.687 |
| w29 | 4 | -0.10878 | -10.941 |
| w30 | 2 | -0.002646 | 0.343 |
| w31 | 4 | -0.030335 | 3.59 |
| w32 | 6 | -0.091757 | 8.593 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 11 | 0.009155 | -38.475 |
| w15 | 11 | -0.003138 | -12.586 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.003498 | -5.951 |
| w18 | 4 | 0.037495 | 7.713 |
| w19 | 9 | -0.208192 | -7.196 |
| w20 | 2 | 0.033335 | 3.014 |
| w21 | 4 | 0.008122 | -5.617 |
| w22 | 8 | 0.018372 | 1.461 |
| w23 | 9 | 0.038155 | 12.372 |
| w24 | 18 | 0.077141 | -7.411 |
| w25 | 3 | 0.022504 | -0.166 |
| w26 | 4 | 0.031951 | 5.844 |
| w27 | 1 | 0.217113 | 2.03 |
| w28 | 3 | 0.206067 | 7.62 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 10 | -0.117709 | -11.268 |
| w32 | 16 | -0.105153 | -10.28 |

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.050485 | 0.0 |
| w14 | 2 | 0.014788 | 0.672 |
| w15 | 8 | -0.048634 | -11.779 |
| w16 | 4 | -0.141783 | -11.004 |
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.069547 | 7.618 |
| w19 | 4 | 0.168657 | 9.284 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.126105 | -6.265 |
| w22 | 12 | 0.077387 | -9.654 |
| w23 | 22 | -0.079666 | 14.083 |
| w24 | 4 | 0.037764 | 5.035 |
| w25 | 5 | 0.073878 | -8.617 |
| w26 | 6 | -0.194277 | 3.5 |
| w27 | 2 | 0.058585 | -6.724 |
| w28 | 1 | 0.139247 | 0.468 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | 0.131097 | 7.942 |
| w31 | 7 | 0.134698 | 0.121 |
| w32 | 4 | 0.083289 | 10.283 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 8 | -0.040615 | 6.272 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.081111 | -3.764 |
| w22 | 0 | None | 0.0 |
| w23 | 11 | 0.007769 | 8.046 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.088211 | -2.47 |
| w27 | 2 | 0.105461 | -15.522 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.003534 | 0.031 |
| w30 | 2 | -0.058978 | -0.931 |
| w31 | 5 | -0.060363 | -6.427 |
| w32 | 4 | 0.093269 | -1.969 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.073106 | -10.768 |
| w19 | 5 | 0.076087 | 6.299 |
| w20 | 4 | 0.083212 | 5.344 |
| w21 | 2 | -0.073851 | -2.055 |
| w22 | 5 | 0.059866 | -4.997 |
| w23 | 12 | -0.026127 | 19.731 |
| w24 | 7 | 0.041247 | -8.384 |
| w25 | 4 | -0.01441 | 2.283 |
| w26 | 3 | 0.087256 | 10.328 |
| w27 | 6 | 0.0032 | -3.493 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.051172 | -3.856 |
| w30 | 8 | -0.07925 | -10.904 |
| w31 | 4 | 0.015285 | -7.655 |
| w32 | 2 | 0.037931 | 1.703 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | -0.146673 | -2.182 |
| w16 | 3 | -0.06445 | -12.939 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 1 | 0.151333 | 7.75 |
| w20 | 3 | -0.048066 | 1.502 |
| w21 | 3 | -0.00456 | -3.844 |
| w22 | 2 | 0.109945 | 10.213 |
| w23 | 4 | -0.118048 | -11.187 |
| w24 | 6 | 0.054461 | 2.957 |
| w25 | 7 | -0.100514 | -1.511 |
| w26 | 3 | -0.034133 | 4.262 |
| w27 | 6 | -0.005795 | -5.498 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | -0.032399 | -2.345 |
| w30 | 4 | -0.058064 | -2.0 |
| w31 | 6 | -0.142848 | -23.495 |
| w32 | 9 | -0.065991 | -28.71 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.065712 | -0.101 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 6 | -0.03007 | -7.722 |
| w19 | 8 | -0.148267 | -7.545 |
| w20 | 2 | -0.01979 | 1.58 |
| w21 | 7 | -0.026298 | -3.961 |
| w22 | 2 | -0.126809 | -5.383 |
| w23 | 12 | -0.10481 | -4.197 |
| w24 | 0 | None | 0.0 |
| w25 | 7 | 0.182114 | 0.84 |
| w26 | 11 | -0.004636 | -4.404 |
| w27 | 4 | -0.01461 | -3.549 |
| w28 | 5 | 0.135712 | -4.659 |
| w29 | 4 | 0.154772 | -1.21 |
| w30 | 10 | 0.12743 | 0.528 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | 0.002132 | -22.897 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 3 | 0.158529 | 11.084 |
| w20 | 1 | 0.095125 | 7.39 |
| w21 | 9 | -0.128627 | -8.957 |
| w22 | 7 | -0.132152 | -13.583 |
| w23 | 7 | 0.03653 | 5.479 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.098144 | 5.386 |
| w26 | 8 | -0.12986 | -14.255 |
| w27 | 6 | 0.041022 | -27.274 |
| w28 | 2 | -0.03496 | -1.694 |
| w29 | 4 | 0.098987 | -2.61 |
| w30 | 3 | 0.008951 | 8.274 |
| w31 | 6 | -0.034166 | 1.919 |
| w32 | 13 | -0.015532 | -25.174 |

