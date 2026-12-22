# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 12 | 0.126298 | 18.857 |
| w15 | 9 | 0.099144 | 13.526 |
| w16 | 11 | -0.169849 | -15.826 |
| w17 | 8 | 0.235995 | 12.397 |
| w18 | 13 | -0.040644 | 7.521 |
| w19 | 5 | 0.056065 | 0.044 |
| w20 | 7 | -0.121593 | -15.949 |
| w21 | 6 | 0.081904 | 15.097 |
| w22 | 13 | 0.099472 | 14.516 |
| w23 | 12 | 0.133492 | 14.211 |
| w24 | 16 | 0.046332 | 24.36 |
| w25 | 10 | 0.17354 | 16.332 |
| w26 | 12 | 0.061245 | 5.283 |
| w27 | 16 | -0.00699 | 5.879 |
| w28 | 7 | 0.001173 | -6.841 |
| w29 | 5 | -0.011654 | 2.513 |
| w30 | 8 | -0.113469 | -2.107 |
| w31 | 12 | 0.084808 | -3.344 |
| w32 | 10 | 0.019091 | -1.098 |

