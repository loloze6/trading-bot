# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 9 | -0.139776 | -6.925 |
| w20 | 8 | -0.006579 | -6.736 |
| w21 | 7 | 0.157545 | 15.015 |
| w22 | 11 | -0.011832 | 5.875 |
| w23 | 3 | 0.031423 | 10.446 |
| w24 | 16 | 0.00192 | -9.681 |
| w25 | 13 | 0.275375 | 15.12 |
| w26 | 12 | 0.152017 | 9.484 |
| w27 | 9 | 0.04103 | 6.026 |
| w28 | 12 | 0.01544 | -2.165 |
| w29 | 10 | 0.112558 | 8.941 |
| w30 | 12 | -0.049084 | 4.722 |
| w31 | 8 | -0.016131 | -11.7 |
| w32 | 13 | 0.02964 | -2.22 |

