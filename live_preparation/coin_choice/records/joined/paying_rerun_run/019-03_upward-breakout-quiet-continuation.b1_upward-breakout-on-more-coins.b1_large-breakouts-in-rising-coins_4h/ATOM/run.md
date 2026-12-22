# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 33 | -0.025453 | 0.308 |
| w13 | 22 | 0.004084 | -0.481 |
| w14 | 34 | -0.105938 | 18.665 |
| w15 | 20 | -0.032526 | -2.478 |
| w16 | 31 | -0.041179 | 23.317 |
| w17 | 22 | -0.041791 | 5.865 |
| w18 | 19 | -0.069075 | 0.198 |
| w19 | 17 | 0.011857 | -4.648 |
| w20 | 15 | 0.011804 | 2.882 |
| w21 | 15 | 0.094006 | 2.038 |
| w22 | 20 | 0.074576 | 18.367 |
| w23 | 5 | 0.008826 | -2.629 |
| w24 | 31 | -0.050942 | -16.864 |
| w25 | 25 | 0.007997 | -2.251 |
| w26 | 3 | -0.040683 | -2.885 |
| w27 | 24 | 0.000917 | 7.812 |
| w28 | 6 | -0.048829 | -7.951 |
| w29 | 27 | -0.014555 | -0.168 |
| w30 | 3 | 0.002472 | -4.48 |
| w31 | 12 | -0.060276 | 1.127 |
| w32 | 11 | -0.059421 | -8.979 |

