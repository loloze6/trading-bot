# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 29 | 0.100183 | 23.461 |
| w23 | 15 | -0.172275 | -10.003 |
| w24 | 40 | 0.303123 | 138.549 |
| w25 | 32 | -0.052899 | 12.878 |
| w26 | 31 | 0.036169 | -4.364 |
| w27 | 20 | 0.169397 | 37.708 |
| w28 | 14 | -0.140442 | -17.517 |
| w29 | 27 | -0.034756 | -7.442 |
| w30 | 17 | 0.01964 | -5.027 |
| w31 | 37 | -0.051309 | -8.54 |
| w32 | 23 | 0.062049 | 22.306 |

