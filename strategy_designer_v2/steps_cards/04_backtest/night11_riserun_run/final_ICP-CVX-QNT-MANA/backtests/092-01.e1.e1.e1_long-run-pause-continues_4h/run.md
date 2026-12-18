# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | 0.01892 | 0.527 |
| w22 | 18 | 0.039963 | 28.993 |
| w23 | 5 | 0.027588 | 3.27 |
| w24 | 24 | 0.088749 | 45.396 |
| w25 | 18 | 0.036516 | -8.54 |
| w26 | 19 | -0.023304 | -22.983 |
| w27 | 11 | -0.016183 | 2.975 |
| w28 | 17 | -0.001672 | 6.047 |
| w29 | 27 | -0.012748 | -9.179 |
| w30 | 7 | -0.061793 | 59.256 |
| w31 | 9 | -0.016702 | -6.295 |
| w32 | 17 | 0.03455 | 31.293 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 14 | 0.007673 | 25.005 |
| w21 | 10 | 0.012464 | 3.191 |
| w22 | 16 | -0.001236 | -2.344 |
| w23 | 16 | 0.025201 | -30.054 |
| w24 | 24 | -0.038524 | 6.208 |
| w25 | 23 | -0.017403 | -19.071 |
| w26 | 11 | -0.000424 | -8.368 |
| w27 | 22 | -0.077523 | 36.975 |
| w28 | 14 | -0.046771 | -15.93 |
| w29 | 13 | -0.090215 | 22.197 |
| w30 | 9 | -0.012758 | -2.831 |
| w31 | 14 | -0.004684 | 17.561 |
| w32 | 20 | 0.090111 | 25.224 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 19 | 0.003575 | -3.205 |
| w22 | 20 | -0.034537 | -15.158 |
| w23 | 11 | 0.12347 | 9.682 |
| w24 | 14 | -0.023066 | 40.809 |
| w25 | 7 | 0.042436 | 2.012 |
| w26 | 13 | 0.032792 | -13.907 |
| w27 | 10 | -0.056086 | -14.106 |
| w28 | 11 | 0.004646 | -10.307 |
| w29 | 19 | 0.068267 | 1.551 |
| w30 | 9 | 0.039219 | -10.583 |
| w31 | 14 | -0.010925 | 3.017 |
| w32 | 8 | -0.020683 | -0.007 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 11 | 0.09748 | 49.165 |
| w17 | 13 | 0.048673 | 5.078 |
| w18 | 16 | 0.071407 | 100.164 |
| w19 | 8 | 0.011586 | 10.086 |
| w20 | 23 | 0.001578 | 0.498 |
| w21 | 12 | 0.039889 | -27.24 |
| w22 | 17 | 0.034016 | 19.139 |
| w23 | 13 | 0.018245 | -19.768 |
| w24 | 22 | 0.010537 | 33.448 |
| w25 | 20 | 0.004043 | -1.398 |
| w26 | 20 | -0.038128 | -9.136 |
| w27 | 21 | -0.007277 | 31.38 |
| w28 | 14 | 0.022544 | -7.124 |
| w29 | 23 | 0.039371 | 1.798 |
| w30 | 5 | -0.045643 | -5.716 |
| w31 | 16 | -0.00299 | -4.165 |
| w32 | 9 | -0.008759 | -1.438 |

