# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | 0.029743 | 8.217 |
| w14 | 2 | 0.091432 | 10.757 |
| w15 | 4 | -0.126853 | -25.867 |
| w16 | 5 | 0.068998 | 20.249 |
| w17 | 2 | 0.333226 | 28.014 |
| w18 | 4 | 0.020667 | 19.065 |
| w19 | 10 | 0.033792 | 11.545 |
| w20 | 7 | -0.135492 | -24.909 |
| w21 | 10 | 0.09782 | 35.135 |
| w22 | 4 | -0.060142 | 3.96 |
| w23 | 11 | -0.006283 | 4.752 |
| w24 | 5 | 0.050466 | 9.012 |
| w25 | 5 | 0.124445 | 5.428 |
| w26 | 9 | 0.034438 | 1.23 |
| w27 | 9 | 0.016234 | 23.862 |
| w28 | 16 | -0.026372 | 12.166 |
| w29 | 3 | 0.199926 | 18.211 |
| w30 | 4 | -0.041026 | -0.911 |
| w31 | 10 | 0.212732 | 4.357 |
| w32 | 9 | 0.033616 | -9.212 |

