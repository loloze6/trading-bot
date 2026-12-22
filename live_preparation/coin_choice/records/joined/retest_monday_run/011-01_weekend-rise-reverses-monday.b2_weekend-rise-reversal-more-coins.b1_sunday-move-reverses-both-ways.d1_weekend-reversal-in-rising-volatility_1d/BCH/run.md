# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 6 | -0.039232 | -3.31 |
| w8 | 3 | 0.184627 | 4.167 |
| w9 | 8 | -0.08971 | -8.567 |
| w10 | 10 | 0.036234 | 2.156 |
| w11 | 4 | 0.016721 | -8.453 |
| w12 | 9 | 0.10046 | 0.053 |
| w13 | 10 | 0.087891 | -16.716 |
| w14 | 5 | 0.086177 | -0.261 |
| w15 | 14 | 0.022119 | 24.524 |
| w16 | 8 | 0.180751 | 8.568 |
| w17 | 6 | 0.358134 | 8.331 |
| w18 | 12 | -0.048258 | 4.489 |
| w19 | 14 | -0.013856 | -0.501 |
| w20 | 10 | -0.019272 | -6.849 |
| w21 | 3 | 0.090363 | 1.67 |
| w22 | 12 | 0.172484 | 8.229 |
| w23 | 12 | 0.176673 | 14.421 |
| w24 | 10 | 0.014568 | -0.875 |
| w25 | 10 | 0.069407 | -0.177 |
| w26 | 9 | 0.127376 | 9.932 |
| w27 | 12 | -0.022426 | 0.165 |
| w28 | 12 | -0.090697 | -12.405 |
| w29 | 12 | -0.062319 | -2.286 |
| w30 | 15 | -0.002408 | -6.67 |
| w31 | 5 | 0.156387 | 3.877 |
| w32 | 10 | 0.146111 | 6.331 |

