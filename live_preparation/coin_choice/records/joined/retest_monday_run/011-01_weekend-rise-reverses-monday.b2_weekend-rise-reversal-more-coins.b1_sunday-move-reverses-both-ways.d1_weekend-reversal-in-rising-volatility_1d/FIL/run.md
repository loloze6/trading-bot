# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.163614 | 1.531 |
| w18 | 10 | 0.117431 | 13.228 |
| w19 | 10 | -0.101535 | -10.0 |
| w20 | 9 | 0.132569 | 8.031 |
| w21 | 8 | -0.046557 | -17.427 |
| w22 | 9 | 0.046801 | 10.14 |
| w23 | 7 | 0.124934 | 5.372 |
| w24 | 12 | 0.022788 | 12.353 |
| w25 | 12 | 0.111497 | 13.504 |
| w26 | 9 | 0.20948 | 12.376 |
| w27 | 13 | 0.104134 | 7.816 |
| w28 | 4 | -0.043071 | -5.586 |
| w29 | 7 | -0.09534 | 0.531 |
| w30 | 10 | -0.055687 | -2.547 |
| w31 | 15 | -0.061918 | -13.683 |
| w32 | 16 | 0.051166 | 3.253 |

