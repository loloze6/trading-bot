# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13, w14, w15, w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 3 | -0.079593 | 4.317 |
| w21 | 6 | 0.095436 | 16.398 |
| w22 | 0 | None | 0.0 |
| w23 | 5 | 0.149945 | 3.034 |
| w24 | 7 | -0.099795 | 1.431 |
| w25 | 5 | 0.043756 | -1.779 |
| w26 | 4 | 0.163089 | 5.252 |
| w27 | 3 | 0.082939 | 0.774 |
| w28 | 7 | 0.017276 | -1.092 |
| w29 | 0 | -0.192384 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.022572 | -0.421 |
| w32 | 1 | 0.039586 | 1.76 |

