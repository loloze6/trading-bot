# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 12 | 0.04282 | 1.021 |
| w16 | 20 | 0.150736 | 19.376 |
| w17 | 12 | 0.104344 | 7.538 |
| w18 | 13 | 0.178288 | 12.93 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.000801 | -1.245 |
| w21 | 10 | 0.279856 | 14.137 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.00832 | 0.76 |
| w25 | 32 | -0.07189 | -17.03 |
| w26 | 0 | None | 0.0 |
| w27 | 21 | -0.087584 | -6.918 |
| w28 | 19 | 0.034804 | -1.21 |
| w29 | 0 | None | 0.0 |
| w30 | 16 | 0.067325 | 0.206 |
| w31 | 2 | -0.037729 | -1.36 |
| w32 | 6 | -0.107213 | -6.122 |

