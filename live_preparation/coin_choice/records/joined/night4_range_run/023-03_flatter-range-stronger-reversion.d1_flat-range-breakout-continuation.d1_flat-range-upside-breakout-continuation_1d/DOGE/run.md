# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 32 | 0.131981 | 58.329 |
| w15 | 31 | 0.000809 | 41.826 |
| w16 | 41 | -0.090015 | 171.845 |
| w17 | 26 | 0.029959 | 1.599 |
| w18 | 27 | -0.033317 | -11.415 |
| w19 | 17 | 0.037013 | 0.262 |
| w20 | 30 | -0.04757 | -38.454 |
| w21 | 17 | -0.070318 | 11.081 |
| w22 | 31 | 0.074009 | 6.772 |
| w23 | 30 | 0.025264 | -16.393 |
| w24 | 38 | 0.095623 | 40.468 |
| w25 | 28 | -0.086714 | 14.712 |
| w26 | 20 | -0.023577 | -0.996 |
| w27 | 36 | 0.11105 | 50.739 |
| w28 | 10 | -0.002629 | -18.048 |
| w29 | 25 | -0.013644 | 12.237 |
| w30 | 25 | 0.177015 | 1.414 |
| w31 | 19 | -0.092514 | -16.537 |
| w32 | 23 | 0.252193 | 30.049 |

