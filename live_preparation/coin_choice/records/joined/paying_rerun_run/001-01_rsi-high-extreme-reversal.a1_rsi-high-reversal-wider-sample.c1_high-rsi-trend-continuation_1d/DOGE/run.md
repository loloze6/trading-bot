# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 31 | 0.078836 | 44.56 |
| w16 | 51 | -0.029277 | 263.922 |
| w17 | 22 | 0.05492 | 5.642 |
| w18 | 23 | -0.162681 | -18.177 |
| w19 | 21 | -0.114681 | -15.947 |
| w20 | 16 | 0.027313 | -2.198 |
| w21 | 22 | 0.167742 | 75.016 |
| w22 | 41 | -0.13918 | -14.096 |
| w23 | 26 | -0.037746 | -8.39 |
| w24 | 41 | 0.015586 | 23.663 |
| w25 | 35 | 0.167874 | 79.889 |
| w26 | 32 | -0.107206 | -9.516 |
| w27 | 37 | 0.199732 | 152.491 |
| w28 | 9 | -0.070769 | -6.089 |
| w29 | 32 | 0.054159 | 16.441 |
| w30 | 14 | 0.029462 | -3.432 |
| w31 | 21 | 0.001863 | 0.287 |
| w32 | 17 | 0.102768 | 13.386 |

