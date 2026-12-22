# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 20 | -0.13831 | -4.59 |
| w16 | 34 | -0.039105 | 11.075 |
| w17 | 18 | -0.013252 | 11.807 |
| w18 | 29 | 0.026845 | -13.887 |
| w19 | 16 | 0.020663 | 1.413 |
| w20 | 17 | -0.048129 | -4.2 |
| w21 | 12 | -0.019512 | -18.646 |
| w22 | 26 | 0.106582 | 5.649 |
| w23 | 25 | -0.048244 | -22.129 |
| w24 | 54 | -0.01867 | 13.947 |
| w25 | 27 | 0.016301 | -0.514 |
| w26 | 44 | 0.174615 | 16.113 |
| w27 | 36 | 0.290939 | 77.131 |
| w28 | 20 | 0.006516 | -3.881 |
| w29 | 34 | -0.058294 | -13.79 |
| w30 | 18 | 0.026574 | -4.085 |
| w31 | 47 | 8.3e-05 | 7.778 |
| w32 | 39 | -0.027423 | -1.97 |

