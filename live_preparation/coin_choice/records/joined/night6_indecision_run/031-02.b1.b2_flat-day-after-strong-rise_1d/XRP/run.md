# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 6 | -0.015018 | 22.452 |
| w7 | 4 | 0.014152 | 10.993 |
| w8 | 0 | None | 0.0 |
| w9 | 5 | 0.032965 | -3.103 |
| w10 | 2 | 0.070633 | -1.724 |
| w11 | 1 | -0.24341 | -2.953 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.012441 | -0.11 |
| w14 | 2 | 0.309387 | 47.469 |
| w15 | 3 | 0.066199 | 144.849 |
| w16 | 8 | -0.038904 | 14.13 |
| w17 | 3 | -0.072598 | 0.489 |
| w18 | 7 | 0.03372 | -2.737 |
| w19 | 1 | -0.013688 | -1.345 |
| w20 | 4 | 0.143548 | 0.596 |
| w21 | 1 | -0.091958 | -0.527 |
| w22 | 4 | -0.070888 | 7.869 |
| w23 | 0 | None | 0.0 |
| w24 | 6 | -0.046177 | 36.62 |
| w25 | 6 | -0.124787 | -20.313 |
| w26 | 3 | 0.066542 | 3.511 |
| w27 | 5 | 0.106355 | 95.951 |
| w28 | 2 | 0.090229 | 2.078 |
| w29 | 1 | 0.082916 | 41.987 |
| w30 | 2 | 0.02596 | -12.046 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.063063 | -13.867 |

