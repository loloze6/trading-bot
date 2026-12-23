# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 25 | 0.052874 | 9.929 |
| w14 | 26 | 0.122267 | 44.166 |
| w15 | 24 | 0.066906 | -5.553 |
| w16 | 27 | 0.050213 | 5.277 |
| w17 | 24 | 0.020476 | -3.393 |
| w18 | 26 | 0.021368 | -1.33 |
| w19 | 24 | 0.064916 | 15.88 |
| w20 | 25 | -0.083047 | -11.492 |
| w21 | 22 | -0.019846 | -7.92 |
| w22 | 23 | -0.016487 | -3.491 |
| w23 | 20 | 0.067188 | 9.957 |
| w24 | 28 | -0.01349 | 5.744 |
| w25 | 23 | 0.10849 | 11.053 |
| w26 | 28 | 0.036547 | 9.278 |
| w27 | 28 | 0.002651 | 1.932 |
| w28 | 21 | -0.030824 | -12.233 |
| w29 | 28 | 0.04041 | 26.847 |
| w30 | 25 | -0.039632 | -13.379 |
| w31 | 21 | 0.020623 | 6.091 |
| w32 | 28 | -0.065611 | -18.918 |

