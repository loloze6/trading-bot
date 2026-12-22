# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 8 | -0.026031 | -6.162 |
| w22 | 19 | -0.07246 | 18.271 |
| w23 | 11 | 0.0511 | 2.28 |
| w24 | 28 | -0.079033 | 13.418 |
| w25 | 16 | 0.012452 | -7.798 |
| w26 | 10 | -0.035248 | 1.228 |
| w27 | 32 | -0.015666 | 4.227 |
| w28 | 6 | 0.005413 | -4.084 |
| w29 | 20 | 0.055396 | 36.933 |
| w30 | 4 | 0.025491 | -6.342 |
| w31 | 20 | 0.071506 | -15.43 |
| w32 | 18 | -0.022889 | -7.117 |

