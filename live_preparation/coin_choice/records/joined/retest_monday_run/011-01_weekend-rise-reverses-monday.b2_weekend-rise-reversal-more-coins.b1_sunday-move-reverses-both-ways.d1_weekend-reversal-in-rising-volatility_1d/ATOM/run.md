# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 11 | 0.034695 | 0.11 |
| w13 | 11 | 0.08903 | -0.657 |
| w14 | 7 | 0.062601 | 8.257 |
| w15 | 4 | -0.002028 | -1.677 |
| w16 | 15 | -0.06105 | -8.065 |
| w17 | 6 | 0.041115 | -0.868 |
| w18 | 7 | 0.129278 | 33.108 |
| w19 | 14 | 0.030987 | 2.336 |
| w20 | 7 | -0.064379 | -7.103 |
| w21 | 10 | 0.101626 | 0.641 |
| w22 | 9 | 0.159272 | 6.389 |
| w23 | 7 | -0.009334 | -0.912 |
| w24 | 16 | 0.238917 | 33.781 |
| w25 | 8 | 0.040492 | 5.417 |
| w26 | 9 | 0.056559 | -3.061 |
| w27 | 13 | 0.046809 | -3.372 |
| w28 | 6 | -0.053936 | -4.456 |
| w29 | 3 | 0.004888 | -0.915 |
| w30 | 8 | -0.091132 | 0.952 |
| w31 | 10 | -0.00173 | -12.558 |
| w32 | 14 | 0.052969 | -5.697 |

