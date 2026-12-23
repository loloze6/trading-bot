# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 14 | 0.236244 | 27.883 |
| w20 | 7 | -0.112246 | -20.291 |
| w21 | 8 | 0.08571 | 13.118 |
| w22 | 0 | -0.067679 | 0.0 |
| w23 | 6 | -0.025539 | 2.976 |
| w24 | 4 | -0.036751 | 6.772 |
| w25 | 6 | -0.030512 | -3.389 |
| w26 | 9 | 0.070885 | 22.474 |
| w27 | 9 | 0.020698 | 6.846 |
| w28 | 9 | -0.18541 | -15.004 |
| w29 | 1 | 0.225313 | 11.1 |
| w30 | 5 | -0.139638 | 1.815 |
| w31 | 10 | 0.149247 | -3.293 |
| w32 | 5 | -0.056756 | -18.936 |

