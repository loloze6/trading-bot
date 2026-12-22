# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 3 | -0.020415 | 8.519 |
| w17 | 4 | 0.303014 | 17.817 |
| w18 | 6 | -0.07677 | 4.333 |
| w19 | 13 | 0.116923 | 2.378 |
| w20 | 9 | -0.110725 | -22.753 |
| w21 | 11 | 0.087062 | 2.531 |
| w22 | 5 | -0.033748 | 3.914 |
| w23 | 9 | 0.036013 | -8.859 |
| w24 | 6 | -0.072033 | -8.344 |
| w25 | 8 | -0.004883 | -6.284 |
| w26 | 10 | -0.080983 | -3.639 |
| w27 | 9 | 0.068496 | 19.309 |
| w28 | 16 | -0.060565 | -13.633 |
| w29 | 8 | 0.103274 | 10.584 |
| w30 | 10 | -0.082934 | -2.985 |
| w31 | 14 | 0.047635 | 1.06 |
| w32 | 13 | 0.001503 | -11.602 |

