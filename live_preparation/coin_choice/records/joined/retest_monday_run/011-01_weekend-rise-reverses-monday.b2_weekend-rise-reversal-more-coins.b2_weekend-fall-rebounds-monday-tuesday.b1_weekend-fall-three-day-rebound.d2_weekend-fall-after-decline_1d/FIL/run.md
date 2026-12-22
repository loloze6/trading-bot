# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | -0.003438 | -17.41 |
| w18 | 14 | 0.023763 | -6.826 |
| w19 | 10 | 0.026336 | 4.118 |
| w20 | 4 | 0.027071 | 0.868 |
| w21 | 8 | -0.011584 | -0.143 |
| w22 | 7 | -0.021487 | 5.345 |
| w23 | 7 | 0.062053 | 1.981 |
| w24 | 6 | -0.01045 | 8.604 |
| w25 | 9 | -0.013056 | -10.432 |
| w26 | 11 | 0.147555 | 12.399 |
| w27 | 12 | 0.07988 | 29.822 |
| w28 | 13 | -0.059537 | -10.613 |
| w29 | 8 | 0.19592 | 15.331 |
| w30 | 6 | -0.024603 | -1.71 |
| w31 | 15 | 0.171687 | 13.303 |
| w32 | 13 | 0.110774 | 0.598 |

