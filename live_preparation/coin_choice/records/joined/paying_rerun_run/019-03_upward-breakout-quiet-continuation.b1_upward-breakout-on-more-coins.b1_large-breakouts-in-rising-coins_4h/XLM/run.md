# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 4 | 0.084611 | 4.916 |
| w9 | 11 | -0.008312 | 0.325 |
| w10 | 20 | -0.087261 | 10.08 |
| w11 | 16 | 0.070522 | -2.895 |
| w12 | 15 | 0.036711 | -14.592 |
| w13 | 24 | -0.003851 | 24.316 |
| w14 | 29 | -0.066495 | 6.73 |
| w15 | 24 | 0.160102 | 94.717 |
| w16 | 33 | 0.08691 | 19.74 |
| w17 | 21 | -0.013821 | -10.397 |
| w18 | 17 | -0.001056 | -8.969 |
| w19 | 13 | -0.003537 | -1.531 |
| w20 | 16 | 0.036604 | -3.266 |
| w21 | 11 | -0.023949 | -3.442 |
| w22 | 24 | -0.02109 | 2.66 |
| w23 | 15 | 0.243196 | 55.986 |
| w24 | 22 | -0.100993 | -9.369 |
| w25 | 17 | -0.015389 | -8.919 |
| w26 | 9 | 0.007384 | -4.11 |
| w27 | 27 | -0.012123 | 110.248 |
| w28 | 7 | 0.01646 | -2.788 |
| w29 | 17 | 0.151782 | 77.618 |
| w30 | 5 | -0.0019 | 1.629 |
| w31 | 18 | 0.056155 | -10.994 |
| w32 | 15 | 0.05975 | 28.051 |

