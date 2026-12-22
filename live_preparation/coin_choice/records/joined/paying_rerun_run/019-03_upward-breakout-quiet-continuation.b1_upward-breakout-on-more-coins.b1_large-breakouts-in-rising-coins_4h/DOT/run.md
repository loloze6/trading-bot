# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 34 | 0.056128 | 10.212 |
| w17 | 19 | -0.013033 | 1.574 |
| w18 | 23 | 0.007453 | 2.44 |
| w19 | 13 | 0.029678 | 1.298 |
| w20 | 8 | -0.052538 | -0.043 |
| w21 | 5 | -0.052371 | -5.288 |
| w22 | 27 | 0.068785 | 6.968 |
| w23 | 8 | -0.105681 | -3.123 |
| w24 | 32 | 0.018284 | 1.737 |
| w25 | 19 | -0.030963 | -4.381 |
| w26 | 8 | -0.00956 | -4.814 |
| w27 | 26 | 0.078979 | 13.788 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.015716 | 5.714 |
| w30 | 15 | 0.047424 | -2.76 |
| w31 | 7 | 0.037811 | -5.98 |
| w32 | 14 | -0.012609 | -4.232 |

