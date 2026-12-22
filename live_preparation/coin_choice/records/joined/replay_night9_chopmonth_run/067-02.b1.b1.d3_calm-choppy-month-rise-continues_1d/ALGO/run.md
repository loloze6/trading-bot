# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 6 | 0.126065 | 48.577 |
| w19 | 10 | -0.030096 | 19.407 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.315254 | -31.303 |
| w22 | 8 | 0.06805 | 1.921 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | -0.016572 | 12.173 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.180135 | 51.429 |
| w28 | 0 | None | 0.0 |
| w29 | 12 | -0.013364 | -1.292 |
| w30 | 19 | -0.10516 | -4.907 |
| w31 | 0 | None | 0.0 |
| w32 | 28 | -0.086654 | -14.214 |

