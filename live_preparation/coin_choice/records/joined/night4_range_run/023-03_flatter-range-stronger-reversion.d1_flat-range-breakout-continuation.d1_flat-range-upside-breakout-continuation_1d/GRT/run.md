# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 22 | 0.016918 | -14.464 |
| w18 | 20 | 0.106084 | 5.694 |
| w19 | 19 | -0.032728 | -9.117 |
| w20 | 27 | 0.06559 | -10.887 |
| w21 | 14 | -0.119278 | -39.805 |
| w22 | 36 | -0.153823 | 20.658 |
| w23 | 18 | -0.191236 | -24.007 |
| w24 | 39 | -0.0452 | 27.186 |
| w25 | 31 | 0.082847 | 14.957 |
| w26 | 27 | -0.040576 | -14.324 |
| w27 | 25 | 0.134893 | 26.678 |
| w28 | 12 | -0.112927 | -26.792 |
| w29 | 26 | 0.042671 | 3.264 |
| w30 | 15 | -0.042806 | -20.571 |
| w31 | 19 | -0.110124 | -20.73 |
| w32 | 19 | 0.064217 | 1.954 |

