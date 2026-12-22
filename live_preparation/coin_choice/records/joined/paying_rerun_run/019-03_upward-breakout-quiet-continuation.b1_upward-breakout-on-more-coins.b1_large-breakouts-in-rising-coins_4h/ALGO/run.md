# Backtest of 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_4h_run/plans/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.b1_large-breakouts-in-rising-coins_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 34 | 0.042192 | 12.798 |
| w15 | 9 | -0.014165 | -6.498 |
| w16 | 31 | 0.10199 | 10.403 |
| w17 | 16 | -0.053159 | -3.243 |
| w18 | 19 | -0.014736 | 19.501 |
| w19 | 8 | -0.035974 | -1.165 |
| w20 | 12 | -0.009199 | 2.368 |
| w21 | 8 | -0.081313 | 10.768 |
| w22 | 26 | -0.020889 | -11.284 |
| w23 | 8 | -0.044131 | -7.252 |
| w24 | 45 | 0.006897 | 21.105 |
| w25 | 19 | -0.020967 | -2.358 |
| w26 | 7 | -0.000819 | -5.199 |
| w27 | 32 | 0.067865 | 50.819 |
| w28 | 5 | 0.008597 | 1.506 |
| w29 | 13 | 0.007951 | 20.512 |
| w30 | 0 | -0.001046 | 0.0 |
| w31 | 19 | 0.046681 | 20.597 |
| w32 | 16 | -0.044998 | -3.245 |

