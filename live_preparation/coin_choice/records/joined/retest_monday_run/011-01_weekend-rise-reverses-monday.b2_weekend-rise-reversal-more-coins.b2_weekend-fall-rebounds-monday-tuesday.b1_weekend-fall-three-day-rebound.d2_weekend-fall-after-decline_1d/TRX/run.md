# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | -0.026898 | -3.189 |
| w16 | 4 | 0.094009 | 14.219 |
| w17 | 4 | 0.289643 | 12.749 |
| w18 | 5 | -0.018471 | 6.036 |
| w19 | 8 | 0.126111 | 9.158 |
| w20 | 1 | 0.013872 | 2.166 |
| w21 | 7 | 0.035158 | -0.793 |
| w22 | 2 | 0.030127 | 0.692 |
| w23 | 6 | 0.006453 | -1.945 |
| w24 | 0 | 0.007454 | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | -0.052537 | 3.115 |
| w27 | 1 | -0.023735 | -0.205 |
| w28 | 10 | 0.06525 | 8.019 |
| w29 | 1 | 0.174007 | 7.09 |
| w30 | 3 | 0.106145 | 0.263 |
| w31 | 4 | 0.038177 | -3.242 |
| w32 | 0 | None | 0.0 |

