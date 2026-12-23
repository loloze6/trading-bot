# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 5 | 0.058901 | -2.719 |
| w10 | 2 | 0.071977 | 3.903 |
| w11 | 3 | 0.12686 | 0.667 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.039414 | 4.928 |
| w14 | 0 | -0.03581 | 0.0 |
| w15 | 2 | -0.123299 | 47.896 |
| w16 | 4 | -0.106114 | 10.358 |
| w17 | 2 | 0.014139 | 4.34 |
| w18 | 2 | -0.075874 | -0.403 |
| w19 | 4 | 0.001211 | -21.516 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.012663 | 5.699 |
| w23 | 2 | 0.001193 | -0.744 |
| w24 | 8 | -0.099971 | 5.3 |
| w25 | 2 | 0.094667 | 14.662 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.039751 | 50.184 |
| w28 | 2 | 0.03957 | -0.993 |
| w29 | 2 | 0.059055 | -10.968 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.07484 | -0.216 |
| w32 | 0 | None | 0.0 |

