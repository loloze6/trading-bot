# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 28 | 0.044774 | -8.401 |
| w18 | 30 | -0.0583 | -20.887 |
| w19 | 22 | -0.055631 | -20.263 |
| w20 | 23 | 0.100975 | 11.399 |
| w21 | 32 | -0.036954 | -14.268 |
| w22 | 28 | -0.056114 | -11.328 |
| w23 | 27 | -0.010974 | -1.155 |
| w24 | 37 | 0.076617 | 19.396 |
| w25 | 18 | 0.052472 | 21.026 |
| w26 | 28 | 0.010728 | -1.0 |
| w27 | 41 | -0.081801 | 8.798 |
| w28 | 10 | -0.095511 | -19.459 |
| w29 | 42 | -0.035771 | 4.424 |
| w30 | 21 | 0.046346 | -4.641 |
| w31 | 21 | -0.048059 | -15.418 |
| w32 | 35 | 0.131875 | 46.651 |

