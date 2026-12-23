# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 31 | 0.006591 | 25.745 |
| w14 | 42 | 0.04778 | 86.425 |
| w15 | 22 | 0.006832 | 0.466 |
| w16 | 33 | -0.036124 | 2.348 |
| w17 | 22 | 0.014843 | 3.001 |
| w18 | 20 | -0.064772 | -7.893 |
| w19 | 19 | -0.072527 | -1.937 |
| w20 | 10 | -0.000995 | -1.14 |
| w21 | 12 | -0.007306 | 4.207 |
| w22 | 26 | 0.035765 | -11.109 |
| w23 | 14 | 0.136148 | 0.932 |
| w24 | 37 | 0.02856 | 43.429 |
| w25 | 21 | -0.043843 | -3.874 |
| w26 | 11 | 0.041491 | 6.422 |
| w27 | 43 | 0.071832 | 15.326 |
| w28 | 3 | -0.05746 | -1.54 |
| w29 | 25 | -0.001836 | 17.203 |
| w30 | 4 | -0.007765 | -3.188 |
| w31 | 9 | 0.012165 | -2.561 |
| w32 | 25 | -0.102358 | 23.857 |

