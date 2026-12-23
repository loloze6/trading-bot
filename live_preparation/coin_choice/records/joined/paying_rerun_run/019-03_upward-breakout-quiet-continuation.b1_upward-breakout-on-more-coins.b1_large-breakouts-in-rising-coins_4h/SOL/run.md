# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 11 | -0.017572 | 12.627 |
| w20 | 10 | -0.005781 | -0.197 |
| w21 | 8 | -0.012566 | -18.511 |
| w22 | 28 | 0.142787 | 17.374 |
| w23 | 11 | 0.058126 | 4.991 |
| w24 | 32 | 0.004639 | 64.378 |
| w25 | 21 | -0.085758 | 14.781 |
| w26 | 22 | -0.004835 | -5.85 |
| w27 | 24 | -0.030695 | 11.336 |
| w28 | 11 | -0.04246 | 0.706 |
| w29 | 30 | -0.018752 | 7.874 |
| w30 | 14 | 0.029967 | 4.255 |
| w31 | 10 | -0.068949 | -0.375 |
| w32 | 16 | -0.04253 | 40.887 |

