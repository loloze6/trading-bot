# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | -0.027082 | -5.561 |
| w22 | 19 | -0.023547 | 4.09 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.008638 | 0.486 |
| w25 | 18 | 0.134874 | 4.088 |
| w26 | 5 | 0.070315 | 1.48 |
| w27 | 1 | -0.111542 | -1.13 |
| w28 | 15 | -0.082108 | -12.875 |
| w29 | 4 | 0.061177 | 3.023 |
| w30 | 15 | -0.092862 | -11.447 |
| w31 | 1 | 0.099991 | 1.738 |
| w32 | 13 | -0.068414 | -5.323 |

