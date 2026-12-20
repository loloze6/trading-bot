# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 11 | -0.146104 | -19.879 |
| w22 | 12 | -0.069585 | -5.309 |
| w23 | 15 | -0.080095 | -14.01 |
| w24 | 18 | 0.09869 | 19.696 |
| w25 | 9 | 0.20688 | 10.582 |
| w26 | 5 | -0.02766 | -4.584 |
| w27 | 7 | 0.03812 | 2.839 |
| w28 | 7 | -0.011545 | -0.897 |
| w29 | 14 | 0.117731 | 9.468 |
| w30 | 12 | 0.264809 | 37.687 |
| w31 | 9 | 0.015276 | 1.236 |
| w32 | 17 | 0.09099 | 5.529 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 13 | -0.127741 | -17.279 |
| w21 | 11 | -0.051514 | -10.947 |
| w22 | 13 | 0.108513 | 11.212 |
| w23 | 7 | 0.014747 | -2.317 |
| w24 | 13 | 0.072184 | 5.205 |
| w25 | 11 | -0.007842 | -2.867 |
| w26 | 12 | -0.015287 | -1.253 |
| w27 | 16 | -0.100741 | -9.616 |
| w28 | 8 | 0.062213 | 2.14 |
| w29 | 10 | 0.039134 | 3.434 |
| w30 | 6 | 0.137736 | 7.317 |
| w31 | 5 | 0.025904 | 1.373 |
| w32 | 9 | -0.11508 | -10.664 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 15 | -0.045634 | -5.865 |
| w22 | 11 | 0.019188 | -0.213 |
| w23 | 15 | 0.097483 | 4.715 |
| w24 | 10 | 0.084082 | 11.545 |
| w25 | 8 | 0.010357 | -2.093 |
| w26 | 10 | -0.138141 | -13.664 |
| w27 | 11 | 0.050888 | 4.921 |
| w28 | 16 | 0.041764 | 0.1 |
| w29 | 7 | -0.000795 | -0.995 |
| w30 | 17 | 0.111488 | 8.455 |
| w31 | 9 | -0.09708 | -7.355 |
| w32 | 9 | -0.003419 | -3.576 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 13 | -0.106667 | -4.227 |
| w17 | 10 | 0.145053 | 10.089 |
| w18 | 9 | 0.161384 | 35.333 |
| w19 | 2 | 0.081967 | 1.52 |
| w20 | 10 | 0.158842 | 5.878 |
| w21 | 7 | -0.010609 | -10.362 |
| w22 | 7 | 0.153262 | 9.657 |
| w23 | 7 | -0.118424 | -12.599 |
| w24 | 12 | -0.161678 | -10.382 |
| w25 | 12 | 0.022873 | 1.27 |
| w26 | 6 | 0.104899 | 4.194 |
| w27 | 10 | -0.057054 | -8.672 |
| w28 | 8 | 0.06057 | 0.653 |
| w29 | 5 | 0.056904 | 2.56 |
| w30 | 9 | 0.15894 | 5.721 |
| w31 | 11 | 0.015572 | -2.458 |
| w32 | 6 | -0.146265 | -12.966 |

