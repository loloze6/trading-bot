# Backtest of 058-03.b1.d2.e1_calm-rise-signed-average-distance_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r05_run/plans/058-03.b1.d2.e1_calm-rise-signed-average-distance_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 3 | -0.12769 | -7.326 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 5 | -0.035365 | -3.991 |
| w15 | 9 | 0.169815 | 219.789 |
| w16 | 0 | None | 0.0 |
| w17 | 2 | -0.083749 | -1.014 |
| w18 | 14 | 0.000262 | 7.873 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 5 | -0.10994 | 4.948 |
| w22 | 3 | -0.034228 | -2.535 |
| w23 | 21 | -0.044308 | -72.553 |
| w24 | 10 | -0.222675 | -10.594 |
| w25 | 1 | -8.2e-05 | -1.539 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.171217 | -3.239 |
| w30 | 14 | -0.042156 | -18.427 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

