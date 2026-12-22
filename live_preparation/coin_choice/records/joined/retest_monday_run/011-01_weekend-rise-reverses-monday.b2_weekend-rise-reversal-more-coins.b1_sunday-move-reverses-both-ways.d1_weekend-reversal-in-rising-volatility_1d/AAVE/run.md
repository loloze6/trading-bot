# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | 0.174884 | 3.281 |
| w18 | 10 | -0.106733 | -9.864 |
| w19 | 6 | -0.067722 | 2.701 |
| w20 | 7 | 0.050805 | -4.049 |
| w21 | 6 | 0.026453 | -12.757 |
| w22 | 13 | 0.151176 | 7.487 |
| w23 | 9 | 0.100541 | 0.911 |
| w24 | 14 | 0.080474 | 19.015 |
| w25 | 14 | 0.141397 | 23.424 |
| w26 | 10 | 0.052529 | 19.971 |
| w27 | 16 | -0.011241 | -9.495 |
| w28 | 8 | 0.23178 | 4.818 |
| w29 | 10 | 0.005126 | 3.687 |
| w30 | 12 | -0.158911 | 2.33 |
| w31 | 11 | 0.026399 | 0.061 |
| w32 | 10 | 0.057723 | -0.539 |

