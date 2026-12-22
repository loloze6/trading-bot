# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 2 | -0.02211 | 1.646 |
| w19 | 2 | 0.061942 | -0.568 |
| w20 | 1 | -0.002655 | -4.18 |
| w21 | 8 | 0.104516 | 2.384 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.038348 | -3.613 |
| w25 | 11 | 0.120368 | 7.041 |
| w26 | 5 | 0.03642 | -9.355 |
| w27 | 10 | 0.119801 | 8.925 |
| w28 | 9 | -0.034985 | 0.436 |
| w29 | 0 | None | 0.0 |
| w30 | 1 | -0.033304 | -0.265 |
| w31 | 5 | -0.093054 | -5.327 |
| w32 | 3 | 0.075053 | -5.601 |

