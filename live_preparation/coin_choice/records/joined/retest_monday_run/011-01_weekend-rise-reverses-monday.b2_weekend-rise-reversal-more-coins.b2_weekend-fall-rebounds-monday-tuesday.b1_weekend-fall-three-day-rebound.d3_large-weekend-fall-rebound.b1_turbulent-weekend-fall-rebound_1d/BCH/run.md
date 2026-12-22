# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | 0.104413 | 2.059 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | 0.117072 | 6.75 |
| w16 | 9 | 0.040165 | 9.476 |
| w17 | 4 | 0.373475 | 23.118 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.049668 | -7.031 |
| w21 | 7 | 0.0711 | -1.396 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.214979 | 10.75 |
| w24 | 5 | 0.06798 | 1.177 |
| w25 | 10 | 0.053538 | -3.082 |
| w26 | 5 | 0.245913 | 12.004 |
| w27 | 2 | 0.100313 | 1.506 |
| w28 | 5 | -0.082375 | 1.439 |
| w29 | 2 | 0.008476 | -1.859 |
| w30 | 2 | 0.040203 | 0.356 |
| w31 | 2 | 0.033057 | 5.209 |
| w32 | 4 | 0.041709 | -1.564 |

