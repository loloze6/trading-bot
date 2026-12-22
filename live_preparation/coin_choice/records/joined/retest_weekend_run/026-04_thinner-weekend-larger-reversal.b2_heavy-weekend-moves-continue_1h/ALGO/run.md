# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 8 | 0.032601 | -3.598 |
| w15 | 8 | -0.018425 | 3.507 |
| w16 | 13 | 0.031747 | 11.395 |
| w17 | 9 | 0.023177 | -10.197 |
| w18 | 2 | -0.037979 | -0.861 |
| w19 | 5 | -0.008995 | 0.705 |
| w20 | 5 | 0.036845 | 2.144 |
| w21 | 0 | -0.014446 | 0.0 |
| w22 | 10 | 0.017424 | -0.4 |
| w23 | 2 | -0.004299 | -0.952 |
| w24 | 7 | -7.4e-05 | -12.279 |
| w25 | 8 | 0.053211 | -7.153 |
| w26 | 2 | 0.106498 | 1.993 |
| w27 | 8 | 0.005057 | 10.26 |
| w28 | 8 | 0.077618 | -11.569 |
| w29 | 6 | 0.011363 | -2.84 |
| w30 | 10 | -0.034716 | -0.581 |
| w31 | 6 | -0.030366 | -12.341 |
| w32 | 7 | 0.008456 | 5.899 |

