# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 6 | 0.006138 | 6.367 |
| w8 | 8 | 0.020316 | -2.222 |
| w9 | 6 | -0.014945 | 5.869 |
| w10 | 4 | 0.009229 | -0.393 |
| w11 | 8 | -0.003913 | 6.537 |
| w12 | 4 | 0.005633 | 8.547 |
| w13 | 10 | 0.020575 | 0.758 |
| w14 | 11 | -0.010435 | 20.155 |
| w15 | 8 | 0.081454 | 13.143 |
| w16 | 9 | -0.006402 | -16.026 |
| w17 | 0 | None | 0.0 |
| w18 | 5 | 0.030206 | -10.548 |
| w19 | 5 | 0.036369 | 14.938 |
| w20 | 4 | -0.032625 | 9.081 |
| w21 | 4 | -0.022611 | 11.655 |
| w22 | 4 | 0.030771 | 8.533 |
| w23 | 4 | -0.028235 | -2.855 |
| w24 | 4 | -0.002645 | -2.118 |
| w25 | 10 | 0.00861 | -16.234 |
| w26 | 12 | 0.029293 | 5.855 |
| w27 | 6 | 0.021398 | -0.175 |
| w28 | 9 | 0.082352 | -3.92 |
| w29 | 10 | -0.011546 | -10.87 |
| w30 | 6 | 0.010807 | -3.178 |
| w31 | 10 | -0.022364 | -17.425 |
| w32 | 4 | -0.00421 | 10.532 |

