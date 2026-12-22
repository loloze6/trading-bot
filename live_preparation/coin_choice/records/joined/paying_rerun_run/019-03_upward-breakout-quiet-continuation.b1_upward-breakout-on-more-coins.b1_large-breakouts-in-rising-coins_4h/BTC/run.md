# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 22 | -0.040104 | 1.907 |
| w2 | 22 | 0.037488 | 67.265 |
| w3 | 48 | 0.048467 | 38.735 |
| w4 | 32 | 0.009231 | -20.099 |
| w5 | 37 | -0.013888 | 33.474 |
| w6 | 48 | 0.072709 | 42.339 |
| w7 | 7 | -0.040577 | -1.799 |
| w8 | 10 | 0.046816 | 10.28 |
| w9 | 3 | -0.019817 | -4.318 |
| w10 | 23 | 0.120517 | -3.964 |
| w11 | 36 | -0.012015 | 40.478 |
| w12 | 7 | 0.037513 | 3.268 |
| w13 | 30 | 0.038298 | 8.313 |
| w14 | 32 | -0.025961 | -0.654 |
| w15 | 43 | 0.010612 | 49.059 |
| w16 | 39 | 0.007228 | 7.912 |
| w17 | 17 | 0.012577 | 0.914 |
| w18 | 26 | 0.018091 | -8.316 |
| w19 | 14 | 0.012984 | -0.019 |
| w20 | 7 | -0.013605 | 1.583 |
| w21 | 12 | 0.018936 | -3.226 |
| w22 | 36 | 0.097832 | 86.134 |
| w23 | 7 | 0.033255 | 8.942 |
| w24 | 31 | 0.091642 | 20.289 |
| w25 | 29 | 0.070368 | 36.538 |
| w26 | 13 | 0.036093 | -6.367 |
| w27 | 40 | -0.016471 | 12.016 |
| w28 | 14 | -0.012243 | 0.522 |
| w29 | 32 | -0.014977 | 12.191 |
| w30 | 6 | 0.014444 | 11.056 |
| w31 | 22 | -0.004303 | -1.177 |
| w32 | 16 | -0.000601 | 29.304 |

