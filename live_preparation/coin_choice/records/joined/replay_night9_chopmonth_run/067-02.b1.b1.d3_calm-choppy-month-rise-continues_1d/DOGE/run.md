# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | None | 0.0 |
| w18 | 16 | -0.107713 | -14.678 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | 0.587561 | 54.633 |
| w22 | 23 | -0.064086 | -13.397 |
| w23 | 20 | -0.058747 | -9.812 |
| w24 | 7 | -0.021969 | 5.932 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.046382 | 18.933 |
| w28 | 0 | None | 0.0 |
| w29 | 18 | -0.086458 | -8.141 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | -0.097654 | -12.722 |

