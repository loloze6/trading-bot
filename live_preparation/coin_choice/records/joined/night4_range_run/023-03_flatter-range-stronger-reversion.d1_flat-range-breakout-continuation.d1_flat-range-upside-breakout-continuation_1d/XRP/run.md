# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 32 | -0.025202 | 37.23 |
| w7 | 20 | 0.108388 | 16.681 |
| w8 | 9 | -0.104166 | -8.965 |
| w9 | 27 | 0.106945 | 16.399 |
| w10 | 23 | -0.096148 | -8.46 |
| w11 | 26 | 0.09275 | 5.367 |
| w12 | 23 | -0.022378 | -0.196 |
| w13 | 40 | -0.054947 | 4.633 |
| w14 | 36 | -0.167677 | -6.884 |
| w15 | 27 | 0.034453 | 19.938 |
| w16 | 30 | -0.020713 | 58.562 |
| w17 | 21 | 0.024778 | 19.767 |
| w18 | 22 | -0.045371 | -13.399 |
| w19 | 28 | -0.069521 | -11.172 |
| w20 | 32 | -0.048778 | -25.87 |
| w21 | 22 | -0.077763 | -1.556 |
| w22 | 36 | -0.087202 | 25.836 |
| w23 | 26 | -0.022228 | 24.484 |
| w24 | 34 | -0.020949 | 13.476 |
| w25 | 23 | 0.01749 | 10.795 |
| w26 | 26 | 0.008554 | 9.971 |
| w27 | 27 | -0.037996 | 41.9 |
| w28 | 23 | -0.03257 | -10.601 |
| w29 | 33 | 0.155175 | 46.335 |
| w30 | 12 | -0.069552 | -16.011 |
| w31 | 21 | 0.026945 | -5.926 |
| w32 | 16 | 0.303702 | 48.945 |

