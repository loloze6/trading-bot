# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL, GRT, TAO, DOGE, PEPE as FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 1 | 0.052354 | 3.584 |
| w19 | 1 | 0.018606 | 4.161 |
| w20 | 3 | 0.002512 | 3.104 |
| w21 | 6 | -0.009315 | -1.611 |
| w22 | 1 | 0.000952 | 0.13 |
| w23 | 2 | 0.021054 | 0.292 |
| w24 | 4 | 0.017199 | 3.249 |
| w25 | 4 | 0.010016 | -1.14 |
| w26 | 1 | 0.090202 | 11.494 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.033478 | -3.435 |
| w29 | 0 | None | 0.0 |
| w30 | 2 | 0.006343 | -0.446 |
| w31 | 2 | -0.014636 | -3.134 |
| w32 | 5 | -0.00479 | -0.378 |

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.031517 | -1.955 |
| w18 | 4 | 0.056875 | 3.246 |
| w19 | 1 | 0.025889 | 2.357 |
| w20 | 3 | 0.049496 | 4.074 |
| w21 | 8 | -0.01552 | -0.678 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.006208 | -0.106 |
| w24 | 4 | 0.021864 | -5.202 |
| w25 | 2 | 0.025637 | -3.549 |
| w26 | 1 | 0.090884 | 13.25 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | 0.059073 | -3.138 |
| w29 | 2 | -0.013162 | -0.981 |
| w30 | 2 | 0.015887 | -0.067 |
| w31 | 11 | -0.014539 | -3.171 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 6 | -0.007748 | -2.344 |
| w29 | 4 | 0.000678 | 0.671 |
| w30 | 2 | 0.007564 | -1.149 |
| w31 | 2 | -0.034008 | -2.248 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 2 | -0.014549 | 0.701 |
| w16 | 0 | 0.002415 | 0.0 |
| w17 | 2 | 0.01909 | 3.119 |
| w18 | 2 | 0.040974 | 4.415 |
| w19 | 2 | -0.019393 | 0.194 |
| w20 | 3 | 0.051611 | 9.343 |
| w21 | 2 | 0.007023 | 0.902 |
| w22 | 2 | -0.013296 | -0.044 |
| w23 | 1 | 0.003041 | 0.432 |
| w24 | 2 | 0.014899 | 1.852 |
| w25 | 2 | 0.022254 | -0.054 |
| w26 | 3 | 0.092987 | 8.2 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.09242 | -1.295 |
| w29 | 4 | 0.011698 | 0.984 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.024225 | -0.819 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.022998 | -0.667 |
| w26 | 1 | 0.055592 | 13.721 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.130189 | 1.928 |
| w29 | 1 | None | -0.046 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | -0.032724 | -2.249 |
| w32 | 2 | -0.00227 | -0.142 |

