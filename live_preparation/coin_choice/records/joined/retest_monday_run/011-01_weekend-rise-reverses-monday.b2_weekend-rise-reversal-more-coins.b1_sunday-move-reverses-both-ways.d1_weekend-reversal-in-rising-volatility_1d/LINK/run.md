# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 19 | 0.178569 | 23.251 |
| w14 | 8 | 0.060593 | -8.048 |
| w15 | 11 | -0.024934 | 6.627 |
| w16 | 8 | -0.027135 | -6.001 |
| w17 | 8 | 0.270329 | 22.889 |
| w18 | 11 | 0.048019 | 14.882 |
| w19 | 3 | -0.110337 | -1.015 |
| w20 | 9 | -0.113941 | -4.045 |
| w21 | 13 | 0.151922 | 0.863 |
| w22 | 8 | 0.075 | 9.596 |
| w23 | 10 | 0.155287 | 8.261 |
| w24 | 11 | -0.011925 | 0.801 |
| w25 | 17 | 0.032146 | 5.941 |
| w26 | 17 | 0.145407 | 7.99 |
| w27 | 9 | 0.168624 | 17.554 |
| w28 | 4 | 0.134035 | 8.936 |
| w29 | 11 | -0.056994 | 7.112 |
| w30 | 10 | -0.151168 | -1.842 |
| w31 | 7 | 0.088048 | -0.692 |
| w32 | 16 | 0.055029 | 6.752 |

