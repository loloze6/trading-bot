# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 11 | 0.05118 | -2.337 |
| w21 | 4 | -0.167184 | -9.988 |
| w22 | 20 | -0.074114 | -3.92 |
| w23 | 18 | 0.055899 | 2.061 |
| w24 | 32 | -0.062855 | -9.012 |
| w25 | 14 | 0.083139 | 232.538 |
| w26 | 4 | -0.02045 | -7.355 |
| w27 | 28 | 0.001614 | 20.933 |
| w28 | 10 | 0.028161 | -11.479 |
| w29 | 16 | -0.071783 | 4.421 |
| w30 | 6 | -0.0102 | -11.159 |
| w31 | 9 | -0.13571 | -9.717 |
| w32 | 14 | 0.072485 | -3.087 |

