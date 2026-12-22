# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 15 | 0.2844 | 30.489 |
| w15 | 21 | -0.059039 | 1.986 |
| w16 | 26 | 0.189494 | 396.843 |
| w17 | 18 | 0.079927 | 6.02 |
| w18 | 8 | -0.130412 | -15.972 |
| w19 | 13 | -0.075004 | -13.158 |
| w20 | 14 | -0.060075 | -5.107 |
| w21 | 14 | 0.145484 | 137.546 |
| w22 | 19 | -0.030874 | 1.57 |
| w23 | 9 | 0.008526 | 1.422 |
| w24 | 24 | -0.117915 | 33.437 |
| w25 | 27 | -0.033893 | 21.471 |
| w26 | 7 | -0.018468 | -3.627 |
| w27 | 32 | 0.012973 | 31.113 |
| w28 | 8 | 0.039474 | -1.148 |
| w29 | 22 | -0.057903 | 17.912 |
| w30 | 11 | 0.034208 | -3.665 |
| w31 | 17 | -0.039179 | -4.817 |
| w32 | 7 | 0.075865 | 19.485 |

