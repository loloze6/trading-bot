# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 9 | 0.069024 | 7.683 |
| w17 | 8 | 0.19527 | 16.866 |
| w18 | 15 | 0.1125 | 17.078 |
| w19 | 4 | -0.065226 | 0.496 |
| w20 | 12 | 0.196697 | 9.294 |
| w21 | 7 | 0.040186 | -1.561 |
| w22 | 9 | 0.140408 | 13.213 |
| w23 | 13 | 0.059146 | -0.614 |
| w24 | 8 | 0.258598 | 25.559 |
| w25 | 9 | -0.017796 | 2.792 |
| w26 | 8 | 0.004627 | -5.935 |
| w27 | 12 | 0.113946 | 20.612 |
| w28 | 11 | 0.078357 | 6.921 |
| w29 | 5 | -0.052935 | -1.985 |
| w30 | 7 | -0.071247 | 2.654 |
| w31 | 10 | -0.006117 | -8.816 |
| w32 | 14 | 0.158722 | 2.136 |

