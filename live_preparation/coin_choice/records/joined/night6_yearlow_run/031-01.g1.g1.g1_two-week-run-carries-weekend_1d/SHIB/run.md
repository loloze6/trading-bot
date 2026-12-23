# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 22 | 0.066362 | 17.763 |
| w21 | 27 | 0.037059 | -6.99 |
| w22 | 23 | 0.002423 | 5.498 |
| w23 | 25 | 0.241388 | 14.249 |
| w24 | 31 | 0.151707 | 17.75 |
| w25 | 25 | 0.119847 | 20.573 |
| w26 | 27 | -0.090216 | -2.219 |
| w27 | 25 | 0.030336 | 20.784 |
| w28 | 18 | 0.02172 | 3.05 |
| w29 | 25 | 0.024388 | 1.805 |
| w30 | 25 | -0.034769 | -16.21 |
| w31 | 25 | -0.015037 | 0.433 |
| w32 | 30 | -0.17161 | -30.059 |

