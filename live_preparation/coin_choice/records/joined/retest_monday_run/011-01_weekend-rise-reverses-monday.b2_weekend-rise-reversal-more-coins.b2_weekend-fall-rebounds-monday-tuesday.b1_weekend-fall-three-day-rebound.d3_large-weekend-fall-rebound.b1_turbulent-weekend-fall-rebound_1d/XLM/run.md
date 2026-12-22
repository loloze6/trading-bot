# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 1 | -0.119336 | -3.604 |
| w13 | 12 | 0.156958 | 15.36 |
| w14 | 4 | -0.059331 | 3.403 |
| w15 | 5 | 0.280215 | 73.304 |
| w16 | 7 | -0.064728 | -2.605 |
| w17 | 2 | 0.275017 | 6.445 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.14765 | -4.891 |
| w21 | 6 | 0.02107 | 2.259 |
| w22 | 2 | 0.01249 | 0.073 |
| w23 | 0 | -0.057236 | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 6 | 0.202595 | 0.879 |
| w26 | 5 | 0.055749 | -1.682 |
| w27 | 4 | 0.07144 | 11.487 |
| w28 | 12 | 0.051077 | 2.101 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 5 | -0.058873 | -1.022 |
| w32 | 4 | -0.041825 | -8.778 |

