# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | -0.032225 | 0.391 |
| w18 | 6 | 0.092367 | -2.6 |
| w19 | 9 | 0.17883 | 20.315 |
| w20 | 12 | -0.002517 | 8.734 |
| w21 | 5 | 0.031533 | 4.24 |
| w22 | 23 | -0.030782 | 25.688 |
| w23 | 3 | 0.045895 | -0.772 |
| w24 | 35 | 0.022978 | 1.48 |
| w25 | 16 | -0.024239 | 6.372 |
| w26 | 5 | -0.030431 | -10.378 |
| w27 | 31 | 0.05631 | -6.759 |
| w28 | 0 | None | 0.0 |
| w29 | 14 | 0.059184 | 4.525 |
| w30 | 11 | 0.117219 | -8.127 |
| w31 | 7 | -0.143692 | -11.735 |
| w32 | 16 | -0.150488 | -3.289 |

