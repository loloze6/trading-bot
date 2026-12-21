# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h

- Plan: `../../../../../03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 30 | -0.011447 | 1.002 |
| w22 | 30 | -0.006833 | 13.108 |
| w23 | 23 | -0.011213 | -8.645 |
| w24 | 26 | -0.01166 | -4.538 |
| w25 | 28 | 0.043287 | 1.198 |
| w26 | 24 | 0.010255 | 23.832 |
| w27 | 26 | 0.011625 | 10.574 |
| w28 | 27 | 0.076539 | -3.315 |
| w29 | 25 | 0.000833 | 6.691 |
| w30 | 19 | -0.020531 | 8.64 |
| w31 | 25 | -0.008582 | -4.357 |
| w32 | 27 | 0.016798 | 7.0 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 30 | 0.007111 | -1.373 |
| w21 | 24 | 0.008269 | -6.733 |
| w22 | 28 | -0.004628 | 4.849 |
| w23 | 21 | 0.030674 | 1.989 |
| w24 | 26 | 0.017596 | 6.603 |
| w25 | 23 | 0.054561 | 12.764 |
| w26 | 25 | 0.014125 | 21.966 |
| w27 | 26 | 0.040739 | 28.095 |
| w28 | 27 | 0.092928 | 3.4 |
| w29 | 31 | -0.008576 | -9.627 |
| w30 | 23 | 0.007616 | -3.584 |
| w31 | 25 | -0.014578 | -6.626 |
| w32 | 27 | -0.004439 | -11.087 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 32 | -0.005721 | -8.494 |
| w22 | 26 | 0.018706 | -0.443 |
| w23 | 28 | 0.013649 | -1.43 |
| w24 | 32 | 0.026721 | 3.928 |
| w25 | 31 | 0.037927 | 0.515 |
| w26 | 24 | 0.054985 | -4.159 |
| w27 | 30 | 0.017498 | 5.668 |
| w28 | 32 | 0.033526 | -2.517 |
| w29 | 29 | 0.018248 | -6.747 |
| w30 | 24 | -0.01119 | -5.713 |
| w31 | 28 | -0.010906 | -6.5 |
| w32 | 26 | 0.014429 | -8.047 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 29 | 0.016393 | -4.553 |
| w17 | 24 | 0.018794 | 0.844 |
| w18 | 22 | -0.019063 | -11.928 |
| w19 | 24 | 0.018313 | -0.67 |
| w20 | 22 | -0.013103 | 2.287 |
| w21 | 32 | -0.001117 | -15.868 |
| w22 | 26 | 0.054874 | 4.255 |
| w23 | 27 | -0.018427 | -3.214 |
| w24 | 27 | 0.035019 | 17.112 |
| w25 | 28 | 0.016612 | 20.145 |
| w26 | 25 | 0.002551 | 5.546 |
| w27 | 31 | -0.020875 | -0.997 |
| w28 | 24 | 0.076787 | -1.09 |
| w29 | 26 | -0.009223 | -4.485 |
| w30 | 21 | 0.037591 | -6.295 |
| w31 | 31 | -0.05845 | -9.498 |
| w32 | 31 | 0.015075 | -4.347 |

