# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 34 | 0.122959 | -2.022 |
| w21 | 20 | -0.006273 | -17.117 |
| w22 | 34 | 0.051937 | 12.914 |
| w23 | 21 | -0.092893 | -13.099 |
| w24 | 30 | -0.028939 | 39.234 |
| w25 | 31 | 0.072216 | 19.476 |
| w26 | 27 | -0.041758 | -5.713 |
| w27 | 41 | 0.12237 | 27.618 |
| w28 | 19 | -0.104665 | -17.813 |
| w29 | 38 | -0.158442 | -15.358 |
| w30 | 33 | 0.168976 | 5.646 |
| w31 | 27 | 0.007466 | -6.177 |
| w32 | 27 | -0.045224 | -4.2 |

