# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.319911 | 21.303 |
| w18 | 12 | 0.044573 | -6.695 |
| w19 | 6 | -0.102274 | -2.141 |
| w20 | 10 | 0.054222 | -1.447 |
| w21 | 7 | -0.062305 | -17.756 |
| w22 | 11 | 0.052519 | 19.549 |
| w23 | 8 | 0.112911 | 4.837 |
| w24 | 10 | -0.134455 | 0.696 |
| w25 | 5 | 0.028412 | 0.82 |
| w26 | 11 | 0.089992 | 8.887 |
| w27 | 18 | 0.110218 | 0.987 |
| w28 | 10 | -0.038624 | -7.536 |
| w29 | 9 | 0.013611 | 4.194 |
| w30 | 7 | -0.043475 | 1.413 |
| w31 | 12 | 0.070047 | 0.864 |
| w32 | 12 | 0.02073 | -5.784 |

