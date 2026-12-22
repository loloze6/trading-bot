# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 36 | 0.023307 | 20.262 |
| w11 | 30 | -0.075063 | -4.614 |
| w12 | 27 | 0.051375 | 9.499 |
| w13 | 43 | -0.007218 | 23.283 |
| w14 | 50 | 0.22496 | 89.272 |
| w15 | 30 | 0.057204 | 36.535 |
| w16 | 49 | 0.101154 | 107.934 |
| w17 | 26 | 0.128045 | 66.913 |
| w18 | 16 | -0.198672 | -16.329 |
| w19 | 17 | 0.082845 | -2.852 |
| w20 | 28 | -0.088966 | -18.25 |
| w21 | 19 | -0.165624 | -43.574 |
| w22 | 31 | 0.056875 | 27.177 |
| w23 | 14 | 0.191802 | -9.612 |
| w24 | 43 | 0.031603 | 73.129 |
| w25 | 20 | 0.09436 | 8.177 |
| w26 | 27 | -0.066274 | -17.651 |
| w27 | 25 | 0.107972 | 116.587 |
| w28 | 22 | -0.168648 | -22.679 |
| w29 | 31 | -0.034836 | 4.315 |
| w30 | 18 | -0.054727 | -24.3 |
| w31 | 14 | -0.143441 | -21.527 |
| w32 | 23 | 0.135103 | 6.442 |

