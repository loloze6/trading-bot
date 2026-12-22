# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 8 | -0.115697 | -6.267 |
| w9 | 9 | 0.099705 | 10.881 |
| w10 | 9 | 0.123908 | 3.1 |
| w11 | 8 | 0.013158 | 4.527 |
| w12 | 3 | -0.049304 | -4.201 |
| w13 | 18 | 0.177947 | 18.12 |
| w14 | 5 | 0.023948 | 5.333 |
| w15 | 12 | 0.172672 | 62.001 |
| w16 | 8 | -0.06239 | -1.928 |
| w17 | 9 | 0.200053 | 4.486 |
| w18 | 6 | -0.14225 | 6.966 |
| w19 | 8 | -0.176516 | -8.515 |
| w20 | 4 | -0.024904 | -8.499 |
| w21 | 9 | 0.068036 | 11.566 |
| w22 | 15 | 0.111173 | -6.993 |
| w23 | 8 | 0.024316 | -6.664 |
| w24 | 10 | -0.087117 | -0.034 |
| w25 | 12 | 0.234941 | 4.756 |
| w26 | 11 | 0.076862 | 5.834 |
| w27 | 10 | 0.107926 | -31.375 |
| w28 | 4 | 0.216626 | 12.9 |
| w29 | 6 | 0.092249 | 7.018 |
| w30 | 8 | -0.075351 | 2.312 |
| w31 | 10 | 0.025882 | -3.069 |
| w32 | 7 | 0.063177 | 10.468 |

