# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 15 | 0.143385 | 11.884 |
| w9 | 22 | 0.050077 | -4.879 |
| w10 | 33 | -0.125812 | -20.16 |
| w11 | 27 | 0.104348 | 13.291 |
| w12 | 26 | -0.11788 | -13.345 |
| w13 | 37 | -0.029771 | 29.106 |
| w14 | 33 | 0.034455 | 15.094 |
| w15 | 29 | 0.194448 | 88.1 |
| w16 | 38 | 0.141084 | 56.415 |
| w17 | 24 | 0.005868 | 1.364 |
| w18 | 24 | 0.019675 | -0.68 |
| w19 | 21 | 0.057938 | -3.656 |
| w20 | 28 | 0.002643 | -26.268 |
| w21 | 18 | -0.077823 | -14.392 |
| w22 | 36 | -0.024899 | 24.092 |
| w23 | 26 | 0.030974 | 22.381 |
| w24 | 31 | -0.032672 | 4.295 |
| w25 | 24 | 0.017654 | 4.19 |
| w26 | 29 | -0.078744 | -18.707 |
| w27 | 31 | -0.03755 | 55.371 |
| w28 | 13 | -0.010389 | -5.116 |
| w29 | 25 | 0.205451 | 55.448 |
| w30 | 17 | -0.076213 | -16.523 |
| w31 | 29 | -0.093941 | -25.452 |
| w32 | 15 | 0.174486 | 32.345 |

