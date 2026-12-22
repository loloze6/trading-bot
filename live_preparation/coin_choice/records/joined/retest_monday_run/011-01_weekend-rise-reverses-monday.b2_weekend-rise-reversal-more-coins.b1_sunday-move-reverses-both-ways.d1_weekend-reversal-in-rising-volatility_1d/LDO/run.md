# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | 0.028463 | 0.481 |
| w22 | 8 | 0.150281 | 11.363 |
| w23 | 11 | -0.105537 | -8.328 |
| w24 | 11 | 0.06455 | 15.031 |
| w25 | 17 | -0.025728 | 21.609 |
| w26 | 9 | 0.047009 | 1.199 |
| w27 | 9 | -0.016853 | -3.843 |
| w28 | 4 | -0.069366 | -4.14 |
| w29 | 11 | -0.067374 | -0.225 |
| w30 | 7 | -0.145451 | -2.053 |
| w31 | 11 | 0.205898 | 25.418 |
| w32 | 12 | 0.180103 | 14.883 |

