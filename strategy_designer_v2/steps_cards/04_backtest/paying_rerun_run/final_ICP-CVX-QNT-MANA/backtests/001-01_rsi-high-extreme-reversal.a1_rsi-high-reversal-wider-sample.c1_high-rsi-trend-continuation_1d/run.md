# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 28 | 0.073673 | 45.978 |
| w23 | 12 | -0.14632 | -7.071 |
| w24 | 44 | 0.107013 | 102.574 |
| w25 | 46 | -0.029178 | -1.608 |
| w26 | 15 | 0.000145 | -2.767 |
| w27 | 35 | -0.026687 | 1.861 |
| w28 | 5 | -0.126709 | -5.174 |
| w29 | 33 | -0.075641 | -17.024 |
| w30 | 10 | 0.160872 | 15.69 |
| w31 | 27 | -0.048183 | -9.389 |
| w32 | 31 | -0.015947 | -7.988 |

- CVXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 14 | -0.054616 | -11.279 |
| w22 | 28 | 0.132781 | 50.7 |
| w23 | 10 | -0.044162 | -5.728 |
| w24 | 30 | -0.013111 | 2.231 |
| w25 | 20 | 0.16613 | 38.0 |
| w26 | 32 | -0.099225 | -9.912 |
| w27 | 29 | 0.178796 | 82.617 |
| w28 | 17 | 0.077249 | 8.374 |
| w29 | 28 | 0.118186 | 33.537 |
| w30 | 14 | -0.096743 | -8.028 |
| w31 | 38 | -0.202243 | -24.516 |
| w32 | 34 | 0.070892 | 19.204 |

- QNTUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 27 | 0.047975 | 5.55 |
| w23 | 24 | -0.09132 | -13.776 |
| w24 | 37 | 0.015167 | 13.822 |
| w25 | 30 | -0.051683 | -15.222 |
| w26 | 6 | -0.069556 | -3.56 |
| w27 | 30 | 0.06976 | 23.953 |
| w28 | 15 | -0.063316 | -4.701 |
| w29 | 39 | -0.004552 | 2.756 |
| w30 | 20 | -0.107941 | -13.561 |
| w31 | 33 | -0.127813 | -19.665 |
| w32 | 17 | -0.114262 | -17.482 |

- MANAUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 42 | -0.059663 | -8.631 |
| w18 | 32 | 0.151223 | 92.644 |
| w19 | 22 | -0.023703 | -8.624 |
| w20 | 23 | -0.04663 | -11.354 |
| w21 | 5 | -0.087898 | -6.465 |
| w22 | 28 | 0.119127 | 46.203 |
| w23 | 10 | -0.231534 | -11.621 |
| w24 | 40 | 0.025325 | 35.539 |
| w25 | 28 | 0.115678 | 19.015 |
| w26 | 14 | -0.164023 | -12.582 |
| w27 | 47 | 0.077249 | 42.841 |
| w28 | 17 | 0.030383 | 1.892 |
| w29 | 23 | -0.01702 | -6.064 |
| w30 | 19 | 0.006225 | -10.423 |
| w31 | 28 | -0.121912 | -14.108 |
| w32 | 22 | -0.010334 | -5.283 |

