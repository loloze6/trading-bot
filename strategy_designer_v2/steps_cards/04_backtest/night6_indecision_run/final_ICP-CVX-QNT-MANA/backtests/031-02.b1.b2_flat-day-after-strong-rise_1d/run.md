# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | -0.190744 | -16.024 |
| w22 | 8 | 0.059814 | 3.295 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.026999 | 35.131 |
| w25 | 2 | -0.032145 | -0.458 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.021253 | 15.069 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.025088 | -2.368 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.113768 | 1.464 |
| w32 | 0 | None | 0.0 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | -0.136148 | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.094214 | -1.934 |
| w24 | 6 | -0.087638 | 9.46 |
| w25 | 4 | 0.011695 | 1.729 |
| w26 | 2 | 0.049783 | -1.506 |
| w27 | 5 | -0.062738 | 23.474 |
| w28 | 4 | -0.025464 | 21.647 |
| w29 | 3 | 0.077433 | -7.774 |
| w30 | 4 | -0.030079 | -9.263 |
| w31 | 2 | 0.083896 | -8.977 |
| w32 | 3 | 0.001532 | -3.858 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 1 | -0.068572 | -0.729 |
| w22 | 8 | 0.088286 | 11.713 |
| w23 | 1 | -0.010778 | -1.287 |
| w24 | 4 | -0.01229 | -18.854 |
| w25 | 8 | -0.093572 | 8.6 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.040474 | 13.951 |
| w28 | 3 | -0.004698 | -4.356 |
| w29 | 6 | 0.110837 | 8.494 |
| w30 | 2 | -0.065319 | -0.087 |
| w31 | 2 | 0.17212 | -6.897 |
| w32 | 5 | 0.056462 | -18.811 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 3 | -0.088986 | 5.455 |
| w17 | 2 | -0.010754 | 2.665 |
| w18 | 9 | -0.042435 | 39.043 |
| w19 | 2 | -0.046986 | -2.168 |
| w20 | 2 | 0.059616 | 4.185 |
| w21 | 3 | -0.062582 | -24.731 |
| w22 | 2 | -0.039766 | -2.381 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.154836 | 10.091 |
| w25 | 2 | 0.287489 | 29.857 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.108899 | 24.322 |
| w28 | 0 | None | 0.0 |
| w29 | 6 | 0.013235 | -8.511 |
| w30 | 0 | 0.097331 | 0.0 |
| w31 | 2 | 0.291925 | -0.151 |
| w32 | 2 | -0.035828 | -0.127 |

