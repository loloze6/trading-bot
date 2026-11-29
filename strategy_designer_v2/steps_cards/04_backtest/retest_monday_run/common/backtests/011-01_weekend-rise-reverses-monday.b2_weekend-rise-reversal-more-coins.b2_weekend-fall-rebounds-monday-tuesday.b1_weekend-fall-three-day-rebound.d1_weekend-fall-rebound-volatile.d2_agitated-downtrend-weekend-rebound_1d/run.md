# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d1_weekend-fall-rebound-volatile.d2_agitated-downtrend-weekend-rebound_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d1_weekend-fall-rebound-volatile.d2_agitated-downtrend-weekend-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 8 | 0.076608 | 7.408 |
| w2 | 6 | 0.033877 | 1.343 |
| w3 | 2 | 0.055047 | 0.313 |
| w4 | 0 | -0.026691 | 0.0 |
| w5 | 5 | 0.088327 | 4.472 |
| w6 | 4 | 0.190677 | 25.719 |
| w7 | 10 | -0.140695 | -7.415 |
| w8 | 7 | 0.090032 | -6.909 |
| w9 | 1 | -0.136567 | -2.785 |
| w10 | 6 | 0.046834 | 0.498 |
| w11 | 4 | 0.064465 | -3.529 |
| w12 | 8 | 0.179746 | 23.209 |
| w13 | 6 | 0.17891 | 15.335 |
| w14 | 4 | 0.082124 | 5.623 |
| w15 | 3 | -0.074456 | -0.801 |
| w16 | 8 | 0.068958 | 8.089 |
| w17 | 5 | 0.201615 | 8.768 |
| w18 | 1 | -0.099051 | -0.97 |
| w19 | 12 | 0.151963 | 19.348 |
| w20 | 7 | -0.355349 | -33.737 |
| w21 | 9 | 0.018457 | 1.53 |
| w22 | 4 | -0.030307 | 3.286 |
| w23 | 5 | -0.007935 | 4.962 |
| w24 | 1 | -0.131673 | 0.48 |
| w25 | 1 | 0.040775 | 2.743 |
| w26 | 7 | -0.098966 | -4.096 |
| w27 | 9 | 0.027009 | 6.41 |
| w28 | 9 | -0.017481 | 18.081 |
| w29 | 4 | -0.018057 | 3.999 |
| w30 | 5 | -0.151514 | -3.934 |
| w31 | 13 | 0.211674 | 6.253 |
| w32 | 6 | 0.057645 | -6.176 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | -0.004202 | 10.827 |
| w2 | 8 | 0.14642 | 2.066 |
| w3 | 7 | 0.103875 | 5.302 |
| w4 | 2 | 0.03944 | 1.073 |
| w5 | 1 | -0.02182 | -0.692 |
| w6 | 5 | 0.101987 | 3.582 |
| w7 | 6 | -0.118671 | 1.104 |
| w8 | 13 | 0.099778 | -8.165 |
| w9 | 5 | -0.020355 | -7.755 |
| w10 | 5 | 0.036771 | 4.022 |
| w11 | 8 | -0.000635 | -2.04 |
| w12 | 7 | 0.206182 | 23.342 |
| w13 | 5 | 0.108457 | 3.039 |
| w14 | 6 | 0.093832 | 4.908 |
| w15 | 3 | -0.047843 | -3.318 |
| w16 | 6 | 0.147395 | 8.118 |
| w17 | 2 | 0.377554 | 17.756 |
| w18 | 2 | 0.052862 | 2.053 |
| w19 | 14 | 0.153196 | 11.364 |
| w20 | 5 | -0.198714 | 0.439 |
| w21 | 6 | 0.039225 | -0.807 |
| w22 | 1 | 0.041298 | -0.052 |
| w23 | 2 | 0.001895 | -1.163 |
| w24 | 9 | 0.009672 | 8.43 |
| w25 | 6 | 0.04989 | 8.071 |
| w26 | 10 | -0.055506 | -1.887 |
| w27 | 7 | 0.080945 | 13.015 |
| w28 | 8 | -0.086707 | 5.173 |
| w29 | 4 | -0.146781 | -1.982 |
| w30 | 11 | -0.180479 | -6.341 |
| w31 | 20 | 0.07106 | 2.7 |
| w32 | 9 | -0.045674 | -11.767 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 162 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 8 | -0.025395 | -1.04 |
| w8 | 13 | 0.085661 | -5.981 |
| w9 | 3 | 0.019281 | -0.17 |
| w10 | 10 | 0.063245 | 1.915 |
| w11 | 10 | 0.10817 | 53.3 |
| w12 | 10 | 0.057527 | 9.796 |
| w13 | 8 | 0.147159 | 11.896 |
| w14 | 8 | 0.103191 | 4.372 |
| w15 | 5 | -0.111405 | -9.376 |
| w16 | 5 | -0.033173 | 1.054 |
| w17 | 2 | 0.298977 | 5.173 |
| w18 | 4 | -0.020172 | 4.298 |
| w19 | 9 | 0.126204 | 2.67 |
| w21 | 10 | 0.133678 | -1.762 |
| w22 | 9 | 0.020334 | 12.014 |
| w23 | 3 | -0.018076 | -1.186 |
| w24 | 8 | 0.077556 | 3.242 |
| w25 | 10 | 0.091056 | 5.682 |
| w26 | 17 | 0.017611 | 26.259 |
| w27 | 9 | 0.027133 | 8.813 |
| w28 | 8 | -0.086555 | 6.127 |
| w29 | 6 | 0.109468 | 7.268 |
| w30 | 4 | -0.190468 | -2.193 |
| w31 | 15 | 0.114965 | 3.565 |
| w32 | 9 | -0.026591 | -8.279 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 9 | 0.066765 | -5.29 |
| w9 | 3 | -0.183978 | -15.021 |
| w10 | 8 | -0.053467 | 0.435 |
| w11 | 5 | 0.029117 | -4.336 |
| w12 | 12 | 0.138939 | 10.249 |
| w13 | 6 | 0.093658 | 4.314 |
| w14 | 6 | 0.172646 | 6.678 |
| w15 | 5 | -0.041858 | -3.537 |
| w16 | 7 | 0.002213 | 3.566 |
| w17 | 4 | 0.381809 | 12.719 |
| w18 | 7 | -0.073659 | -1.281 |
| w19 | 14 | 0.108351 | 11.641 |
| w20 | 8 | -0.185705 | -17.884 |
| w21 | 10 | 0.091695 | 4.42 |
| w22 | 7 | 0.083673 | 6.48 |
| w23 | 6 | -0.023988 | -3.184 |
| w24 | 2 | 0.073099 | 13.87 |
| w25 | 7 | 0.014585 | -0.505 |
| w26 | 9 | 0.058807 | 3.413 |
| w27 | 10 | 0.151248 | 25.917 |
| w28 | 13 | 0.020232 | -3.978 |
| w29 | 3 | -0.005156 | -0.431 |
| w30 | 3 | -0.082142 | -8.234 |
| w31 | 14 | 0.153457 | 14.711 |
| w32 | 10 | -0.035963 | -23.312 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 5 | -0.047397 | -1.268 |
| w3 | 8 | -0.168454 | 3.94 |
| w4 | 0 | -0.047865 | 0.0 |
| w5 | 5 | 0.126719 | 6.966 |
| w6 | 6 | -0.005135 | 1.589 |
| w7 | 9 | -0.135346 | -3.891 |
| w8 | 7 | 0.033058 | -7.11 |
| w9 | 4 | -0.079737 | -4.136 |
| w10 | 10 | 0.103082 | 2.367 |
| w11 | 6 | -0.009448 | -5.448 |
| w12 | 8 | 0.260092 | 29.231 |
| w13 | 6 | 0.131166 | 5.439 |
| w14 | 2 | 0.080923 | 1.874 |
| w15 | 3 | -0.051797 | -6.118 |
| w16 | 4 | 0.167571 | 2.646 |
| w17 | 2 | 0.360633 | 20.931 |
| w18 | 5 | -0.087622 | -1.028 |
| w19 | 12 | 0.156731 | 19.557 |
| w20 | 6 | -0.207047 | -29.25 |
| w21 | 11 | 0.054449 | 2.177 |
| w22 | 3 | -0.033456 | 7.664 |
| w23 | 7 | -0.006837 | 1.099 |
| w24 | 5 | -0.107303 | -0.113 |
| w25 | 2 | 0.073361 | 0.185 |
| w26 | 8 | 0.029309 | -5.023 |
| w27 | 9 | 0.04792 | 10.114 |
| w28 | 17 | -0.046635 | 0.044 |
| w29 | 2 | 0.183852 | 4.211 |
| w30 | 2 | -0.053589 | -1.031 |
| w31 | 10 | 0.142347 | 4.187 |
| w32 | 6 | 0.038984 | -11.449 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 16 | 0.054766 | 16.016 |
| w12 | 6 | 0.123662 | 17.256 |
| w13 | 7 | 0.077693 | 3.378 |
| w14 | 4 | 0.062177 | -0.776 |
| w15 | 6 | -0.04005 | -3.401 |
| w16 | 4 | -0.012985 | 5.329 |
| w17 | 2 | 0.208587 | 16.826 |
| w18 | 10 | -0.089864 | -15.561 |
| w19 | 14 | 0.022587 | 10.673 |
| w20 | 7 | -0.066389 | -1.52 |
| w21 | 11 | 0.012677 | 0.502 |
| w22 | 3 | -0.041485 | 4.551 |
| w23 | 7 | 0.047944 | 8.949 |
| w24 | 4 | 0.000323 | 2.064 |
| w25 | 10 | 0.129462 | 3.023 |
| w26 | 9 | 0.026874 | 12.396 |
| w27 | 11 | -0.048653 | 11.621 |
| w28 | 12 | -0.03358 | -2.055 |
| w29 | 2 | 0.166741 | 2.742 |
| w30 | 4 | -0.052709 | -7.149 |
| w31 | 18 | 0.186561 | 13.327 |
| w32 | 6 | 0.040464 | -7.321 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | 0.106257 | 3.571 |
| w14 | 2 | 0.059828 | 1.715 |
| w15 | 8 | -0.061898 | -15.012 |
| w16 | 2 | 0.066915 | 1.131 |
| w17 | 4 | 0.244535 | 4.6 |
| w18 | 8 | -0.038088 | 10.956 |
| w19 | 13 | 0.188949 | 6.778 |
| w20 | 5 | -0.19321 | -23.841 |
| w21 | 8 | 0.030836 | 8.617 |
| w22 | 4 | 0.004853 | 1.63 |
| w23 | 5 | 0.03039 | 6.028 |
| w24 | 3 | 0.029249 | 5.162 |
| w25 | 9 | 0.093867 | 2.937 |
| w26 | 10 | 0.076672 | 0.053 |
| w27 | 10 | 0.014262 | 6.779 |
| w28 | 15 | -0.063685 | -0.487 |
| w29 | 9 | 0.103742 | 5.135 |
| w30 | 7 | -0.044565 | -3.355 |
| w31 | 20 | 0.164568 | 11.773 |
| w32 | 8 | -0.010263 | -12.073 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | 0.014211 | -2.479 |
| w16 | 0 | 0.059837 | 0.0 |
| w17 | 4 | 0.243359 | 11.683 |
| w18 | 5 | -0.047428 | -4.776 |
| w19 | 17 | 0.109897 | 7.912 |
| w20 | 6 | -0.182419 | -13.643 |
| w21 | 5 | 0.041495 | 13.83 |
| w22 | 4 | -0.036864 | 6.348 |
| w23 | 9 | 0.052515 | 8.365 |
| w24 | 4 | -0.029188 | 4.726 |
| w25 | 12 | 0.168616 | 7.368 |
| w26 | 10 | 0.192557 | 13.837 |
| w27 | 9 | 0.004863 | 17.085 |
| w28 | 17 | 0.013231 | 4.107 |
| w29 | 4 | 0.153077 | 2.988 |
| w30 | 7 | -0.116876 | -1.993 |
| w31 | 13 | 0.099273 | 7.627 |
| w32 | 12 | 0.026041 | -3.081 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | -0.132341 | -1.593 |
| w16 | 2 | 0.00852 | 1.38 |
| w17 | 4 | 0.296928 | 11.884 |
| w18 | 4 | 0.014937 | 5.639 |
| w19 | 9 | 0.09298 | 4.506 |
| w20 | 1 | 0.062645 | 6.049 |
| w21 | 9 | 0.012566 | -21.149 |
| w22 | 3 | 0.016536 | 0.404 |
| w23 | 5 | -0.015415 | 2.757 |
| w24 | 0 | 0.020046 | 0.0 |
| w25 | 2 | -0.01057 | -2.159 |
| w26 | 3 | -0.054695 | 1.749 |
| w27 | 0 | -0.005975 | 0.0 |
| w28 | 7 | 0.047171 | 7.223 |
| w29 | 1 | 0.177483 | 7.184 |
| w30 | 4 | 0.023232 | -1.425 |
| w31 | 4 | 0.022798 | -1.509 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.308754 | 16.541 |
| w18 | 5 | -0.058187 | 3.013 |
| w19 | 13 | 0.0773 | 7.058 |
| w20 | 8 | -0.131782 | -13.082 |
| w21 | 13 | 0.005273 | -1.407 |
| w22 | 5 | -0.025587 | 1.826 |
| w23 | 4 | 0.032508 | -2.111 |
| w24 | 6 | -0.079894 | -10.185 |
| w25 | 8 | 0.035433 | -1.283 |
| w26 | 8 | -0.079931 | -2.562 |
| w27 | 10 | 0.024698 | 10.803 |
| w28 | 15 | -0.059352 | -10.443 |
| w29 | 5 | 0.117165 | 6.978 |
| w30 | 12 | -0.018058 | -3.718 |
| w31 | 14 | 0.066276 | 4.932 |
| w32 | 10 | 0.042174 | -7.165 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | 0.054696 | 7.037 |
| w22 | 5 | -0.005595 | 2.553 |
| w23 | 10 | 0.025721 | 5.803 |
| w24 | 6 | -0.054128 | -2.96 |
| w25 | 10 | 0.0807 | 1.119 |
| w26 | 9 | -0.058359 | -4.276 |
| w27 | 7 | -0.026875 | 8.986 |
| w28 | 16 | -0.016936 | 6.458 |
| w29 | 6 | 0.024595 | 3.202 |
| w30 | 5 | -0.129684 | -4.857 |
| w31 | 15 | 0.120315 | 8.517 |
| w32 | 10 | 0.072933 | 7.271 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | -0.015059 | 4.0 |
| w23 | 13 | 0.111596 | 2.83 |
| w24 | 3 | -0.016095 | 1.35 |
| w25 | 3 | -0.049536 | -0.355 |
| w26 | 11 | 0.017769 | 6.438 |
| w27 | 9 | 0.01326 | 8.052 |
| w28 | 16 | -0.049219 | -9.501 |
| w29 | 6 | 0.037547 | 6.085 |
| w30 | 6 | -0.048238 | 0.79 |
| w31 | 8 | 0.014153 | 2.956 |
| w32 | 7 | -0.026703 | 8.521 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 3 | -0.005419 | -4.732 |
| w26 | 10 | 0.092 | 16.174 |
| w27 | 4 | 0.016619 | 5.193 |
| w28 | 16 | 0.074718 | 15.102 |
| w29 | 3 | 0.280181 | 6.469 |
| w30 | 2 | -0.10232 | -3.16 |
| w31 | 18 | 0.17436 | 2.551 |
| w32 | 9 | 0.065013 | 1.43 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 3 | -0.061932 | 0.23 |
| w6 | 8 | 0.106568 | 35.581 |
| w7 | 6 | -0.016837 | 3.242 |
| w8 | 9 | 0.062005 | -1.898 |
| w9 | 5 | -0.09603 | -1.52 |
| w10 | 11 | -0.076903 | 0.949 |
| w11 | 6 | 0.02102 | 15.084 |
| w12 | 11 | 0.067011 | -14.955 |
| w13 | 5 | 0.099206 | 5.722 |
| w14 | 6 | 0.03001 | 5.362 |
| w15 | 5 | -0.004316 | -3.21 |
| w16 | 3 | -0.073922 | 2.507 |
| w17 | 3 | 0.312553 | 14.848 |
| w18 | 2 | -0.150471 | -5.36 |
| w19 | 10 | 0.161447 | 47.922 |
| w20 | 4 | 0.088508 | -1.661 |
| w21 | 10 | 0.061053 | -26.502 |
| w22 | 3 | 0.041668 | -1.247 |
| w23 | 4 | -0.157845 | -8.725 |
| w24 | 4 | -0.074906 | -0.403 |
| w25 | 11 | 0.033207 | 0.575 |
| w26 | 3 | 0.164624 | 28.837 |
| w27 | 5 | -0.024819 | 1.713 |
| w28 | 11 | 0.1069 | 4.252 |
| w29 | 3 | 0.119322 | 1.798 |
| w30 | 3 | -0.076388 | -3.545 |
| w31 | 11 | 0.067764 | 3.57 |
| w32 | 4 | 0.042415 | -0.243 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 9 | 0.12206 | 3.858 |
| w7 | 7 | -0.089916 | 2.599 |
| w8 | 7 | 0.066852 | -5.198 |
| w9 | 3 | -0.002135 | -1.605 |
| w10 | 6 | 0.097674 | 3.472 |
| w11 | 5 | 0.055323 | -6.547 |
| w12 | 11 | 0.184868 | 24.93 |
| w13 | 7 | 0.174336 | 11.347 |
| w14 | 6 | 0.062819 | 7.971 |
| w15 | 3 | 0.010754 | 0.751 |
| w16 | 5 | -0.033722 | 3.586 |
| w17 | 2 | 0.096559 | 1.88 |
| w18 | 5 | -0.209418 | -2.93 |
| w19 | 5 | 0.104613 | 13.16 |
| w20 | 2 | -0.293707 | -5.374 |
| w21 | 10 | -0.018827 | 8.554 |
| w22 | 4 | -0.071305 | 1.283 |
| w23 | 2 | -0.011849 | -0.386 |
| w24 | 2 | -0.128174 | -0.091 |
| w25 | 5 | 0.055511 | 3.655 |
| w26 | 3 | 0.124869 | 6.918 |
| w27 | 6 | 0.01055 | -10.576 |
| w28 | 10 | 0.005549 | 7.709 |
| w29 | 4 | 0.053775 | -7.496 |
| w30 | 2 | 0.066053 | 9.579 |
| w31 | 7 | -0.044092 | -2.03 |
| w32 | 1 | -0.131999 | -0.298 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.229682 | 19.476 |
| w18 | 7 | 0.023853 | 14.81 |
| w19 | 13 | 0.040811 | 12.298 |
| w20 | 4 | -0.029686 | -0.873 |
| w21 | 9 | 0.050282 | 16.276 |
| w22 | 5 | 0.225067 | 10.485 |
| w23 | 7 | -0.233891 | -10.741 |
| w24 | 4 | -0.128487 | -1.211 |
| w25 | 13 | 0.160302 | 8.509 |
| w26 | 9 | 0.27081 | 12.187 |
| w27 | 9 | -0.013141 | 8.39 |
| w28 | 14 | 0.090224 | 13.15 |
| w29 | 5 | 0.187483 | -0.063 |
| w30 | 7 | -0.061166 | -3.663 |
| w31 | 15 | 0.168492 | 10.53 |
| w32 | 7 | 0.031646 | -4.742 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 11 | -0.156253 | 6.97 |
| w19 | 13 | 0.061244 | 13.602 |
| w20 | 6 | -0.152833 | -8.531 |
| w21 | 10 | 0.135518 | 5.019 |
| w22 | 9 | 0.148429 | 8.845 |
| w23 | 8 | -0.02831 | -3.47 |
| w24 | 5 | -0.107183 | -1.656 |
| w25 | 12 | 0.103862 | 9.497 |
| w26 | 11 | 0.145122 | 29.695 |
| w27 | 2 | -0.064996 | 19.801 |
| w28 | 15 | 0.126159 | 4.438 |
| w29 | 4 | 0.213602 | 6.318 |
| w30 | 7 | -0.202222 | -6.483 |
| w31 | 19 | 0.211727 | 26.881 |
| w32 | 8 | 0.021255 | 9.614 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | -0.148542 | -27.998 |
| w21 | 6 | 0.1903 | 10.788 |
| w22 | 0 | None | 0.0 |
| w23 | 11 | -0.017847 | 8.753 |
| w24 | 2 | -0.021286 | 1.162 |
| w25 | 6 | 0.283527 | 4.021 |
| w26 | 17 | 0.200859 | 19.341 |
| w27 | 7 | -0.044143 | 28.051 |
| w28 | 14 | 0.012626 | 2.465 |
| w29 | 5 | 0.158698 | 4.959 |
| w30 | 11 | -0.084172 | -4.687 |
| w31 | 16 | 0.083303 | 1.993 |
| w32 | 7 | 0.023919 | 3.26 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 7 | 0.083203 | 10.529 |
| w23 | 10 | 0.039934 | 5.759 |
| w24 | 7 | -0.006022 | 2.261 |
| w25 | 4 | 0.035803 | 2.957 |
| w26 | 13 | 0.097043 | 4.416 |
| w27 | 9 | 0.107157 | 20.587 |
| w28 | 12 | 0.075817 | 10.732 |
| w29 | 5 | 0.164711 | 4.829 |
| w30 | 7 | -0.059557 | -2.637 |
| w31 | 16 | 0.04787 | -3.282 |
| w32 | 9 | 0.087847 | -1.747 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 12 | -0.013159 | 13.59 |
| w29 | 7 | 0.230026 | 7.421 |
| w30 | 7 | -0.105262 | -9.368 |
| w31 | 17 | 0.111323 | 6.454 |
| w32 | 4 | -0.057186 | 0.761 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.073359 | 0.257 |
| w18 | 12 | 0.037246 | -0.864 |
| w19 | 10 | -0.016482 | -0.945 |
| w20 | 6 | -0.085739 | -4.632 |
| w21 | 8 | -0.010959 | 3.312 |
| w22 | 5 | -0.023616 | 3.292 |
| w23 | 7 | 0.047329 | 4.994 |
| w24 | 6 | -0.05792 | 3.794 |
| w25 | 7 | -0.013873 | -2.657 |
| w26 | 11 | 0.224745 | 12.929 |
| w27 | 11 | 0.066025 | 14.41 |
| w28 | 12 | -0.045172 | -3.457 |
| w29 | 8 | 0.039351 | 4.301 |
| w30 | 2 | -0.014747 | -0.043 |
| w31 | 15 | 0.112848 | 7.723 |
| w32 | 12 | 0.106075 | 2.459 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 7 | -0.100463 | -1.296 |
| w19 | 10 | -0.048353 | -0.936 |
| w20 | 10 | 0.054307 | -1.128 |
| w21 | 5 | -0.020606 | 3.302 |
| w22 | 3 | -0.037534 | -0.091 |
| w23 | 9 | -0.068925 | -3.201 |
| w24 | 7 | -0.044336 | 5.614 |
| w25 | 9 | 0.03808 | 0.546 |
| w26 | 9 | 0.036576 | 4.586 |
| w27 | 6 | -0.043576 | 7.302 |
| w28 | 14 | 0.038191 | 3.255 |
| w29 | 6 | 0.155333 | 3.3 |
| w30 | 11 | -0.028782 | -4.6 |
| w31 | 20 | 0.133493 | 8.361 |
| w32 | 14 | 0.04463 | -0.464 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 12 | 0.111004 | 22.609 |
| w29 | 6 | 0.183457 | 0.533 |
| w30 | 10 | -0.017763 | -3.365 |
| w31 | 12 | 0.112212 | -0.163 |
| w32 | 5 | 0.039237 | -1.926 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | -0.088319 | -1.819 |
| w16 | 0 | -0.007043 | 0.0 |
| w17 | 4 | 0.062931 | 1.096 |
| w18 | 8 | -0.082787 | -0.475 |
| w19 | 15 | 0.078688 | 4.977 |
| w20 | 6 | -0.194349 | -7.962 |
| w21 | 9 | -0.004566 | 3.705 |
| w22 | 5 | 0.025379 | -1.555 |
| w23 | 4 | 0.004107 | -0.802 |
| w24 | 12 | -0.023889 | -2.127 |
| w25 | 9 | -0.034624 | -4.095 |
| w26 | 9 | 0.054344 | 1.63 |
| w27 | 7 | 0.012441 | 2.296 |
| w28 | 17 | -0.002765 | 0.167 |
| w29 | 6 | -0.012073 | 2.783 |
| w30 | 6 | -0.11467 | -4.068 |
| w31 | 13 | 0.011011 | 4.282 |
| w32 | 8 | 0.026303 | -8.164 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 10 | -0.009223 | 4.566 |
| w26 | 9 | 0.09181 | 7.895 |
| w27 | 7 | -0.02191 | 12.082 |
| w28 | 17 | 0.019182 | 1.406 |
| w29 | 5 | 0.019443 | 1.433 |
| w30 | 6 | -0.014716 | -3.81 |
| w31 | 13 | 0.071339 | 0.765 |
| w32 | 13 | 0.023853 | -8.937 |

