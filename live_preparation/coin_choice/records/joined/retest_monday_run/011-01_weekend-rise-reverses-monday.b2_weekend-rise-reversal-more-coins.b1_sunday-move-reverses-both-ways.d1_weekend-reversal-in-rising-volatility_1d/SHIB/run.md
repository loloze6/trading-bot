# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 12 | 0.096258 | 3.451 |
| w21 | 9 | 0.047936 | -4.222 |
| w22 | 8 | 0.092197 | 9.018 |
| w23 | 15 | -0.045115 | -4.209 |
| w24 | 14 | 0.017948 | -5.054 |
| w25 | 3 | 0.102524 | 5.135 |
| w26 | 5 | 0.012807 | 0.646 |
| w27 | 9 | -0.076027 | -2.856 |
| w28 | 10 | 0.110875 | 1.054 |
| w29 | 9 | -0.02194 | 5.51 |
| w30 | 8 | -0.09116 | 2.721 |
| w31 | 13 | -0.051401 | -7.063 |
| w32 | 15 | 0.136986 | 13.655 |

