# Backtest of 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d1_weekend-reversal-in-rising-volatility_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 7 | -0.071596 | -5.537 |
| w17 | 8 | 0.261243 | 10.734 |
| w18 | 7 | 0.05023 | 13.073 |
| w19 | 5 | -0.015866 | -3.327 |
| w20 | 5 | -0.124634 | -6.22 |
| w21 | 7 | 0.057664 | -6.275 |
| w22 | 11 | 0.079125 | 10.805 |
| w23 | 6 | 0.13099 | 2.895 |
| w24 | 15 | 0.058662 | 12.737 |
| w25 | 13 | 0.096399 | 13.683 |
| w26 | 11 | 0.051984 | 4.423 |
| w27 | 13 | -0.012386 | 0.562 |
| w28 | 7 | -0.016516 | -6.562 |
| w29 | 6 | -0.045571 | 3.544 |
| w30 | 10 | -0.071794 | -1.884 |
| w31 | 12 | -0.056357 | -10.963 |
| w32 | 14 | 0.047298 | 0.549 |

