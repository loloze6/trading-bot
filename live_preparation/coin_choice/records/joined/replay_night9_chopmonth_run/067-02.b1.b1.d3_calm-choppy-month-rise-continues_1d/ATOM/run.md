# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 6 | -0.161502 | -21.489 |
| w16 | 4 | -0.072712 | -2.732 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | -0.049121 | 26.237 |
| w19 | 32 | -0.067872 | -0.115 |
| w20 | 0 | None | 0.0 |
| w21 | 34 | -0.177975 | -22.534 |
| w22 | 20 | 0.069957 | 20.54 |
| w23 | 10 | -0.043381 | 2.832 |
| w24 | 5 | -0.022336 | 4.911 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.145797 | -14.344 |
| w30 | 18 | -0.069212 | 21.185 |
| w31 | 0 | None | 0.0 |
| w32 | 16 | -0.051128 | -23.442 |

