# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 11 | -0.168257 | -17.291 |
| w8 | 10 | 0.041402 | -6.104 |
| w9 | 4 | -0.192749 | -18.345 |
| w10 | 10 | -0.078739 | 3.17 |
| w11 | 5 | 0.028121 | -4.801 |
| w12 | 10 | 0.138254 | 11.844 |
| w13 | 6 | 0.095805 | 4.599 |
| w14 | 7 | 0.247556 | 10.423 |
| w15 | 5 | -0.050393 | -5.996 |
| w16 | 9 | 0.077277 | 17.718 |
| w17 | 2 | 0.379982 | 12.657 |
| w18 | 7 | -0.112194 | -7.75 |
| w19 | 12 | 0.06456 | 13.839 |
| w20 | 8 | -0.202534 | -34.624 |
| w21 | 13 | 0.093381 | 5.73 |
| w22 | 6 | 0.056632 | 12.404 |
| w23 | 8 | 0.006505 | -0.266 |
| w24 | 3 | 0.058047 | 25.416 |
| w25 | 9 | 0.007932 | -5.624 |
| w26 | 10 | 0.05116 | 3.293 |
| w27 | 11 | 0.151574 | 43.494 |
| w28 | 14 | 0.024184 | -11.375 |
| w29 | 3 | -0.008154 | -0.63 |
| w30 | 3 | -0.02237 | -4.073 |
| w31 | 13 | 0.135047 | 25.802 |
| w32 | 10 | -0.051669 | -38.8 |

