# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 20 | 0.009517 | -4.6 |
| w21 | 30 | -0.068603 | -14.918 |
| w22 | 53 | 0.024256 | 119.634 |
| w23 | 30 | 0.001474 | 1.302 |
| w24 | 48 | 0.100556 | 159.764 |
| w25 | 32 | -0.056517 | -11.624 |
| w26 | 23 | -0.084804 | -14.424 |
| w27 | 41 | -0.002323 | 3.736 |
| w28 | 9 | -0.042641 | -4.519 |
| w29 | 40 | -0.061781 | -6.354 |
| w30 | 9 | -0.049752 | -6.783 |
| w31 | 24 | -0.042527 | -8.993 |
| w32 | 35 | 0.038505 | 31.491 |

