# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.147812 | 16.131 |
| w18 | 14 | 0.017555 | 4.488 |
| w19 | 7 | 0.011016 | 3.109 |
| w20 | 7 | -0.023315 | -5.827 |
| w21 | 7 | -0.013499 | -15.042 |
| w22 | 7 | 0.013972 | -46.097 |
| w23 | 6 | -0.209152 | -6.473 |
| w24 | 11 | -0.219655 | -3.45 |
| w25 | 8 | 0.08 | 6.672 |
| w26 | 14 | 0.102005 | 7.905 |
| w27 | 7 | 0.153179 | 17.658 |
| w28 | 9 | 0.044813 | -0.129 |
| w29 | 7 | 0.020274 | 5.847 |
| w30 | 6 | -0.121571 | 0.306 |
| w31 | 8 | -0.008022 | -10.918 |
| w32 | 11 | 0.115357 | 2.016 |

