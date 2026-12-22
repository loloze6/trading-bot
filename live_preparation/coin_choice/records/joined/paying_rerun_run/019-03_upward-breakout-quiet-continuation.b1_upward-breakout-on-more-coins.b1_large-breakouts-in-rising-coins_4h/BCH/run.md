# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 8 | 0.00948 | 13.561 |
| w8 | 7 | 0.04412 | -2.284 |
| w9 | 6 | -0.008136 | 4.635 |
| w10 | 26 | 0.053512 | 62.822 |
| w11 | 17 | -0.04128 | 2.525 |
| w12 | 11 | 0.11034 | 3.738 |
| w13 | 27 | -0.018471 | 16.423 |
| w14 | 25 | -0.210667 | -8.676 |
| w15 | 27 | 0.018737 | -3.251 |
| w16 | 32 | 0.013646 | 19.789 |
| w17 | 20 | 0.015426 | 2.557 |
| w18 | 15 | 0.0138 | -6.2 |
| w19 | 12 | 0.037663 | 4.188 |
| w20 | 13 | 0.076608 | 2.212 |
| w21 | 9 | 0.001243 | -3.726 |
| w22 | 25 | 0.012696 | 12.631 |
| w23 | 10 | 0.056034 | 78.117 |
| w24 | 24 | -0.035498 | 3.36 |
| w25 | 25 | -0.029041 | 19.072 |
| w26 | 17 | -0.001815 | -5.531 |
| w27 | 22 | 0.009497 | -0.85 |
| w28 | 11 | 0.016552 | -8.406 |
| w29 | 31 | -0.040236 | -2.536 |
| w30 | 22 | -0.009096 | -8.338 |
| w31 | 5 | -0.035521 | -2.983 |
| w32 | 16 | 0.006626 | -5.594 |

