# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 12 | -0.04828 | 0.316 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.119512 | 30.948 |
| w14 | 0 | None | 0.0 |
| w15 | 17 | -0.015178 | 38.333 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 42 | -0.048936 | -18.926 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 7 | 0.019465 | 6.814 |
| w23 | 28 | -0.024131 | 14.635 |
| w24 | 8 | -0.044497 | -2.22 |
| w25 | 15 | 0.023232 | 25.254 |
| w26 | 0 | None | 0.0 |
| w27 | 1 | 0.072545 | 56.103 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.05034 | 15.924 |
| w30 | 7 | 0.068977 | 10.647 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.488624 | -0.839 |

