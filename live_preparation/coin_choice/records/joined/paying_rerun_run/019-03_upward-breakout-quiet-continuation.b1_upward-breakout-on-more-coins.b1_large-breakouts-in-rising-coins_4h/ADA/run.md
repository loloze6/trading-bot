# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 25 | -0.040747 | 12.258 |
| w11 | 11 | -0.067781 | -6.122 |
| w12 | 12 | -0.081898 | -1.126 |
| w13 | 27 | 0.022919 | 29.963 |
| w14 | 30 | 0.099242 | 40.885 |
| w15 | 21 | 0.007024 | 20.816 |
| w16 | 35 | -0.016926 | 45.057 |
| w17 | 29 | -0.009787 | 34.926 |
| w18 | 10 | -0.016081 | -15.268 |
| w19 | 17 | -0.007851 | -2.344 |
| w20 | 11 | 0.002087 | -2.639 |
| w21 | 1 | -0.09054 | -1.729 |
| w22 | 21 | -0.005472 | 8.603 |
| w23 | 3 | 0.253043 | 2.825 |
| w24 | 33 | 0.088518 | 41.246 |
| w25 | 12 | 0.021137 | 2.69 |
| w26 | 11 | -0.035469 | -12.686 |
| w27 | 26 | 0.143735 | 36.33 |
| w28 | 4 | 0.119444 | -2.537 |
| w29 | 21 | 0.021375 | 4.538 |
| w30 | 8 | 0.0186 | -0.853 |
| w31 | 11 | 0.042172 | -3.993 |
| w32 | 23 | -0.028738 | -1.334 |

