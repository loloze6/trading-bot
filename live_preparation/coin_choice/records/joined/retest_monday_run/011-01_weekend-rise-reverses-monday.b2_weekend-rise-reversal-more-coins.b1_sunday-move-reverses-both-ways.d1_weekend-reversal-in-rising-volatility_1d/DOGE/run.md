# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 3 | -0.207625 | -3.272 |
| w15 | 8 | 0.151834 | 36.576 |
| w16 | 12 | -0.015262 | -0.202 |
| w17 | 3 | 0.105316 | 2.051 |
| w18 | 4 | -0.007521 | 0.261 |
| w19 | 7 | 0.143485 | 2.696 |
| w20 | 9 | -6.9e-05 | -2.425 |
| w21 | 7 | 0.019221 | -8.176 |
| w22 | 11 | 0.242729 | 9.844 |
| w23 | 5 | 0.001395 | -5.888 |
| w24 | 10 | -0.266776 | -19.184 |
| w25 | 12 | -0.001426 | 9.279 |
| w26 | 9 | 0.083613 | 8.544 |
| w27 | 4 | -0.282476 | -16.416 |
| w28 | 8 | 0.133409 | 9.107 |
| w29 | 10 | -0.000609 | 8.038 |
| w30 | 5 | -0.054222 | 3.896 |
| w31 | 9 | -0.075235 | -9.546 |
| w32 | 11 | 0.054392 | 8.121 |

