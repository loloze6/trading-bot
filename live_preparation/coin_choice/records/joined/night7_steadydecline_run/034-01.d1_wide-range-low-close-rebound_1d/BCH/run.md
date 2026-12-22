# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 31 | -0.083405 | -25.769 |
| w10 | 33 | 0.00215 | 4.436 |
| w11 | 26 | 0.026984 | 2.293 |
| w12 | 28 | 0.042961 | 0.166 |
| w13 | 69 | 0.034445 | 15.541 |
| w14 | 4 | 0.030748 | 1.185 |
| w15 | 48 | 0.032611 | -1.385 |
| w16 | 77 | -0.12064 | 7.105 |
| w17 | 41 | 0.202862 | 28.576 |
| w18 | 0 | None | 0.0 |
| w19 | 6 | 0.046283 | 0.89 |
| w20 | 78 | 0.011071 | -23.705 |
| w21 | 47 | 0.309549 | 34.579 |
| w22 | 0 | None | 0.0 |
| w23 | 35 | 0.163995 | 53.19 |
| w24 | 54 | 0.081956 | 19.327 |
| w25 | 71 | 0.031834 | 12.171 |
| w26 | 57 | 0.026022 | -7.27 |
| w27 | 55 | 0.090203 | 18.922 |
| w28 | 49 | -0.109774 | -20.068 |
| w29 | 6 | 0.007332 | 0.879 |
| w30 | 41 | 0.086488 | 8.439 |
| w31 | 26 | 0.112844 | 7.697 |
| w32 | 36 | -0.076149 | -25.985 |

