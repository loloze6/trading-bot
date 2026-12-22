# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 3 | 0.033564 | 4.141 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.058734 | 11.352 |
| w14 | 1 | 0.217044 | 56.686 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | 0.018548 | 2.467 |
| w18 | 26 | -0.020406 | 1.916 |
| w19 | 4 | -0.052556 | 4.011 |
| w20 | 0 | None | 0.0 |
| w21 | 10 | -0.003417 | -5.26 |
| w22 | 30 | -0.061202 | 4.053 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.12726 | 27.265 |
| w25 | 17 | 0.100852 | 40.996 |
| w26 | 1 | 0.012526 | 3.629 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.11102 | 31.56 |
| w30 | 14 | -0.059635 | -10.285 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.052041 | -5.967 |

