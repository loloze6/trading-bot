# Backtest of 091-01.c2.g1_agitation-graded-up-day-fade_1d

- Plan: `../../../../03_test_plan/night11_spike_run/plans/091-01.c2.g1_agitation-graded-up-day-fade_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 988 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 8 | -0.003038 | -13.148 |
| w17 | 6 | 0.118012 | 5.337 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.010956 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | 0.071714 | 1.316 |
| w26 | 3 | 0.026074 | 0.686 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.025215 | 1.108 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 7 | 0.019392 | 1.725 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 5 | 0.09951 | 4.424 |
| w26 | 1 | -0.061084 | -1.853 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.007297 | -0.58 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 11 | 0.057439 | 0.76 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 10 | 0.021983 | 1.594 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | 0.028069 | 0.736 |
| w20 | 14 | -0.03614 | -5.015 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 12 | -0.075417 | -12.306 |
| w26 | 3 | 0.020895 | -0.433 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.028032 | -1.979 |
| w30 | 5 | -0.054572 | -8.997 |
| w31 | 9 | 0.051774 | 3.305 |
| w32 | 6 | 0.067294 | 1.667 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 13 | 0.080824 | 7.044 |
| w27 | 1 | 0.134121 | 3.213 |
| w28 | 18 | 0.06941 | 9.464 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | 0.036087 | 6.737 |
| w31 | 2 | 0.085922 | 2.087 |
| w32 | 0 | None | 0.0 |

- FILUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 4 | 0.011689 | 0.056 |
| w26 | 9 | -0.058831 | -5.703 |
| w27 | 1 | 0.022859 | 0.259 |
| w28 | 12 | -0.077122 | -5.109 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.068535 | -21.761 |
| w31 | 3 | -0.006664 | -0.22 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 1 | -0.004873 | -1.703 |
| w26 | 15 | -0.096177 | -7.01 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | -0.013298 | 1.223 |
| w29 | 0 | None | 0.0 |
| w30 | 4 | -0.02677 | -0.609 |
| w31 | 5 | 0.088191 | 3.786 |
| w32 | 0 | None | 0.0 |

- AAVEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.075197 | -2.988 |
| w26 | 7 | 0.066429 | 1.807 |
| w27 | 0 | None | 0.0 |
| w28 | 16 | -0.071448 | -4.812 |
| w29 | 3 | 0.045139 | 0.566 |
| w30 | 5 | -0.078061 | -2.962 |
| w31 | 10 | -0.031024 | -2.074 |
| w32 | 5 | -0.136681 | -12.59 |

- BCHUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12, w13 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.050471 | 2.615 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 23 | 0.093366 | 18.02 |
| w21 | 4 | 0.025125 | 0.415 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.088214 | -9.82 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.094778 | 3.431 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | 0.046537 | 2.864 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.047945 | -2.241 |
| w31 | 5 | 0.056779 | 2.357 |
| w32 | 7 | -0.166231 | -18.085 |

- DOTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.03515 | 1.145 |
| w26 | 13 | -0.005305 | -2.433 |
| w27 | 1 | 0.070413 | 1.792 |
| w28 | 16 | -0.014538 | -0.637 |
| w29 | 0 | None | 0.0 |
| w30 | 13 | 0.10249 | 13.086 |
| w31 | 14 | -0.084081 | -7.719 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23, w24 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | None | 0.0 |
| w26 | 12 | -0.021694 | -0.631 |
| w27 | 1 | 0.12984 | 2.718 |
| w28 | 10 | 0.090675 | 5.755 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.034751 | 4.843 |
| w31 | 5 | -0.042819 | -2.519 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25, w26, w27 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 17 | 0.027053 | 5.205 |
| w29 | 1 | 0.040983 | 0.567 |
| w30 | 6 | -0.01813 | 0.133 |
| w31 | 3 | 0.026216 | 1.032 |
| w32 | 2 | -0.066221 | -2.761 |

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 988 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 6 | 0.047522 | 2.258 |
| w8 | 0 | None | 0.0 |
| w9 | 6 | 0.016931 | 2.111 |
| w10 | 5 | 0.058463 | 0.814 |
| w11 | 5 | 0.089876 | 5.346 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | 0.060217 | 3.822 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.052394 | 1.56 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | 0.061102 | 4.841 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 14 | -0.037568 | -2.737 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 11 | -0.162198 | -14.97 |
| w27 | 0 | None | 0.0 |
| w28 | 12 | 0.015007 | 0.129 |
| w29 | 0 | None | 0.0 |
| w30 | 12 | -0.008256 | -0.732 |
| w31 | 4 | -0.04865 | -1.739 |
| w32 | 0 | None | 0.0 |

