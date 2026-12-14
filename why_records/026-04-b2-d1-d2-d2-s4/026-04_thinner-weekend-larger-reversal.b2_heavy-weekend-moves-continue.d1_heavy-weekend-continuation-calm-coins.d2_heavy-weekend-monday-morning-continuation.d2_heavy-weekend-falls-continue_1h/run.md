# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV, AAVE, INJ, LDO, ONDO as CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 4 | -0.011926 | 1.466 |
| w17 | 4 | 0.005082 | -2.96 |
| w18 | 5 | -0.004722 | 1.767 |
| w19 | 3 | 0.024568 | 3.336 |
| w20 | 3 | 0.035326 | 12.234 |
| w21 | 12 | -0.010038 | -2.198 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.058918 | -1.815 |
| w24 | 1 | 0.009998 | 2.498 |
| w25 | 2 | 0.036141 | -0.585 |
| w26 | 1 | 0.057042 | 9.811 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.073601 | -1.643 |
| w29 | 2 | -0.00413 | 0.56 |
| w30 | 2 | 0.018634 | 0.156 |
| w31 | 5 | 0.002364 | -1.878 |
| w32 | 1 | 0.00626 | 0.111 |

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 3 | 0.052202 | 6.368 |
| w19 | 3 | 0.024531 | 4.18 |
| w20 | 1 | 0.055596 | 8.719 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.021479 | -2.449 |
| w24 | 2 | 0.008896 | 2.152 |
| w25 | 2 | 0.036075 | -0.905 |
| w26 | 1 | 0.098154 | 13.139 |
| w27 | 2 | -0.006352 | -0.505 |
| w28 | 3 | 0.068559 | -2.367 |
| w29 | 2 | -0.004213 | -0.465 |
| w30 | 2 | -0.002238 | 1.733 |
| w31 | 7 | -0.01758 | -2.516 |
| w32 | 0 | None | 0.0 |

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.025987 | 7.413 |
| w20 | 9 | 0.029717 | 6.14 |
| w21 | 2 | None | -0.079 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.025965 | -2.158 |
| w24 | 2 | 0.006729 | 0.413 |
| w25 | 2 | 0.031464 | -1.066 |
| w26 | 1 | 0.046081 | 5.676 |
| w27 | 2 | 0.014261 | -0.274 |
| w28 | 6 | 0.044166 | -8.035 |
| w29 | 0 | 0.006065 | 0.0 |
| w30 | 2 | -0.019899 | -0.562 |
| w31 | 6 | -0.03879 | -3.013 |
| w32 | 2 | -0.017873 | -0.552 |

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.036194 | -0.313 |
| w22 | 5 | 0.014145 | 0.048 |
| w23 | 2 | -5.1e-05 | -0.01 |
| w24 | 0 | -0.035894 | 0.0 |
| w25 | 2 | 0.031503 | 0.816 |
| w26 | 3 | 0.058379 | 13.217 |
| w27 | 2 | 0.014626 | -0.957 |
| w28 | 3 | 0.063156 | -2.824 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | -0.001678 | 2.405 |
| w31 | 4 | -0.037643 | -2.825 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 5 | 0.020438 | 2.917 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.013886 | 2.433 |
| w30 | 2 | -0.021351 | -0.312 |
| w31 | 3 | 0.047077 | 3.013 |
| w32 | 3 | 0.020023 | -0.499 |

