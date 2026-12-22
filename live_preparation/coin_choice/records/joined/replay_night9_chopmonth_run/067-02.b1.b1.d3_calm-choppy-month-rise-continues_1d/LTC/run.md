# Backtest of 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.054543 | 0.0 |
| w2 | 0 | 0.010883 | 0.0 |
| w3 | 1 | -0.160574 | -0.11 |
| w4 | 1 | -0.106288 | -10.557 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 4 | -0.039371 | 0.106 |
| w8 | 13 | -0.002639 | -4.154 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.042267 | 14.948 |
| w14 | 4 | 0.048544 | 14.385 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 25 | 0.016333 | 5.557 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 8 | -0.033049 | 7.756 |
| w22 | 11 | -0.290688 | -17.68 |
| w23 | 20 | -0.300202 | -24.061 |
| w24 | 9 | -0.16255 | -9.444 |
| w25 | 21 | 0.081196 | 38.725 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.013236 | 21.27 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | 0.10598 | 28.165 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.121229 | -13.376 |

