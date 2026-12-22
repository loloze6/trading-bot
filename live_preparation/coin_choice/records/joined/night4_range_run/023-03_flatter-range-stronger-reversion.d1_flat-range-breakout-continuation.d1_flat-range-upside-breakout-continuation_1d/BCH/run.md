# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 22 | 0.148889 | 17.049 |
| w8 | 16 | -0.051919 | -11.552 |
| w9 | 29 | -0.095056 | -18.334 |
| w10 | 28 | -0.020828 | 5.537 |
| w11 | 29 | 0.009267 | -5.517 |
| w12 | 25 | 0.02431 | 19.257 |
| w13 | 26 | 0.009469 | 38.576 |
| w14 | 32 | -0.166139 | -6.909 |
| w15 | 31 | -0.04416 | -5.032 |
| w16 | 28 | 0.14545 | 66.13 |
| w17 | 24 | 0.09221 | 21.44 |
| w18 | 23 | 0.016801 | -5.737 |
| w19 | 22 | 0.044565 | -4.433 |
| w20 | 30 | 0.150659 | -19.32 |
| w21 | 32 | -0.161386 | -39.363 |
| w22 | 37 | -0.110765 | 2.084 |
| w23 | 16 | 0.189585 | 29.587 |
| w24 | 33 | -0.125589 | -13.745 |
| w25 | 24 | -0.151156 | -2.242 |
| w26 | 25 | -0.036253 | -11.256 |
| w27 | 45 | -0.069399 | 2.477 |
| w28 | 17 | -0.073506 | -11.139 |
| w29 | 55 | -0.109078 | -1.979 |
| w30 | 44 | -0.097059 | -17.322 |
| w31 | 26 | -0.1126 | -21.192 |
| w32 | 31 | 0.143576 | 11.71 |

