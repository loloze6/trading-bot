# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 38 | 0.04913 | 53.299 |
| w17 | 24 | -0.15727 | -22.025 |
| w18 | 45 | -0.146885 | 1.606 |
| w19 | 21 | 0.016619 | -12.032 |
| w20 | 27 | 0.007321 | -26.66 |
| w21 | 17 | -0.109471 | -24.234 |
| w22 | 28 | 0.10246 | 9.467 |
| w23 | 15 | 0.028988 | -9.019 |
| w24 | 31 | -0.044577 | 4.553 |
| w25 | 24 | 0.115488 | 13.337 |
| w26 | 23 | -0.038372 | -20.639 |
| w27 | 23 | 0.005833 | 29.616 |
| w28 | 33 | -0.038973 | -20.042 |
| w29 | 25 | 0.178516 | 26.738 |
| w30 | 11 | -0.004101 | -11.502 |
| w31 | 19 | -0.033177 | -17.55 |
| w32 | 32 | 0.034355 | 14.931 |

