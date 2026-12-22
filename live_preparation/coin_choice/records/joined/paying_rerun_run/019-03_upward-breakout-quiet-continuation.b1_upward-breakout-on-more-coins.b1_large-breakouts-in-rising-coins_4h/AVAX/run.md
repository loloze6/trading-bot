# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 12 | -0.01884 | 8.302 |
| w21 | 6 | -0.032649 | -7.454 |
| w22 | 32 | 0.116802 | 1.929 |
| w23 | 5 | 0.098368 | -0.698 |
| w24 | 35 | 0.052443 | 63.942 |
| w25 | 16 | -0.000944 | 4.926 |
| w26 | 13 | 0.033649 | -8.266 |
| w27 | 38 | 0.027966 | 2.688 |
| w28 | 7 | -0.017824 | 3.185 |
| w29 | 27 | -0.052255 | 0.526 |
| w30 | 13 | 0.02238 | 4.468 |
| w31 | 9 | -0.009565 | -6.154 |
| w32 | 12 | -0.079229 | -10.827 |

