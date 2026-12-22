# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 34 | -0.042641 | 7.832 |
| w17 | 15 | -0.022186 | -0.778 |
| w18 | 46 | 0.03059 | 2.028 |
| w19 | 15 | -0.026108 | 2.072 |
| w20 | 15 | 0.049577 | 2.531 |
| w21 | 5 | 0.002519 | -1.816 |
| w22 | 24 | 0.032663 | 2.781 |
| w23 | 5 | -0.016102 | -4.509 |
| w24 | 23 | -0.089095 | -4.255 |
| w25 | 15 | -0.013127 | 6.584 |
| w26 | 17 | 0.026465 | -2.502 |
| w27 | 23 | -0.038002 | 66.927 |
| w28 | 16 | 0.016237 | -1.292 |
| w29 | 17 | -0.038356 | 6.466 |
| w30 | 3 | -0.033875 | -1.96 |
| w31 | 8 | 0.002522 | -0.984 |
| w32 | 25 | 0.022859 | 10.746 |

