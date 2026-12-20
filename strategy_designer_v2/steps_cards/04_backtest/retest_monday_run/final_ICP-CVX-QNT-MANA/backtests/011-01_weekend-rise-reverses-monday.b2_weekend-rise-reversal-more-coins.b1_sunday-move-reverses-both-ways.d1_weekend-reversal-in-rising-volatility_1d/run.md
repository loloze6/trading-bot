# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 5 | 0.018191 | -17.871 |
| w22 | 8 | 0.08212 | 7.477 |
| w23 | 6 | 0.022097 | 3.338 |
| w24 | 17 | 0.077389 | 28.935 |
| w25 | 9 | -0.011353 | -16.158 |
| w26 | 9 | -0.028822 | 8.061 |
| w27 | 14 | -0.076012 | 0.293 |
| w28 | 3 | -0.024638 | 1.745 |
| w29 | 11 | -0.037027 | -5.493 |
| w30 | 9 | 0.038126 | -18.76 |
| w31 | 7 | 0.09705 | 0.044 |
| w32 | 9 | 0.059322 | 3.95 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 9 | -0.055868 | -7.471 |
| w21 | 6 | 0.079219 | -4.806 |
| w22 | 15 | 0.015094 | 4.844 |
| w23 | 12 | -0.055768 | -1.407 |
| w24 | 6 | 0.153402 | 24.345 |
| w25 | 16 | 0.155443 | 10.805 |
| w26 | 7 | 0.044788 | -5.433 |
| w27 | 11 | 0.09031 | 25.268 |
| w28 | 4 | 0.072885 | 3.33 |
| w29 | 11 | -0.179035 | -12.699 |
| w30 | 7 | -0.120522 | -0.112 |
| w31 | 6 | 0.026248 | 6.127 |
| w32 | 9 | 0.037819 | 4.495 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 12 | 0.076422 | 18.605 |
| w22 | 7 | 0.16603 | 6.521 |
| w23 | 6 | -0.045182 | -3.171 |
| w24 | 17 | -0.115653 | -23.904 |
| w25 | 11 | 0.106303 | 21.702 |
| w26 | 11 | -0.064908 | -10.826 |
| w27 | 12 | -0.12673 | -10.31 |
| w28 | 6 | 0.118127 | 6.502 |
| w29 | 10 | 0.132797 | 11.093 |
| w30 | 12 | -0.009128 | -1.193 |
| w31 | 11 | 0.062191 | 3.123 |
| w32 | 5 | 0.06746 | 4.499 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 10 | -0.043971 | 4.077 |
| w17 | 5 | 0.218712 | 9.458 |
| w18 | 7 | -0.001938 | -4.05 |
| w19 | 4 | -0.074543 | -4.662 |
| w20 | 4 | -0.087237 | -3.812 |
| w21 | 7 | -0.03987 | -21.082 |
| w22 | 6 | 0.07982 | 7.241 |
| w23 | 9 | 0.036201 | 0.679 |
| w24 | 11 | 0.033147 | 18.016 |
| w25 | 16 | 0.117583 | 3.282 |
| w26 | 11 | 0.139976 | 12.08 |
| w27 | 12 | 0.085795 | 5.848 |
| w28 | 8 | 0.039084 | -5.011 |
| w29 | 5 | 0.006831 | 1.888 |
| w30 | 8 | -0.173103 | -4.656 |
| w31 | 14 | 0.084095 | -6.285 |
| w32 | 7 | -0.057745 | -5.367 |

