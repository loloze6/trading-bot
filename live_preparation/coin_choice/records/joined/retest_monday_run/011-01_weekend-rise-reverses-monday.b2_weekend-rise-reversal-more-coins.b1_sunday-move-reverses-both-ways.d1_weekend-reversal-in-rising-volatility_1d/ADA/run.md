# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 9 | 0.238437 | 12.868 |
| w11 | 9 | 0.072565 | 13.626 |
| w12 | 9 | 0.149782 | 4.236 |
| w13 | 16 | 0.106073 | 11.646 |
| w14 | 8 | 0.162123 | 6.777 |
| w15 | 16 | -0.076403 | -12.665 |
| w16 | 9 | -0.083566 | -14.997 |
| w17 | 8 | 0.09604 | 6.824 |
| w18 | 9 | -0.037173 | -2.2 |
| w19 | 7 | -0.214673 | -2.023 |
| w20 | 9 | -0.075815 | -7.603 |
| w21 | 11 | 0.021613 | -7.403 |
| w22 | 11 | 0.031143 | 6.124 |
| w23 | 8 | 0.08508 | 3.649 |
| w24 | 14 | 0.034256 | 1.035 |
| w25 | 10 | 0.131231 | 11.286 |
| w26 | 10 | 0.202219 | 12.728 |
| w27 | 12 | -0.114992 | -0.164 |
| w28 | 4 | 0.133011 | 6.321 |
| w29 | 13 | 0.01306 | 7.028 |
| w30 | 10 | -0.088857 | 0.387 |
| w31 | 10 | -0.023661 | -8.466 |
| w32 | 9 | 0.011992 | 2.47 |

