# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 26 | -0.113434 | -18.231 |
| w13 | 21 | -0.033597 | -3.449 |
| w14 | 30 | 0.046197 | 17.976 |
| w15 | 23 | 0.035635 | -6.387 |
| w16 | 20 | -0.022212 | 0.438 |
| w17 | 26 | 0.176562 | 17.011 |
| w18 | 27 | -0.108899 | -9.205 |
| w19 | 23 | 0.042466 | 13.268 |
| w20 | 19 | 0.013663 | -10.487 |
| w21 | 26 | 0.013306 | -6.882 |
| w22 | 21 | -0.018313 | 2.493 |
| w23 | 23 | 0.073872 | -1.394 |
| w24 | 28 | 0.0452 | 11.431 |
| w25 | 23 | 0.107451 | 10.413 |
| w26 | 22 | -0.069806 | 4.87 |
| w27 | 24 | 0.146416 | 19.059 |
| w28 | 23 | -0.014882 | 2.733 |
| w29 | 25 | 0.055958 | 4.435 |
| w30 | 27 | -0.114218 | -17.611 |
| w31 | 22 | 0.05569 | 1.135 |
| w32 | 21 | 0.02694 | -17.862 |

