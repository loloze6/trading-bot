# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 29 | 4.1e-05 | 3.952 |
| w22 | 33 | -0.196634 | -28.329 |
| w23 | 24 | 0.10853 | 49.761 |
| w24 | 35 | 0.138938 | 20.446 |
| w25 | 32 | 0.193912 | 11.783 |
| w26 | 24 | 0.191801 | 5.921 |
| w27 | 35 | 0.106865 | 27.911 |
| w28 | 28 | 0.138047 | -8.333 |
| w29 | 38 | 0.051929 | 4.451 |
| w30 | 26 | 0.095193 | -42.288 |
| w31 | 21 | 0.143775 | 17.007 |
| w32 | 27 | 0.10174 | 1.781 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 27 | -0.002757 | -2.083 |
| w21 | 28 | -0.009197 | 22.551 |
| w22 | 37 | -0.267026 | -55.205 |
| w23 | 26 | 0.021143 | 37.583 |
| w24 | 38 | 0.002473 | -41.83 |
| w25 | 31 | -0.086422 | -46.738 |
| w26 | 29 | -0.230271 | -43.571 |
| w27 | 32 | -0.01726 | -4.88 |
| w28 | 35 | 0.032582 | -14.783 |
| w29 | 26 | 0.001434 | 11.595 |
| w30 | 27 | 0.074874 | 7.279 |
| w31 | 32 | 0.058302 | -20.06 |
| w32 | 32 | 0.070004 | -41.521 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 30 | 0.023472 | 26.55 |
| w22 | 33 | -0.020655 | -39.744 |
| w23 | 19 | -0.074582 | -17.26 |
| w24 | 32 | -0.097981 | -26.001 |
| w25 | 28 | 0.097426 | 9.816 |
| w26 | 21 | 0.012667 | 11.305 |
| w27 | 28 | 0.178089 | 44.542 |
| w28 | 27 | 0.080046 | -12.275 |
| w29 | 40 | 0.035176 | -29.161 |
| w30 | 26 | 0.208062 | -4.76 |
| w31 | 33 | -0.187008 | -44.655 |
| w32 | 26 | -0.042888 | -11.356 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 34 | 0.143264 | 94.923 |
| w17 | 28 | -0.172098 | -19.198 |
| w18 | 21 | 0.24931 | 135.95 |
| w19 | 30 | 0.012163 | 16.035 |
| w20 | 28 | -0.005861 | 10.94 |
| w21 | 26 | -0.02728 | 75.904 |
| w22 | 29 | -0.305488 | -56.203 |
| w23 | 26 | 0.092535 | 43.968 |
| w24 | 34 | -0.08872 | -41.185 |
| w25 | 30 | 0.118545 | 13.89 |
| w26 | 33 | 0.044398 | 36.585 |
| w27 | 32 | 0.175847 | 41.999 |
| w28 | 30 | 0.021808 | -2.723 |
| w29 | 33 | 0.020338 | -2.876 |
| w30 | 26 | -0.01347 | 27.415 |
| w31 | 35 | -0.000535 | -6.754 |
| w32 | 25 | -0.033241 | -4.174 |

