# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | -0.042957 | -8.738 |
| w20 | 10 | -0.119981 | -4.731 |
| w21 | 13 | -0.071555 | 3.098 |
| w22 | 27 | 0.004594 | 26.871 |
| w23 | 14 | -0.07369 | 2.12 |
| w24 | 43 | -0.054686 | 85.466 |
| w25 | 18 | 0.023026 | -7.791 |
| w26 | 9 | -0.104758 | -10.014 |
| w27 | 23 | 0.008511 | -13.522 |
| w28 | 1 | -0.052284 | -1.89 |
| w29 | 29 | 0.002454 | -10.229 |
| w30 | 4 | 0.007539 | -1.359 |
| w31 | 13 | -0.068744 | -5.527 |
| w32 | 32 | -0.054946 | -12.995 |

