# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 10 | -0.124889 | -11.07 |
| w24 | 6 | 0.054 | 1.779 |
| w25 | 24 | -0.040733 | 1.299 |
| w26 | 2 | 0.00772 | -0.595 |
| w27 | 18 | -0.048861 | -2.327 |
| w28 | 1 | 0.1354 | 1.378 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.015423 | -3.494 |
| w31 | 8 | -0.006028 | -0.957 |
| w32 | 14 | -0.044161 | -6.551 |

