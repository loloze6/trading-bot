# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 6 | 0.109904 | 48.927 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | -0.121907 | -9.579 |
| w25 | 2 | 0.058089 | -3.455 |
| w26 | 0 | None | 0.0 |
| w27 | 15 | 0.086767 | 18.418 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.092474 | -6.346 |
| w30 | 11 | 0.194879 | 14.32 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.140313 | 43.152 |

