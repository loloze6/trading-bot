# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 5 | 0.068665 | 5.749 |
| w27 | 2 | -0.046313 | -1.582 |
| w28 | 8 | 0.023297 | -4.482 |
| w29 | 2 | -0.166684 | -2.464 |
| w30 | 5 | 0.022705 | -7.08 |
| w31 | 7 | 0.065957 | -6.263 |
| w32 | 3 | -0.011092 | -7.603 |

- CVXUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 12 | -0.021516 | -1.756 |
| w27 | 1 | -0.05823 | -2.969 |
| w28 | 5 | -0.057225 | -9.052 |
| w29 | 3 | -0.035392 | -0.025 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.059602 | 0.985 |
| w32 | 0 | 0.028058 | 0.0 |

- QNTUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23, w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 9 | 0.063228 | 5.722 |
| w28 | 7 | 0.023068 | 6.226 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.048682 | -4.088 |
| w31 | 5 | -0.015694 | 1.897 |
| w32 | 0 | None | 0.0 |

- MANAUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | -0.084058 | 8.782 |
| w23 | 5 | 0.04094 | -5.279 |
| w24 | 3 | -0.068915 | -1.571 |
| w25 | 11 | 0.11152 | 9.103 |
| w26 | 5 | 0.117974 | 2.861 |
| w27 | 5 | 0.003598 | 10.316 |
| w28 | 10 | 0.071971 | 5.117 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 11 | 0.073142 | -7.856 |
| w32 | 2 | -0.060984 | -11.023 |

