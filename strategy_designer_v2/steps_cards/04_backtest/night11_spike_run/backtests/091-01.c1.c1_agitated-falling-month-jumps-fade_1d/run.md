# Backtest of 091-01.c1.c1_agitated-falling-month-jumps-fade_1d

- Plan: `../../../../03_test_plan/night11_spike_run/plans/091-01.c1.c1_agitated-falling-month-jumps-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 790 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 4 | 0.103122 | 1.529 |
| w13 | 19 | 0.202302 | 34.711 |
| w14 | 0 | None | 0.0 |
| w15 | 12 | 0.055061 | 3.791 |
| w16 | 13 | 0.024478 | -6.292 |
| w17 | 25 | 0.072213 | 14.038 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | 0.004365 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.028894 | 2.284 |
| w24 | 11 | -0.040982 | -2.228 |
| w25 | 13 | 0.062982 | 7.402 |
| w26 | 13 | -0.208835 | -26.244 |
| w27 | 11 | 0.090187 | 1.183 |
| w28 | 36 | -0.00435 | -1.814 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | -0.024374 | 1.397 |
| w31 | 11 | 0.078243 | 5.212 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | 0.068231 | -1.224 |
| w22 | 12 | 0.167995 | -4.603 |
| w23 | 6 | -0.033302 | -2.727 |
| w24 | 2 | -0.068279 | 0.412 |
| w25 | 24 | -0.012193 | 0.586 |
| w26 | 14 | -0.112771 | -15.259 |
| w27 | 2 | 0.002842 | -0.296 |
| w28 | 32 | 0.066243 | -1.337 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.045898 | -10.76 |
| w31 | 6 | -0.061284 | -3.113 |
| w32 | 10 | 0.035036 | 0.708 |

- XMRUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 10 | 0.086203 | 6.105 |
| w12 | 1 | 0.08913 | 0.412 |
| w13 | 18 | 0.087791 | -0.752 |
| w14 | 0 | None | 0.0 |
| w15 | 11 | 0.065091 | -4.993 |
| w16 | 10 | -0.025262 | -5.969 |
| w17 | 24 | 0.13316 | 13.299 |
| w18 | 13 | -0.07245 | -2.093 |
| w19 | 12 | -0.051762 | -6.869 |
| w20 | 28 | -0.017489 | -12.063 |
| w21 | 11 | -0.01008 | -4.931 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 8 | -0.101638 | -6.29 |
| w25 | 42 | 0.022986 | 21.952 |
| w26 | 15 | 0.075099 | -8.787 |
| w27 | 13 | 0.093154 | 1.052 |
| w28 | 13 | 0.031044 | -3.617 |
| w29 | 15 | -0.138278 | -4.293 |
| w30 | 6 | -0.029364 | -1.978 |
| w31 | 15 | -0.027029 | -0.803 |
| w32 | 14 | 0.019209 | 13.299 |

- INJUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 18 | 0.02669 | -1.058 |
| w26 | 30 | -0.034881 | -16.09 |
| w27 | 6 | 0.077547 | 5.775 |
| w28 | 33 | 0.091697 | 11.46 |
| w29 | 1 | 0.113015 | 2.127 |
| w30 | 24 | 0.008677 | 18.925 |
| w31 | 8 | 0.059819 | 13.291 |
| w32 | 4 | 0.082711 | 1.496 |

- FILUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 12 | -0.007317 | -16.037 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | -0.060996 | -4.232 |
| w25 | 15 | 0.054199 | 5.777 |
| w26 | 22 | 0.030084 | -3.335 |
| w27 | 5 | 0.065054 | 3.577 |
| w28 | 37 | 0.05956 | 15.048 |
| w29 | 3 | 0.064166 | 1.539 |
| w30 | 18 | -0.46276 | -36.264 |
| w31 | 20 | -0.011868 | 18.554 |
| w32 | 16 | 0.001778 | 11.854 |

- DOGEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 23 | 0.196465 | 3.315 |
| w21 | 10 | 0.031131 | 0.322 |
| w22 | 0 | None | 0.0 |
| w23 | 3 | -0.030171 | 0.76 |
| w24 | 0 | None | 0.0 |
| w25 | 15 | 0.088123 | 19.304 |
| w26 | 29 | 0.046544 | 11.358 |
| w27 | 6 | 0.068628 | 1.723 |
| w28 | 40 | -0.048529 | -2.381 |
| w29 | 7 | 0.068075 | -4.975 |
| w30 | 11 | -0.009815 | 3.166 |
| w31 | 11 | 0.0937 | 13.657 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | -0.157382 | -6.678 |
| w24 | 3 | -0.0095 | -2.127 |
| w25 | 14 | 0.060742 | 11.108 |
| w26 | 12 | -0.02114 | -13.142 |
| w27 | 0 | None | 0.0 |
| w28 | 35 | 0.169452 | 13.487 |
| w29 | 0 | None | 0.0 |
| w30 | 19 | 0.047756 | 13.104 |
| w31 | 18 | 0.044614 | 4.954 |
| w32 | 4 | -0.159797 | -19.465 |

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 18 | 0.114522 | 5.347 |
| w14 | 0 | None | 0.0 |
| w15 | 16 | 0.009987 | -7.73 |
| w16 | 8 | -0.003452 | -5.877 |
| w17 | 18 | 0.058113 | 7.825 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 30 | 0.213335 | 21.95 |
| w21 | 24 | -0.032732 | -4.181 |
| w22 | 0 | None | 0.0 |
| w23 | 6 | 0.087072 | -4.242 |
| w24 | 6 | -0.062477 | -7.264 |
| w25 | 6 | 0.034125 | 1.753 |
| w26 | 19 | 0.050562 | -9.363 |
| w27 | 6 | 0.10723 | 4.643 |
| w28 | 14 | -0.180511 | -3.699 |
| w29 | 0 | None | 0.0 |
| w30 | 8 | 0.105495 | -6.12 |
| w31 | 13 | 0.033835 | -0.114 |
| w32 | 12 | -0.00783 | 0.54 |

- DOTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.208163 | -3.031 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | 0.040747 | 1.171 |
| w26 | 28 | -0.046513 | 4.466 |
| w27 | 4 | 0.041858 | 5.978 |
| w28 | 39 | 0.0466 | 8.996 |
| w29 | 9 | 0.042188 | -7.238 |
| w30 | 22 | -0.030785 | 2.306 |
| w31 | 14 | -0.030356 | 0.224 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 17 | 0.094683 | 4.882 |
| w26 | 26 | 0.016026 | 12.421 |
| w27 | 5 | 0.11951 | 8.67 |
| w28 | 31 | -0.081255 | 2.966 |
| w29 | 7 | -0.034211 | 1.648 |
| w30 | 16 | -0.01798 | -0.527 |
| w31 | 9 | 0.090376 | 11.411 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 790 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 24 | -0.065704 | -14.486 |
| w27 | 4 | 0.048002 | 4.169 |
| w28 | 43 | 0.119558 | 24.348 |
| w29 | 5 | -0.029863 | 0.584 |
| w30 | 14 | 0.003523 | 0.488 |
| w31 | 9 | 0.017323 | 10.429 |
| w32 | 7 | 0.050251 | -7.621 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | 0.145594 | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 4 | 0.040783 | 1.032 |
| w5 | 9 | 0.021911 | -6.246 |
| w6 | 6 | 0.059257 | -3.894 |
| w7 | 10 | 0.107639 | -1.502 |
| w8 | 0 | None | 0.0 |
| w9 | 14 | -0.057671 | -4.543 |
| w10 | 5 | 0.015945 | -0.248 |
| w11 | 13 | -0.033729 | 6.778 |
| w12 | 0 | None | 0.0 |
| w13 | 15 | 0.128552 | 8.806 |
| w14 | 0 | None | 0.0 |
| w15 | 13 | 0.119299 | 1.416 |
| w16 | 8 | -0.152345 | -13.289 |
| w17 | 20 | 0.069698 | 13.312 |
| w18 | 15 | -0.076808 | 1.266 |
| w19 | 0 | None | 0.0 |
| w20 | 27 | 0.247221 | 15.03 |
| w21 | 3 | 0.089438 | 5.606 |
| w22 | 12 | -0.079734 | -3.899 |
| w23 | 18 | -0.184983 | -19.44 |
| w24 | 4 | -0.095833 | -10.019 |
| w25 | 17 | 0.062994 | -5.035 |
| w26 | 28 | 0.079806 | -3.265 |
| w27 | 3 | 0.012509 | -2.447 |
| w28 | 39 | -0.099057 | -15.124 |
| w29 | 4 | 0.018469 | 1.004 |
| w30 | 22 | -0.095179 | 3.146 |
| w31 | 13 | 0.003427 | 12.343 |
| w32 | 0 | None | 0.0 |

