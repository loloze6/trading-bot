# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 19 | -0.033174 | 7.966 |
| w18 | 15 | -0.032704 | -7.563 |
| w19 | 15 | -0.008287 | -2.403 |
| w20 | 8 | 0.053536 | 4.996 |
| w21 | 18 | 7.2e-05 | -2.055 |
| w22 | 26 | -0.032839 | -15.318 |
| w23 | 19 | 0.098429 | -2.454 |
| w24 | 30 | -0.015649 | -3.113 |
| w25 | 21 | -0.008518 | 2.575 |
| w26 | 16 | 0.107921 | -0.525 |
| w27 | 33 | 0.002998 | 10.554 |
| w28 | 2 | 0.020524 | 0.475 |
| w29 | 36 | -0.013194 | -1.293 |
| w30 | 7 | -0.027618 | -2.773 |
| w31 | 8 | -0.009207 | -2.556 |
| w32 | 29 | 0.007988 | -8.025 |

