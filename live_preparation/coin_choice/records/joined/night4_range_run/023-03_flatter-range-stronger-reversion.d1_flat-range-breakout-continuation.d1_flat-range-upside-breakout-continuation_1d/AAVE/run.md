# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 41 | 0.010626 | -3.683 |
| w18 | 27 | -0.056403 | -26.608 |
| w19 | 24 | 0.070847 | 5.311 |
| w20 | 19 | -0.002712 | -12.473 |
| w21 | 17 | 0.072747 | -9.358 |
| w22 | 27 | 0.032302 | 13.718 |
| w23 | 13 | -0.030151 | -1.087 |
| w24 | 52 | -0.005391 | 33.194 |
| w25 | 29 | -0.060058 | -15.617 |
| w26 | 44 | 0.056123 | 18.74 |
| w27 | 47 | -0.037132 | 11.771 |
| w28 | 16 | -0.092494 | -16.786 |
| w29 | 41 | -0.049165 | 13.331 |
| w30 | 15 | -0.116282 | -25.872 |
| w31 | 10 | -0.241088 | -38.065 |
| w32 | 30 | 0.161526 | 27.249 |

