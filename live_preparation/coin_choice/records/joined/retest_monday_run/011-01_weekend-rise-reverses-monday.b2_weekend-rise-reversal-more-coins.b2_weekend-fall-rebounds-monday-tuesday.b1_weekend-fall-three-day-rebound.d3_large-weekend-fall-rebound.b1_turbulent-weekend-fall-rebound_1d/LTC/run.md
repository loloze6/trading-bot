# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 770 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | -0.027932 | 0.0 |
| w4 | 5 | 0.052246 | 8.358 |
| w5 | 6 | -0.077819 | 9.822 |
| w6 | 2 | 0.040664 | -2.29 |
| w7 | 5 | -0.153811 | -6.314 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | -0.139561 | 0.0 |
| w10 | 8 | 0.062606 | 2.843 |
| w11 | 6 | 0.120344 | 22.032 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.104945 | 4.786 |
| w14 | 3 | 0.084696 | 2.431 |
| w15 | 6 | -0.053705 | -12.315 |
| w16 | 10 | -0.209591 | -1.058 |
| w17 | 4 | 0.396043 | 23.883 |
| w18 | 3 | -0.062362 | -0.056 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.019059 | -0.591 |
| w21 | 6 | -0.029826 | 3.654 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | 0.027766 | -0.931 |
| w24 | 0 | -0.023025 | 0.0 |
| w25 | 5 | 0.192666 | 4.319 |
| w26 | 4 | 0.175013 | 15.592 |
| w27 | 7 | 0.000934 | -3.457 |
| w28 | 13 | -0.087093 | 5.772 |
| w29 | 1 | 0.090738 | 0.742 |
| w30 | 2 | -0.102749 | -2.455 |
| w31 | 3 | -0.113499 | 3.507 |
| w32 | 1 | 0.053613 | 1.999 |

