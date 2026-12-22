# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 20 | -0.049145 | -21.406 |
| w22 | 41 | 0.080047 | 28.887 |
| w23 | 23 | -0.199424 | -26.533 |
| w24 | 44 | 0.049819 | 16.889 |
| w25 | 31 | 0.004024 | -23.791 |
| w26 | 20 | -0.009775 | -13.415 |
| w27 | 26 | -0.068564 | -1.584 |
| w28 | 15 | -0.176188 | -26.993 |
| w29 | 28 | 0.051008 | 10.522 |
| w30 | 9 | -0.060876 | -21.516 |
| w31 | 30 | 0.053871 | 5.081 |
| w32 | 31 | 0.132752 | 23.847 |

