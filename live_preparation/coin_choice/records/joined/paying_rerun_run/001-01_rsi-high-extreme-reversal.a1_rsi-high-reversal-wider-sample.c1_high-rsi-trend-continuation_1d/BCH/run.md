# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 15 | 0.020602 | -3.617 |
| w9 | 18 | 0.027416 | -2.873 |
| w10 | 22 | 0.092203 | 40.784 |
| w11 | 24 | -0.044321 | -7.384 |
| w12 | 24 | 0.019194 | -2.835 |
| w13 | 28 | 0.03948 | 31.381 |
| w14 | 42 | -0.123052 | -11.515 |
| w15 | 42 | -0.105549 | -17.558 |
| w16 | 46 | 0.055296 | 47.604 |
| w17 | 32 | 0.018564 | 4.951 |
| w18 | 28 | -0.071676 | -14.57 |
| w19 | 16 | 0.012331 | -5.54 |
| w20 | 15 | -0.035785 | -5.15 |
| w21 | 34 | -0.181048 | -19.739 |
| w22 | 37 | 0.004528 | 13.106 |
| w23 | 17 | 0.21718 | 67.498 |
| w24 | 35 | -0.15317 | -20.093 |
| w25 | 40 | 0.107318 | 69.286 |
| w26 | 19 | -0.092163 | -10.128 |
| w27 | 44 | -0.022597 | 1.872 |
| w28 | 17 | -0.074611 | -10.657 |
| w29 | 73 | -0.20631 | -11.768 |
| w30 | 52 | -0.219668 | -25.465 |
| w31 | 19 | -0.048958 | -8.983 |
| w32 | 13 | 0.030682 | 2.965 |

