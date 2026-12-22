# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | -0.008449 | -6.348 |
| w20 | 9 | -0.142148 | -23.512 |
| w21 | 9 | 0.182121 | 15.956 |
| w22 | 0 | None | 0.0 |
| w23 | 8 | -0.062025 | 8.457 |
| w24 | 3 | -0.032118 | 4.388 |
| w25 | 9 | 0.223066 | 4.483 |
| w26 | 13 | 0.101397 | 15.833 |
| w27 | 11 | 0.011955 | 31.698 |
| w28 | 16 | 0.005471 | 1.079 |
| w29 | 7 | 0.172844 | 11.138 |
| w30 | 13 | -0.147993 | -6.029 |
| w31 | 15 | 0.128899 | 5.579 |
| w32 | 10 | 0.091324 | 8.545 |

