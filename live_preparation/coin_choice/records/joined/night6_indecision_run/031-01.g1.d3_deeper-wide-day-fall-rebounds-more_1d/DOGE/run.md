# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 2 | 0.02662 | 3.194 |
| w15 | 3 | 0.089567 | 1.86 |
| w16 | 3 | 0.032007 | 4.258 |
| w17 | 4 | 0.063344 | 4.226 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.0725 | 4.411 |
| w20 | 6 | -0.077953 | -12.512 |
| w21 | 6 | 0.059719 | 6.815 |
| w22 | 5 | 0.147352 | 12.226 |
| w23 | 1 | -0.279435 | -12.114 |
| w24 | 2 | 0.017686 | 2.536 |
| w25 | 1 | 0.032436 | 2.629 |
| w26 | 1 | 0.011935 | 0.355 |
| w27 | 3 | -0.031258 | -2.86 |
| w28 | 7 | 0.044713 | 1.956 |
| w29 | 4 | 0.090942 | 8.311 |
| w30 | 1 | -0.065003 | -1.391 |
| w31 | 3 | 0.172354 | 9.853 |
| w32 | 4 | 0.048328 | 2.018 |

