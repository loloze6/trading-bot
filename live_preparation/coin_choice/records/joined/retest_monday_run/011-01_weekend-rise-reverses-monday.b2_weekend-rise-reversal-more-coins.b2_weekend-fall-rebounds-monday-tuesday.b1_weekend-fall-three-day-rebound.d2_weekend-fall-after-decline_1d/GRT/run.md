# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | 0.172133 | 2.651 |
| w18 | 7 | -0.132233 | -12.397 |
| w19 | 11 | 0.043352 | 9.2 |
| w20 | 9 | -0.010267 | -2.242 |
| w21 | 6 | 0.001904 | 7.61 |
| w22 | 5 | 0.008163 | -3.774 |
| w23 | 13 | 0.073556 | 7.589 |
| w24 | 7 | -0.069123 | 12.158 |
| w25 | 10 | 0.070406 | -4.719 |
| w26 | 10 | 0.001256 | 1.273 |
| w27 | 8 | -0.068715 | 12.463 |
| w28 | 15 | 0.035173 | 8.212 |
| w29 | 8 | 0.243121 | 9.578 |
| w30 | 10 | -0.016821 | -6.96 |
| w31 | 19 | 0.159968 | 12.579 |
| w32 | 13 | -0.019514 | -20.003 |

