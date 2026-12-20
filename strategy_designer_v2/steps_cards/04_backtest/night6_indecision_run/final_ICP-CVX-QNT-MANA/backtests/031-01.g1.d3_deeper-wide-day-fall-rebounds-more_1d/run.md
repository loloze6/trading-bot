# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ICP, CVX, QNT, MANA as ICPUSD, CVXUSD, QNTUSD, MANAUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ICPUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.21845 | 17.311 |
| w22 | 4 | -0.019112 | -1.228 |
| w23 | 1 | -0.003597 | -0.656 |
| w24 | 5 | 0.041924 | 10.089 |
| w25 | 2 | -0.014756 | -0.593 |
| w26 | 1 | 0.090944 | 3.82 |
| w27 | 3 | -0.076041 | -5.46 |
| w28 | 5 | -0.015498 | -5.15 |
| w29 | 5 | -0.016802 | -3.123 |
| w30 | 3 | 0.009053 | -0.343 |
| w31 | 4 | -0.013503 | -0.339 |
| w32 | 6 | -0.176258 | -10.822 |

- CVXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 2 | -0.146439 | -8.513 |
| w21 | 5 | 0.001973 | -6.085 |
| w22 | 6 | -0.038572 | -2.703 |
| w23 | 7 | 0.103024 | 3.899 |
| w24 | 5 | -0.017393 | -2.601 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.067565 | -2.505 |
| w27 | 1 | -0.039688 | -2.089 |
| w28 | 5 | 0.103547 | 6.837 |
| w29 | 2 | -0.024557 | -2.1 |
| w30 | 2 | -0.022513 | -1.557 |
| w31 | 1 | 0.051227 | 1.81 |
| w32 | 5 | 0.228408 | 16.772 |

- QNTUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 3 | 0.095873 | 4.35 |
| w22 | 4 | 0.018117 | -0.756 |
| w23 | 3 | -0.124638 | -6.135 |
| w24 | 2 | 0.00142 | -0.432 |
| w25 | 2 | 0.169789 | 3.188 |
| w26 | 3 | -0.023732 | -3.59 |
| w27 | 6 | 0.025918 | 2.85 |
| w28 | 4 | 0.123538 | 6.5 |
| w29 | 6 | -0.024752 | -3.014 |
| w30 | 6 | 0.290279 | 24.142 |
| w31 | 4 | 0.273441 | 18.218 |
| w32 | 3 | 0.13154 | 6.879 |

- MANAUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 1 | -0.065262 | -1.406 |
| w17 | 5 | 0.077417 | 7.46 |
| w18 | 2 | -0.031234 | -6.14 |
| w19 | 5 | 0.04947 | 2.706 |
| w20 | 4 | -0.010054 | -2.345 |
| w21 | 9 | 0.320326 | 27.836 |
| w22 | 4 | 0.019636 | 1.877 |
| w23 | 2 | 0.019815 | -0.503 |
| w24 | 1 | -0.016956 | -0.552 |
| w25 | 2 | -0.32847 | -14.788 |
| w26 | 3 | -0.019173 | -4.651 |
| w27 | 4 | -0.073634 | -7.901 |
| w28 | 8 | -0.014223 | -4.524 |
| w29 | 5 | 0.008627 | -0.815 |
| w30 | 1 | 0.074187 | 1.752 |
| w31 | 4 | -0.007129 | -1.903 |
| w32 | 5 | -0.021625 | -4.538 |

