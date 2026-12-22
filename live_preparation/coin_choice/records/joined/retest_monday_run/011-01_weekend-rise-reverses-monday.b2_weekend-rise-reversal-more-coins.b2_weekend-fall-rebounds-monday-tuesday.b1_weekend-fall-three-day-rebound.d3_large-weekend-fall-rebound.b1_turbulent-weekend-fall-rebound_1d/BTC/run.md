# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.062057 | -0.273 |
| w2 | 4 | 0.114871 | 5.988 |
| w3 | 1 | 0.03638 | 3.268 |
| w4 | 4 | 7.4e-05 | 1.162 |
| w5 | 12 | 0.155175 | 22.404 |
| w6 | 6 | 0.150116 | 31.121 |
| w7 | 8 | -0.138346 | -6.055 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.017145 | 0.0 |
| w10 | 2 | 0.13069 | 1.275 |
| w11 | 8 | 0.141615 | 28.692 |
| w12 | 0 | 0.071408 | 0.0 |
| w13 | 6 | 0.181771 | 15.335 |
| w14 | 4 | -0.002447 | 9.601 |
| w15 | 4 | -0.112481 | 0.068 |
| w16 | 7 | -0.132825 | 10.623 |
| w17 | 4 | 0.227769 | 12.009 |
| w18 | 0 | 0.133741 | 0.0 |
| w19 | 6 | -0.050145 | 1.855 |
| w20 | 1 | -0.025359 | -1.292 |
| w21 | 4 | 0.008306 | -2.158 |
| w22 | 0 | -0.061158 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.107335 | 10.994 |
| w25 | 1 | 0.048316 | 3.637 |
| w26 | 5 | 0.081011 | 1.678 |
| w27 | 1 | 0.101937 | 1.447 |
| w28 | 6 | -0.04594 | 8.246 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | -0.118027 | -6.365 |
| w31 | 10 | 0.243664 | 15.389 |
| w32 | 2 | 0.055963 | -4.416 |

