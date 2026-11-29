# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline.d2_weekend-fall-in-vol-units_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline.d2_weekend-fall-in-vol-units_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | 0.086684 | 7.801 |
| w2 | 11 | 0.073495 | -0.397 |
| w3 | 17 | -0.003295 | 35.252 |
| w4 | 4 | 0.012299 | 0.966 |
| w5 | 16 | 0.160323 | 25.319 |
| w6 | 11 | 0.146609 | 24.073 |
| w7 | 13 | -0.129047 | -6.515 |
| w8 | 8 | 0.063084 | -7.853 |
| w9 | 3 | -0.056009 | -0.748 |
| w10 | 15 | 0.017069 | 4.555 |
| w11 | 11 | 0.117654 | 20.409 |
| w12 | 11 | 0.184934 | 24.927 |
| w13 | 12 | 0.118858 | 9.235 |
| w14 | 15 | 0.148278 | 23.149 |
| w15 | 13 | -0.072954 | 5.057 |
| w16 | 13 | -0.021954 | 7.119 |
| w17 | 9 | 0.163192 | 5.749 |
| w18 | 6 | -0.200986 | -5.485 |
| w19 | 17 | 0.179827 | 21.67 |
| w20 | 12 | -0.309221 | -32.836 |
| w21 | 11 | 0.007057 | -22.266 |
| w22 | 13 | -0.016028 | 3.013 |
| w23 | 12 | 0.00128 | 1.379 |
| w24 | 9 | 0.028489 | 6.302 |
| w25 | 4 | 0.043243 | 3.811 |
| w26 | 13 | -0.102635 | -6.788 |
| w27 | 13 | -0.00246 | 16.193 |
| w28 | 16 | 0.041468 | 15.891 |
| w29 | 9 | 0.020912 | 7.54 |
| w30 | 8 | -0.159812 | -3.895 |
| w31 | 16 | 0.231299 | 10.421 |
| w32 | 10 | 0.06377 | -3.065 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 13 | 0.029105 | 9.174 |
| w2 | 13 | 0.102871 | -2.13 |
| w3 | 11 | 0.044682 | 10.414 |
| w4 | 10 | 0.058204 | 8.566 |
| w5 | 13 | -0.099002 | 1.691 |
| w6 | 18 | 0.15968 | 19.328 |
| w7 | 10 | -0.068983 | -0.846 |
| w8 | 14 | 0.062172 | -10.793 |
| w9 | 6 | 0.007119 | -10.118 |
| w10 | 17 | -0.013292 | 6.082 |
| w11 | 15 | 0.079423 | 12.177 |
| w12 | 8 | 0.173825 | 15.384 |
| w13 | 11 | 0.043916 | -0.899 |
| w14 | 16 | 0.195256 | 23.048 |
| w15 | 9 | 0.116262 | 2.995 |
| w16 | 13 | -0.13893 | 2.334 |
| w17 | 10 | 0.351729 | 41.178 |
| w18 | 11 | -0.057178 | -2.832 |
| w19 | 17 | 0.062595 | 8.538 |
| w20 | 7 | -0.214067 | -0.422 |
| w21 | 15 | -0.017018 | 3.219 |
| w22 | 7 | -0.059713 | 5.305 |
| w23 | 9 | -0.085746 | -9.404 |
| w24 | 13 | -0.038732 | 6.024 |
| w25 | 11 | 0.208674 | 12.274 |
| w26 | 15 | -0.034433 | -4.606 |
| w27 | 18 | -0.017224 | 14.574 |
| w28 | 16 | -0.080593 | 5.276 |
| w29 | 7 | -0.01204 | 1.957 |
| w30 | 12 | -0.197894 | -7.159 |
| w31 | 22 | 0.070547 | 6.395 |
| w32 | 12 | -0.027167 | -12.921 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 162 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 9 | -0.047772 | -2.858 |
| w8 | 16 | 0.051524 | -8.51 |
| w9 | 4 | 0.024381 | -2.3 |
| w10 | 20 | 0.172912 | 7.18 |
| w11 | 13 | 0.113949 | 50.063 |
| w12 | 12 | -0.019925 | -2.773 |
| w13 | 11 | 0.077773 | 2.373 |
| w14 | 16 | 0.130227 | 9.305 |
| w15 | 10 | 0.22952 | 5.108 |
| w16 | 14 | -0.022708 | 3.813 |
| w17 | 10 | 0.175246 | 23.212 |
| w18 | 9 | -0.022845 | 4.761 |
| w19 | 16 | -0.002062 | -2.141 |
| w21 | 19 | 0.196 | 8.976 |
| w22 | 14 | 0.001184 | 10.892 |
| w23 | 9 | -0.016678 | -1.984 |
| w24 | 12 | 0.023478 | 2.988 |
| w25 | 15 | 0.272475 | 16.813 |
| w26 | 19 | 0.055533 | 33.737 |
| w27 | 14 | 0.040959 | 14.418 |
| w28 | 18 | 0.027414 | 10.041 |
| w29 | 9 | 0.201828 | 15.243 |
| w30 | 7 | -0.150969 | -2.265 |
| w31 | 18 | 0.145554 | 10.601 |
| w32 | 14 | -0.011746 | -2.797 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 9 | 0.060402 | -5.922 |
| w9 | 6 | -0.156464 | -19.5 |
| w10 | 19 | -0.016183 | 3.779 |
| w11 | 9 | 0.078333 | -0.207 |
| w12 | 13 | 0.086645 | -7.384 |
| w13 | 13 | 0.073772 | 1.729 |
| w14 | 17 | 0.283447 | 26.199 |
| w15 | 8 | 0.113233 | 4.311 |
| w16 | 15 | -0.000132 | 4.591 |
| w17 | 12 | 0.220713 | 33.703 |
| w18 | 15 | -0.016035 | -2.134 |
| w19 | 14 | 0.049414 | 6.063 |
| w20 | 10 | -0.188666 | -23.412 |
| w21 | 16 | 0.066502 | -27.962 |
| w22 | 10 | -0.023404 | -0.004 |
| w23 | 13 | 0.169481 | 6.655 |
| w24 | 15 | 0.010489 | 20.421 |
| w25 | 15 | 0.055648 | -1.712 |
| w26 | 15 | 0.027575 | -0.948 |
| w27 | 14 | 0.1982 | 35.287 |
| w28 | 18 | -0.025998 | -3.227 |
| w29 | 11 | -0.039717 | 0.358 |
| w30 | 6 | -0.111608 | -9.64 |
| w31 | 17 | 0.154503 | 21.051 |
| w32 | 17 | -0.026132 | -17.022 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 15 | 0.057806 | 3.087 |
| w3 | 20 | -0.066359 | 8.392 |
| w4 | 9 | -0.14522 | 1.067 |
| w5 | 12 | -0.004925 | 8.701 |
| w6 | 15 | 0.224259 | 62.43 |
| w7 | 11 | -0.150038 | -5.585 |
| w8 | 10 | -0.006797 | -8.358 |
| w9 | 4 | -0.033031 | -2.364 |
| w10 | 20 | 0.048954 | 6.605 |
| w11 | 10 | 0.052325 | 14.152 |
| w12 | 9 | 0.188886 | 7.846 |
| w13 | 11 | 0.082516 | 2.573 |
| w14 | 18 | 0.133301 | 21.064 |
| w15 | 7 | -0.067488 | -3.265 |
| w16 | 13 | -0.01507 | 11.228 |
| w17 | 7 | 0.250584 | 12.795 |
| w18 | 10 | -0.100597 | -3.085 |
| w19 | 15 | 0.146356 | 21.728 |
| w20 | 11 | -0.181497 | -28.522 |
| w21 | 13 | 0.040544 | -26.078 |
| w22 | 11 | -0.048113 | 10.029 |
| w23 | 12 | -0.008384 | -0.181 |
| w24 | 11 | -0.10708 | 2.441 |
| w25 | 8 | 0.072657 | 5.41 |
| w26 | 11 | 0.012985 | -4.893 |
| w27 | 18 | 0.098664 | 12.514 |
| w28 | 20 | -0.049929 | -0.339 |
| w29 | 8 | 0.130516 | 8.648 |
| w30 | 5 | -0.139899 | -4.956 |
| w31 | 16 | 0.237193 | 15.495 |
| w32 | 12 | 0.046563 | -6.109 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 14 | 0.052702 | 12.166 |
| w12 | 12 | 0.019958 | -8.166 |
| w13 | 14 | 0.072547 | 6.359 |
| w14 | 19 | 0.152401 | 26.281 |
| w15 | 9 | -0.000953 | -1.456 |
| w16 | 10 | -0.082255 | 10.727 |
| w17 | 7 | 0.145836 | 39.606 |
| w18 | 12 | -0.097384 | -17.42 |
| w19 | 13 | -0.007226 | 12.036 |
| w20 | 10 | -0.057899 | -1.436 |
| w21 | 16 | 0.03382 | -29.196 |
| w22 | 12 | -0.05814 | 3.783 |
| w23 | 12 | 0.051473 | 8.292 |
| w24 | 12 | -0.010167 | 3.213 |
| w25 | 18 | 0.271979 | 13.581 |
| w26 | 20 | 0.097051 | 8.701 |
| w27 | 19 | -0.076612 | 17.747 |
| w28 | 22 | 0.000482 | 4.107 |
| w29 | 7 | 0.056792 | 1.323 |
| w30 | 6 | -0.099187 | -6.395 |
| w31 | 21 | 0.176574 | 14.598 |
| w32 | 14 | 0.026867 | -8.457 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 17 | 0.002802 | -16.112 |
| w14 | 16 | -0.094058 | 2.936 |
| w15 | 11 | 0.006674 | -13.626 |
| w16 | 11 | -0.038021 | 1.11 |
| w17 | 10 | 0.037538 | 5.746 |
| w18 | 12 | -0.032193 | 9.271 |
| w19 | 21 | 0.194877 | 16.79 |
| w20 | 12 | -0.141816 | -16.778 |
| w21 | 14 | 0.07209 | -22.395 |
| w22 | 9 | -0.054993 | -2.23 |
| w23 | 11 | 0.050293 | 0.341 |
| w24 | 9 | -0.016735 | -0.547 |
| w25 | 15 | 0.1554 | 8.488 |
| w26 | 14 | 0.152339 | -7.675 |
| w27 | 14 | 0.131486 | 16.785 |
| w28 | 19 | -0.048794 | -1.878 |
| w29 | 11 | -0.001934 | 2.494 |
| w30 | 9 | -0.08068 | -7.162 |
| w31 | 26 | 0.133839 | 4.442 |
| w32 | 17 | 0.056371 | -2.804 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 10 | 0.108991 | -1.221 |
| w16 | 9 | -0.199682 | -10.769 |
| w17 | 8 | 0.194635 | 23.437 |
| w18 | 7 | -0.087666 | -8.832 |
| w19 | 19 | 0.158552 | 8.814 |
| w20 | 9 | -0.10252 | -10.529 |
| w21 | 11 | 0.06478 | -24.029 |
| w22 | 8 | -0.039913 | 14.047 |
| w23 | 11 | 0.091 | 1.638 |
| w24 | 9 | -0.054573 | 4.307 |
| w25 | 14 | 0.227195 | 17.911 |
| w26 | 16 | 0.152541 | 7.465 |
| w27 | 16 | 0.078591 | 30.808 |
| w28 | 21 | 0.051368 | 2.917 |
| w29 | 7 | 0.069552 | 2.478 |
| w30 | 8 | -0.153217 | -4.144 |
| w31 | 21 | 0.142163 | 15.728 |
| w32 | 16 | 0.04164 | -1.487 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | 0.140972 | 13.552 |
| w16 | 11 | -0.159427 | -2.048 |
| w17 | 8 | 0.214587 | 26.134 |
| w18 | 8 | -0.041293 | 3.296 |
| w19 | 16 | -0.028871 | 3.728 |
| w20 | 4 | 0.02208 | 4.512 |
| w21 | 17 | 0.011676 | -29.585 |
| w22 | 3 | 0.025307 | 0.34 |
| w23 | 17 | -0.112998 | -8.579 |
| w24 | 9 | -0.07475 | 8.706 |
| w25 | 11 | -0.059269 | -5.755 |
| w26 | 12 | 0.049377 | 10.621 |
| w27 | 8 | -0.054431 | -2.32 |
| w28 | 18 | 0.074701 | 12.143 |
| w29 | 9 | 0.159368 | 2.938 |
| w30 | 7 | -0.017401 | -2.443 |
| w31 | 16 | -0.023139 | 2.0 |
| w32 | 6 | -0.073464 | -2.427 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | 0.245717 | 17.16 |
| w18 | 11 | -0.109886 | 4.703 |
| w19 | 16 | 0.035022 | 12.627 |
| w20 | 9 | -0.076828 | -11.457 |
| w21 | 16 | 0.069452 | -23.778 |
| w22 | 13 | -0.057245 | -0.111 |
| w23 | 10 | 0.006012 | -8.571 |
| w24 | 10 | -0.079176 | -12.043 |
| w25 | 14 | 0.21318 | 12.084 |
| w26 | 14 | -0.048927 | -5.436 |
| w27 | 16 | 0.085907 | 18.477 |
| w28 | 20 | -0.04158 | -11.172 |
| w29 | 10 | 0.037016 | 3.234 |
| w30 | 14 | -0.085246 | -5.104 |
| w31 | 21 | 0.039866 | -0.435 |
| w32 | 18 | 0.098976 | -4.865 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | 0.055028 | -26.445 |
| w22 | 11 | -0.061182 | 3.069 |
| w23 | 13 | 0.054907 | -1.53 |
| w24 | 13 | -0.098014 | -8.325 |
| w25 | 16 | 0.189767 | 14.358 |
| w26 | 15 | 0.039069 | 1.796 |
| w27 | 14 | 0.003286 | 10.669 |
| w28 | 22 | -0.03023 | 3.494 |
| w29 | 10 | -0.024294 | 2.082 |
| w30 | 5 | -0.126635 | -1.279 |
| w31 | 21 | 0.143829 | 11.347 |
| w32 | 16 | 0.097623 | 7.91 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | -0.067446 | 6.225 |
| w23 | 19 | 0.067355 | -2.871 |
| w24 | 11 | -0.025308 | 6.44 |
| w25 | 12 | 0.159813 | 21.509 |
| w26 | 17 | -0.011897 | -2.746 |
| w27 | 16 | 0.146498 | 13.05 |
| w28 | 18 | -0.033577 | -10.177 |
| w29 | 11 | 0.033571 | 3.619 |
| w30 | 7 | -0.107421 | 0.818 |
| w31 | 20 | 0.095202 | 4.05 |
| w32 | 13 | 0.128119 | 22.378 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 17 | 0.121436 | 5.791 |
| w26 | 17 | 0.128471 | 14.389 |
| w27 | 8 | -0.00331 | 5.24 |
| w28 | 20 | 0.065815 | 14.644 |
| w29 | 10 | 0.233634 | 7.613 |
| w30 | 7 | -0.154458 | -6.944 |
| w31 | 21 | 0.142066 | 0.424 |
| w32 | 15 | 0.089205 | 2.273 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 15 | -0.015747 | 4.896 |
| w6 | 16 | 0.048369 | 22.544 |
| w7 | 11 | -0.068793 | -2.814 |
| w8 | 12 | 0.048837 | -7.343 |
| w9 | 9 | -0.045619 | -3.426 |
| w10 | 19 | -0.032993 | 2.271 |
| w11 | 11 | 0.038122 | 23.659 |
| w12 | 14 | 0.04416 | -18.781 |
| w13 | 9 | 0.132522 | 7.059 |
| w14 | 19 | -0.006177 | 23.331 |
| w15 | 9 | 0.197914 | 7.581 |
| w16 | 12 | -0.129673 | -1.306 |
| w17 | 10 | 0.216334 | 22.74 |
| w18 | 5 | -0.098981 | -5.477 |
| w19 | 13 | 0.094608 | 37.656 |
| w20 | 7 | 0.083238 | -2.244 |
| w21 | 13 | 0.069903 | -28.858 |
| w22 | 13 | -0.108988 | -5.439 |
| w23 | 12 | -0.035213 | -13.452 |
| w24 | 14 | -0.051704 | -1.732 |
| w25 | 17 | 0.105672 | 2.641 |
| w26 | 12 | -0.005617 | 18.497 |
| w27 | 10 | -0.052327 | -6.403 |
| w28 | 16 | -0.00626 | 0.422 |
| w29 | 9 | 0.013624 | 4.538 |
| w30 | 7 | -0.100471 | -4.819 |
| w31 | 18 | 0.106134 | 8.01 |
| w32 | 9 | 0.062195 | 2.52 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 23 | 0.168459 | 27.844 |
| w7 | 11 | -0.136384 | -3.029 |
| w8 | 9 | 0.051216 | -6.716 |
| w9 | 8 | 0.054186 | -0.783 |
| w10 | 14 | 0.06978 | 7.964 |
| w11 | 11 | 0.095698 | 14.396 |
| w12 | 12 | 0.169891 | 22.653 |
| w13 | 13 | 0.104015 | 2.702 |
| w14 | 18 | 0.156764 | 21.304 |
| w15 | 9 | 0.140019 | 6.453 |
| w16 | 12 | 0.106819 | 32.595 |
| w17 | 8 | 0.026046 | 5.312 |
| w18 | 6 | -0.172521 | -2.664 |
| w19 | 13 | 0.056498 | 3.119 |
| w20 | 5 | -0.13572 | -4.012 |
| w21 | 17 | 0.004501 | -8.45 |
| w22 | 6 | -0.079957 | -0.818 |
| w23 | 4 | -0.047058 | -3.033 |
| w24 | 9 | 0.026807 | 2.328 |
| w25 | 6 | 0.049904 | 3.184 |
| w26 | 8 | 0.066874 | 2.323 |
| w27 | 9 | -0.008242 | -18.778 |
| w28 | 15 | 0.052384 | 16.458 |
| w29 | 4 | 0.070913 | -6.0 |
| w30 | 8 | -0.007713 | 5.608 |
| w31 | 19 | 0.056314 | 3.246 |
| w32 | 3 | 0.046509 | 4.5 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | 0.17173 | 24.088 |
| w18 | 13 | 0.16248 | 27.537 |
| w19 | 18 | 0.031281 | 13.811 |
| w20 | 10 | 0.096926 | 4.398 |
| w21 | 16 | 0.074754 | -27.351 |
| w22 | 11 | 0.13329 | 11.101 |
| w23 | 10 | -0.211859 | -10.656 |
| w24 | 8 | -0.155007 | -4.69 |
| w25 | 15 | 0.280214 | 22.39 |
| w26 | 18 | 0.179967 | 14.018 |
| w27 | 14 | 0.094619 | 20.438 |
| w28 | 19 | 0.105941 | 19.517 |
| w29 | 13 | 0.063359 | -2.342 |
| w30 | 11 | -0.138357 | -10.512 |
| w31 | 19 | 0.160499 | 11.133 |
| w32 | 13 | 0.141726 | 3.96 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 14 | -0.111613 | 8.432 |
| w19 | 18 | 0.012681 | 14.966 |
| w20 | 13 | -0.133759 | -10.225 |
| w21 | 17 | 0.136168 | -30.846 |
| w22 | 13 | 0.062693 | 6.565 |
| w23 | 14 | -0.157354 | -8.614 |
| w24 | 17 | -0.115392 | -5.539 |
| w25 | 16 | 0.167966 | 34.882 |
| w26 | 14 | 0.194021 | 37.23 |
| w27 | 14 | 0.076434 | 36.813 |
| w28 | 16 | 0.122469 | 3.143 |
| w29 | 12 | 0.136065 | 8.845 |
| w30 | 10 | -0.17035 | -9.812 |
| w31 | 21 | 0.221138 | 30.167 |
| w32 | 15 | 0.000232 | -0.255 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 13 | -0.188062 | -20.32 |
| w21 | 16 | 0.214972 | 2.296 |
| w22 | 10 | -0.060295 | 9.35 |
| w23 | 15 | -0.00825 | 7.585 |
| w24 | 10 | -0.014007 | 8.285 |
| w25 | 10 | 0.236207 | 5.592 |
| w26 | 20 | 0.204066 | 14.056 |
| w27 | 13 | 0.022032 | 27.524 |
| w28 | 18 | 0.056181 | 4.001 |
| w29 | 12 | 0.076297 | 6.725 |
| w30 | 13 | -0.146619 | -7.782 |
| w31 | 21 | 0.095029 | 2.757 |
| w32 | 19 | 0.14764 | 12.777 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 12 | 0.165218 | 16.929 |
| w23 | 18 | -0.050432 | 1.508 |
| w24 | 9 | -0.059968 | -1.338 |
| w25 | 11 | 0.115137 | 14.927 |
| w26 | 17 | 0.054179 | -1.48 |
| w27 | 13 | 0.170355 | 26.271 |
| w28 | 19 | 0.062455 | 7.632 |
| w29 | 10 | -0.093033 | -5.677 |
| w30 | 8 | -0.115295 | -4.138 |
| w31 | 24 | 0.159454 | 25.49 |
| w32 | 17 | 0.140211 | 3.689 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 22 | 0.062039 | 16.966 |
| w29 | 10 | 0.046107 | 3.55 |
| w30 | 12 | -0.12946 | -12.766 |
| w31 | 20 | 0.150774 | 16.303 |
| w32 | 6 | -0.046549 | 0.147 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | 0.06084 | 4.077 |
| w18 | 15 | 0.025864 | -3.662 |
| w19 | 13 | -0.075099 | -1.142 |
| w20 | 9 | -0.059263 | -7.37 |
| w21 | 16 | 0.011177 | -32.5 |
| w22 | 10 | -0.066378 | 0.493 |
| w23 | 11 | -0.133953 | -14.533 |
| w24 | 12 | -0.118313 | -4.396 |
| w25 | 15 | 0.085927 | -0.936 |
| w26 | 13 | 0.227386 | 9.201 |
| w27 | 18 | 0.086182 | 17.183 |
| w28 | 16 | 0.000242 | -2.13 |
| w29 | 10 | 0.077943 | 4.3 |
| w30 | 12 | -0.067564 | -4.396 |
| w31 | 22 | 0.119787 | 11.623 |
| w32 | 23 | 0.106377 | 7.787 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 10 | -0.112074 | -2.081 |
| w19 | 14 | -0.008937 | 7.087 |
| w20 | 13 | 0.000582 | -6.876 |
| w21 | 10 | 0.004243 | -34.321 |
| w22 | 11 | -0.048784 | 1.534 |
| w23 | 14 | -0.072675 | -5.811 |
| w24 | 12 | -0.057851 | 6.783 |
| w25 | 15 | 0.082535 | 5.64 |
| w26 | 18 | 0.081834 | 1.801 |
| w27 | 10 | 0.144442 | 25.536 |
| w28 | 16 | 0.033678 | 1.084 |
| w29 | 11 | 0.072832 | 5.76 |
| w30 | 13 | -0.089039 | -8.67 |
| w31 | 23 | 0.116034 | 3.533 |
| w32 | 19 | 0.137363 | 4.23 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 14 | 0.114618 | 21.424 |
| w29 | 11 | 0.194394 | 0.607 |
| w30 | 13 | -0.074525 | -10.293 |
| w31 | 17 | 0.12606 | 1.657 |
| w32 | 11 | 0.021165 | 2.326 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 8 | 0.125451 | 14.908 |
| w16 | 7 | -0.039815 | 2.12 |
| w17 | 11 | -0.00672 | 5.808 |
| w18 | 10 | -0.047455 | -0.225 |
| w19 | 15 | 0.069034 | 7.038 |
| w20 | 9 | -0.236136 | -9.543 |
| w21 | 16 | -0.004086 | -11.484 |
| w22 | 10 | 0.159987 | 3.745 |
| w23 | 15 | -0.01333 | -12.769 |
| w24 | 16 | -0.066408 | -6.46 |
| w25 | 13 | 0.039395 | -2.859 |
| w26 | 19 | 0.082787 | 0.545 |
| w27 | 14 | -0.005045 | 17.232 |
| w28 | 24 | -0.015011 | 1.177 |
| w29 | 11 | -0.024255 | 2.708 |
| w30 | 10 | -0.186063 | -6.386 |
| w31 | 19 | 0.028274 | 6.02 |
| w32 | 10 | 0.032971 | -7.384 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 18 | -0.00809 | 5.984 |
| w26 | 16 | 0.150157 | 17.4 |
| w27 | 12 | 0.002464 | 19.848 |
| w28 | 22 | 0.02524 | 2.511 |
| w29 | 9 | -0.035875 | -0.623 |
| w30 | 8 | -0.116021 | -7.114 |
| w31 | 22 | 0.133311 | 8.18 |
| w32 | 17 | 0.081794 | -0.34 |

