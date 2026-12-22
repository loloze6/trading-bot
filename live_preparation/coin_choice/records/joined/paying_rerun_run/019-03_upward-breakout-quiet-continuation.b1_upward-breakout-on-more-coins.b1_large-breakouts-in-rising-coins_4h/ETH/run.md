# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 10 | 0.030265 | 13.486 |
| w2 | 28 | -0.002912 | -3.177 |
| w3 | 13 | -0.0032 | -6.651 |
| w4 | 43 | 0.149814 | 170.156 |
| w5 | 39 | 0.075369 | 69.65 |
| w6 | 29 | 0.024364 | 43.203 |
| w7 | 15 | 0.023527 | 23.267 |
| w8 | 5 | 0.024674 | 0.8 |
| w9 | 7 | -0.023861 | -3.785 |
| w10 | 23 | 0.04405 | -4.039 |
| w11 | 27 | 0.002699 | 7.156 |
| w12 | 14 | 0.033596 | 5.769 |
| w13 | 38 | 0.039897 | 29.788 |
| w14 | 29 | -0.044734 | 60.525 |
| w15 | 38 | 0.01363 | 20.162 |
| w16 | 51 | 0.031815 | 44.864 |
| w17 | 32 | -0.001494 | 12.628 |
| w18 | 25 | 0.045619 | 1.792 |
| w19 | 11 | -0.006394 | 1.924 |
| w20 | 15 | -0.028832 | 7.349 |
| w21 | 10 | 0.030686 | 6.862 |
| w22 | 31 | 0.0469 | 37.918 |
| w23 | 16 | 0.053374 | -7.698 |
| w24 | 27 | 0.015887 | 4.2 |
| w25 | 31 | -0.043974 | 17.459 |
| w26 | 9 | 0.093349 | 8.67 |
| w27 | 24 | 0.006158 | 12.823 |
| w28 | 1 | -0.053004 | -8.181 |
| w29 | 40 | 0.081616 | 58.124 |
| w30 | 12 | -0.010835 | -8.128 |
| w31 | 21 | 0.029633 | -3.261 |
| w32 | 17 | -0.012227 | 27.481 |

