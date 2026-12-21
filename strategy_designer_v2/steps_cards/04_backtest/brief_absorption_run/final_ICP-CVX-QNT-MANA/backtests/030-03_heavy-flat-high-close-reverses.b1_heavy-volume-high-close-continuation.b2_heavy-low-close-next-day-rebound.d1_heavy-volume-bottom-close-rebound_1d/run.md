# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 9 | -0.083635 | -9.07 |
| w22 | 8 | -0.060637 | -2.799 |
| w23 | 12 | -0.110095 | -7.942 |
| w24 | 12 | 0.00903 | 3.887 |
| w25 | 2 | 0.115502 | 1.929 |
| w26 | 4 | -0.042807 | -1.317 |
| w27 | 6 | 0.018159 | 0.301 |
| w28 | 2 | -0.051812 | -1.815 |
| w29 | 10 | 0.092105 | 5.268 |
| w30 | 9 | 0.099063 | 10.528 |
| w31 | 5 | -0.002021 | 0.283 |
| w32 | 11 | 0.032184 | -0.613 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | -0.180949 | -10.665 |
| w21 | 6 | -0.028583 | -5.006 |
| w22 | 7 | 0.027057 | 0.419 |
| w23 | 6 | 0.015491 | -0.897 |
| w24 | 6 | 0.097161 | 3.752 |
| w25 | 7 | -0.032148 | -3.04 |
| w26 | 10 | -0.004762 | -0.269 |
| w27 | 6 | -0.05775 | -2.018 |
| w28 | 4 | 0.078634 | 1.884 |
| w29 | 5 | -0.013975 | -0.425 |
| w30 | 4 | 0.139911 | 5.702 |
| w31 | 3 | 0.054683 | 1.796 |
| w32 | 2 | -0.091004 | -4.718 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.169321 | 7.099 |
| w22 | 7 | -0.000351 | -0.984 |
| w23 | 5 | 0.15929 | 4.21 |
| w24 | 8 | 0.015817 | 2.147 |
| w25 | 7 | -0.047142 | -2.085 |
| w26 | 5 | -0.159607 | -7.095 |
| w27 | 5 | -0.000549 | -0.59 |
| w28 | 10 | 0.111355 | 3.846 |
| w29 | 5 | -0.002644 | -0.55 |
| w30 | 14 | 0.132987 | 6.883 |
| w31 | 4 | -0.04155 | -0.898 |
| w32 | 4 | 0.082666 | 3.123 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 5 | -0.110733 | -1.905 |
| w17 | 6 | 0.090149 | 4.382 |
| w18 | 6 | 0.060661 | 11.994 |
| w19 | 0 | 0.094629 | 0.0 |
| w20 | 7 | 0.068471 | 2.087 |
| w21 | 4 | 0.113138 | -0.04 |
| w22 | 2 | 0.065503 | 0.307 |
| w23 | 6 | -0.045466 | -4.233 |
| w24 | 5 | -0.199851 | -8.623 |
| w25 | 7 | -0.133049 | -8.555 |
| w26 | 4 | 0.054525 | 0.742 |
| w27 | 5 | -0.101901 | -8.8 |
| w28 | 6 | 0.069925 | 1.127 |
| w29 | 2 | 0.026932 | 0.63 |
| w30 | 5 | 0.15432 | 2.924 |
| w31 | 7 | 0.064192 | 1.995 |
| w32 | 4 | -0.105607 | -5.527 |

