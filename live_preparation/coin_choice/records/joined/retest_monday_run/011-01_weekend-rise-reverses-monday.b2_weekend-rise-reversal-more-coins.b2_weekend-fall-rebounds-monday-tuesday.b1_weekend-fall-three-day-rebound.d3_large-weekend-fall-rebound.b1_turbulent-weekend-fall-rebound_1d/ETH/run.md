# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 6 | -0.177339 | -4.258 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.106329 | 0.0 |
| w10 | 6 | 0.166428 | 4.135 |
| w11 | 3 | -0.040208 | -5.904 |
| w12 | 4 | 0.211661 | 12.639 |
| w13 | 11 | 0.086221 | 8.346 |
| w14 | 0 | -0.051476 | 0.0 |
| w15 | 3 | -0.054348 | -7.37 |
| w16 | 5 | 0.040428 | 12.433 |
| w17 | 2 | 0.35458 | 20.931 |
| w18 | 0 | None | 0.0 |
| w19 | 2 | -0.049209 | 4.53 |
| w20 | 5 | -0.05753 | -12.945 |
| w21 | 7 | 0.019899 | -2.433 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.003924 | 6.811 |
| w25 | 3 | 0.058898 | 6.391 |
| w26 | 6 | 0.02852 | -7.391 |
| w27 | 6 | -0.007503 | 3.22 |
| w28 | 11 | -0.062454 | -3.322 |
| w29 | 2 | -0.034652 | 1.055 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | 0.096434 | -7.649 |
| w32 | 4 | 0.068829 | -1.786 |

