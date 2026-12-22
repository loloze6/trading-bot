# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 25 | 0.00851 | 7.923 |
| w23 | 11 | 0.005424 | -15.851 |
| w24 | 39 | -0.015463 | 27.382 |
| w25 | 28 | 0.050083 | 7.964 |
| w26 | 14 | -0.034627 | -1.082 |
| w27 | 25 | -0.0462 | 4.418 |
| w28 | 1 | -0.037107 | -1.31 |
| w29 | 22 | 0.043127 | 4.664 |
| w30 | 10 | -0.008097 | -3.419 |
| w31 | 12 | -0.038547 | -7.629 |
| w32 | 16 | 0.054277 | 14.897 |

