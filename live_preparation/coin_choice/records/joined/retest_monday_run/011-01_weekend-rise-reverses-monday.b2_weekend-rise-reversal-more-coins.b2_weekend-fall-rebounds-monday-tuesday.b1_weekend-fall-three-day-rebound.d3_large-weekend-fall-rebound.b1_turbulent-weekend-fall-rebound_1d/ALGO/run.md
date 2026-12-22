# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 1 | -0.353402 | -4.159 |
| w21 | 3 | -0.055123 | -1.967 |
| w22 | 6 | -0.022113 | 22.669 |
| w23 | 2 | -0.005576 | -0.315 |
| w24 | 3 | -0.043174 | 1.218 |
| w25 | 11 | 0.278525 | 22.698 |
| w26 | 3 | 0.171619 | 11.749 |
| w27 | 7 | 0.079718 | 11.548 |
| w28 | 16 | 0.062606 | 2.62 |
| w29 | 0 | 0.038064 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 6 | 0.079957 | 7.865 |
| w32 | 1 | 0.029085 | 0.954 |

