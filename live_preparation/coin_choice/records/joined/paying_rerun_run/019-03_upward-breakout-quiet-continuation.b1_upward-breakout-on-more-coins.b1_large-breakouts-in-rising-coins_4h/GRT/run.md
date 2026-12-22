# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 16 | -0.028932 | -3.795 |
| w18 | 10 | -0.076253 | -7.972 |
| w19 | 8 | -0.015586 | -0.298 |
| w20 | 11 | 0.035837 | -0.283 |
| w21 | 7 | -0.016786 | -8.571 |
| w22 | 26 | 0.056336 | 42.027 |
| w23 | 5 | -0.101939 | -4.974 |
| w24 | 33 | -0.080544 | 4.281 |
| w25 | 19 | -0.006036 | 42.504 |
| w26 | 6 | 0.070561 | 0.566 |
| w27 | 28 | -0.025754 | 0.258 |
| w28 | 0 | None | 0.0 |
| w29 | 21 | -0.032274 | 2.668 |
| w30 | 5 | -0.012066 | -3.78 |
| w31 | 6 | -0.027871 | -4.883 |
| w32 | 16 | 0.005611 | 4.71 |

