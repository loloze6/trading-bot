# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | -0.063618 | -4.391 |
| w11 | 3 | 0.023115 | 0.535 |
| w12 | 9 | -0.039898 | -17.97 |
| w13 | 1 | 0.001918 | 5.431 |
| w14 | 4 | 0.039671 | 5.957 |
| w15 | 29 | -0.002654 | -7.099 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | -0.037874 | -17.252 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | 0.024956 | 7.476 |
| w23 | 18 | 0.1612 | 55.804 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | -0.130271 | -12.386 |
| w27 | 2 | 0.106158 | 24.983 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.053945 | 3.884 |
| w30 | 21 | -0.08204 | -16.339 |
| w31 | 5 | 0.164973 | 2.574 |
| w32 | 0 | None | 0.0 |

