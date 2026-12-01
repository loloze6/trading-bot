# Backtest of 035-01.b1_calm-market-nearness-to-high_1d

- Plan: `../../../../../03_test_plan/replay_night7_rangefail_run/plans/035-01.b1_calm-market-nearness-to-high_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 42 | 0.00033 | 27.757 |
| w4 | 6 | 0.059523 | -16.159 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 17 | 0.098334 | 7.892 |
| w9 | 18 | 0.083156 | 12.079 |
| w10 | 23 | 0.100955 | 12.402 |
| w11 | 11 | 0.066615 | 16.698 |
| w12 | 10 | -0.023269 | -2.19 |
| w13 | 20 | 0.120686 | 25.192 |
| w14 | 23 | 0.037907 | 8.831 |
| w15 | 44 | 0.067612 | 37.465 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 28 | 0.058064 | 4.087 |
| w19 | 17 | 0.002834 | 0.606 |
| w20 | 3 | 0.061453 | -3.057 |
| w21 | 18 | -0.057939 | -11.519 |
| w22 | 44 | 0.012898 | 23.614 |
| w23 | 27 | -0.031467 | -2.573 |
| w24 | 33 | -0.000831 | 27.313 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | -0.011918 | 0.292 |
| w28 | 11 | -0.14992 | -7.589 |
| w29 | 27 | 0.036475 | -2.123 |
| w30 | 25 | -0.005496 | 0.956 |
| w31 | 6 | 0.074132 | 2.597 |
| w32 | 9 | 0.307281 | 22.429 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 1 | -0.210518 | -0.018 |
| w4 | 1 | -0.087046 | -3.419 |
| w5 | 0 | None | 0.0 |
| w6 | 2 | -0.069166 | -1.24 |
| w7 | 4 | -0.023079 | -0.214 |
| w8 | 22 | 0.035682 | 3.135 |
| w9 | 17 | 0.002202 | -2.229 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 22 | 0.045833 | 2.39 |
| w13 | 22 | 0.094555 | 13.988 |
| w14 | 21 | -0.036925 | 7.25 |
| w15 | 1 | 0.28321 | 2.71 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | 0.069946 | 7.027 |
| w19 | 21 | -0.110366 | -7.309 |
| w20 | 5 | 0.036194 | 4.036 |
| w21 | 26 | -0.054866 | -4.485 |
| w22 | 18 | -0.015729 | -0.005 |
| w23 | 16 | -0.030943 | -2.432 |
| w24 | 28 | -0.093269 | -10.055 |
| w25 | 19 | 0.001428 | -1.798 |
| w26 | 6 | 0.041601 | -3.001 |
| w27 | 12 | -0.056275 | 0.321 |
| w28 | 0 | None | 0.0 |
| w29 | 24 | 0.03307 | 1.859 |
| w30 | 15 | -0.245362 | -16.163 |
| w31 | 23 | 0.031776 | -1.187 |
| w32 | 24 | 0.124512 | 11.189 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | 0.100439 | 9.386 |
| w14 | 17 | 0.131806 | 16.308 |
| w15 | 16 | 0.220193 | 109.371 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | -0.036115 | -0.481 |
| w18 | 30 | -0.025005 | -4.564 |
| w19 | 17 | 0.062286 | 4.487 |
| w21 | 0 | 0.008482 | 0.0 |
| w22 | 0 | -0.130569 | 0.0 |
| w23 | 0 | -0.033253 | 0.0 |
| w24 | 15 | 0.083279 | 8.144 |
| w25 | 19 | 0.03651 | 6.354 |
| w26 | 8 | 0.114031 | 9.788 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 27 | 0.056636 | 13.493 |
| w30 | 28 | -0.223931 | -9.124 |
| w31 | 1 | 0.345297 | 6.971 |
| w32 | 16 | 0.168662 | 13.923 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 20 | -0.020534 | 2.644 |
| w15 | 22 | 0.041792 | -11.299 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 19 | -0.032998 | -10.666 |
| w19 | 22 | -0.001559 | -2.586 |
| w20 | 1 | 0.109218 | 2.773 |
| w21 | 6 | -0.044777 | -1.123 |
| w22 | 35 | -0.009719 | 1.299 |
| w23 | 13 | 0.054214 | 22.092 |
| w24 | 10 | -0.129894 | -5.519 |
| w25 | 1 | -0.114719 | -3.351 |
| w26 | 9 | 0.011391 | -0.054 |
| w27 | 21 | -0.015731 | 0.164 |
| w28 | 0 | None | 0.0 |
| w29 | 26 | -0.181868 | -11.324 |
| w30 | 26 | -0.185744 | -10.464 |
| w31 | 2 | 0.173238 | 5.967 |
| w32 | 2 | 0.216477 | 19.043 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 19 | 0.039159 | 5.287 |
| w9 | 4 | -0.093466 | -5.986 |
| w10 | 7 | -0.087791 | -4.088 |
| w11 | 38 | 0.080113 | 26.819 |
| w12 | 24 | 0.013497 | 2.789 |
| w13 | 18 | 0.055867 | 18.222 |
| w14 | 24 | 0.074141 | 30.647 |
| w15 | 7 | -0.006831 | -19.664 |
| w16 | 2 | 0.401854 | 20.156 |
| w17 | 0 | None | 0.0 |
| w18 | 35 | -0.063084 | -1.672 |
| w19 | 28 | 0.058687 | 3.037 |
| w20 | 8 | 0.056985 | 7.608 |
| w21 | 1 | -0.165432 | -10.295 |
| w22 | 24 | -0.053053 | -1.851 |
| w23 | 29 | -0.128807 | -7.813 |
| w24 | 37 | -0.057072 | 3.376 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.134969 | -6.782 |
| w31 | 6 | 0.207857 | 9.22 |
| w32 | 13 | 0.180444 | 26.964 |

- ADAUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 26 | -0.155133 | -7.564 |
| w19 | 20 | -0.043467 | -6.58 |
| w20 | 3 | -0.196379 | -0.635 |
| w21 | 19 | -0.130071 | -5.591 |
| w22 | 31 | 0.033304 | 10.127 |
| w23 | 18 | 0.014085 | -1.204 |
| w24 | 32 | 0.160874 | 54.254 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.006043 | -1.014 |
| w27 | 9 | 0.253156 | 27.72 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.081373 | 8.922 |
| w30 | 19 | -0.166934 | 0.561 |
| w31 | 8 | -0.011952 | -1.441 |
| w32 | 20 | 0.18135 | 7.032 |

- ATOMUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 29 | -0.0697 | -0.003 |
| w20 | 14 | -0.003097 | 2.368 |
| w21 | 34 | -0.054344 | -12.774 |
| w22 | 37 | -0.013505 | 2.864 |
| w23 | 20 | -0.055355 | -1.566 |
| w24 | 27 | -0.0301 | -3.699 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | -0.045194 | -0.484 |
| w27 | 7 | 0.029389 | 0.12 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.077802 | -3.975 |
| w30 | 6 | -0.038073 | -0.09 |
| w31 | 23 | -0.046476 | -6.646 |
| w32 | 22 | -0.029211 | -4.238 |

- ALGOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 23 | 0.019815 | -6.835 |
| w22 | 9 | -0.007483 | 1.335 |
| w23 | 17 | -0.056215 | -5.731 |
| w24 | 36 | -0.014431 | 15.122 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.047316 | -0.946 |
| w27 | 27 | 0.023464 | 1.178 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | 0.006976 | 4.578 |
| w30 | 21 | -0.263907 | -9.44 |
| w31 | 18 | 0.072523 | -0.995 |
| w32 | 19 | -0.106352 | -14.379 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 32 | -0.135734 | -2.201 |
| w23 | 20 | -0.023358 | -4.44 |
| w24 | 52 | -0.06303 | -0.192 |
| w25 | 12 | 0.011961 | -0.427 |
| w26 | 10 | 0.23362 | 13.528 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 32 | 0.020644 | 2.76 |
| w30 | 30 | -0.144005 | -10.064 |
| w31 | 49 | 0.022398 | 2.225 |
| w32 | 50 | 0.115722 | -11.291 |

- DOTUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 22 | -0.021124 | -2.751 |
| w24 | 26 | 0.0535 | 13.691 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.052701 | 0.966 |
| w27 | 22 | 0.017052 | 0.444 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | -0.009576 | -0.207 |
| w30 | 11 | -0.051056 | -6.829 |
| w31 | 1 | 0.169426 | 2.067 |
| w32 | 15 | 0.020219 | -9.899 |

- AVAXUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 29 | -0.014426 | 3.052 |
| w28 | 0 | None | 0.0 |
| w29 | 19 | -0.050514 | 0.571 |
| w30 | 14 | 0.160619 | 10.592 |
| w31 | 18 | 0.0318 | 1.536 |
| w32 | 26 | 0.113617 | 8.901 |

- NEARUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23, w24, w25, w26, w27, w28 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 10 | -0.159258 | -5.297 |
| w30 | 22 | -0.009329 | -2.753 |
| w31 | 16 | 0.010989 | 1.405 |
| w32 | 11 | 0.035664 | 9.894 |

- SUIUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 11 | 0.063987 | 2.713 |
| w32 | 23 | 0.154013 | 9.558 |

- ZECUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 13 | 0.003417 | -2.451 |
| w13 | 3 | 0.2935 | 18.401 |
| w14 | 28 | -0.001918 | 11.41 |
| w15 | 3 | -0.145124 | -4.055 |
| w16 | 4 | 0.030675 | 1.284 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | 0.073394 | 5.377 |
| w19 | 17 | 0.132042 | 7.926 |
| w20 | 6 | 0.046613 | 4.091 |
| w21 | 29 | -0.149258 | -17.324 |
| w22 | 28 | -0.068939 | -1.76 |
| w23 | 13 | 0.018388 | 1.746 |
| w24 | 34 | -0.083063 | -2.821 |
| w25 | 1 | 0.04812 | 2.475 |
| w26 | 0 | -0.140975 | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.033682 | -1.151 |
| w30 | 11 | 0.093042 | 48.847 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | 0.089022 | 24.234 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 19 | 0.002237 | -0.943 |
| w13 | 23 | 0.060908 | 16.672 |
| w14 | 31 | -0.134759 | 8.136 |
| w15 | 9 | -0.152817 | -4.997 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 24 | -0.088954 | -4.591 |
| w19 | 17 | -0.108871 | -12.959 |
| w20 | 2 | -0.067965 | -0.593 |
| w21 | 32 | -0.028826 | -19.821 |
| w22 | 29 | -0.03398 | 6.902 |
| w23 | 29 | 0.02583 | 5.8 |
| w24 | 44 | -0.094921 | -7.232 |
| w25 | 1 | 0.131688 | 2.54 |
| w26 | 0 | None | 0.0 |
| w27 | 19 | 0.146366 | 9.524 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.294662 | 22.298 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.18901 | 5.347 |

- CRVUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 24 | -0.003024 | 2.916 |
| w24 | 35 | -0.105256 | -1.979 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.143266 | 34.181 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | 0.171986 | 16.774 |
| w30 | 14 | -0.170207 | -8.692 |
| w31 | 20 | 0.057268 | -2.074 |
| w32 | 30 | 0.052264 | 4.007 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 35 | -0.129334 | -11.649 |
| w25 | 5 | 0.074973 | 9.005 |
| w26 | 3 | -0.071337 | -4.497 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | -0.056817 | -7.025 |
| w30 | 12 | -0.236676 | -5.714 |
| w31 | 11 | 0.025774 | -3.113 |
| w32 | 21 | 0.224586 | 19.602 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 4 | 0.036374 | 1.767 |
| w27 | 24 | -0.008731 | -0.212 |
| w28 | 0 | None | 0.0 |
| w29 | 20 | -0.093039 | -4.333 |
| w30 | 11 | -0.088966 | -4.688 |
| w31 | 22 | 0.053867 | -1.333 |
| w32 | 14 | 0.082782 | 18.822 |

- LDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 20 | 0.041287 | 3.0 |
| w30 | 11 | -0.200842 | -8.886 |
| w31 | 19 | 0.065023 | 1.163 |
| w32 | 18 | 0.147551 | 8.827 |

- ONDOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 34 | -0.165159 | -4.768 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | -0.030158 | -2.829 |
| w27 | 33 | 0.005095 | -1.966 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.075762 | -4.539 |
| w30 | 13 | -0.062865 | -4.878 |
| w31 | 2 | -0.053679 | -3.246 |
| w32 | 17 | -0.084801 | -7.564 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 27 | -0.014521 | 4.927 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.010794 | -1.52 |
| w27 | 23 | 0.010059 | 6.416 |
| w28 | 2 | -0.157875 | -0.911 |
| w29 | 14 | -0.037654 | -1.358 |
| w30 | 17 | -0.107323 | -3.625 |
| w31 | 17 | -0.046097 | -2.611 |
| w32 | 23 | 0.058632 | 12.903 |

- TAOUSD: 0 of 32 windows run. 32 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30, w31, w32 (the coin's history is shorter than the plan's warm-up: 950 days asked).
- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | 0.338944 | -26.946 |
| w22 | 14 | 0.00283 | 0.401 |
| w23 | 24 | -0.010032 | 1.449 |
| w24 | 45 | -0.042037 | 5.722 |
| w25 | 1 | 0.146268 | 2.302 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.13872 | 3.232 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | 0.026641 | 4.879 |
| w30 | 17 | -0.025308 | -1.94 |
| w31 | 23 | 0.027624 | 0.838 |
| w32 | 18 | 0.148635 | 16.416 |

- PEPEUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26, w27, w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 3 | 0.087016 | 3.406 |
| w32 | 18 | 0.15105 | 3.78 |

