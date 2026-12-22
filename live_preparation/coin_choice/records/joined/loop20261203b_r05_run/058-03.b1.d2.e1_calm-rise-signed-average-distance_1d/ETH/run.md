# Backtest of 058-03.b1.d2.e1_calm-rise-signed-average-distance_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r05_run/plans/058-03.b1.d2.e1_calm-rise-signed-average-distance_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 9 | 0.1581 | 186.976 |
| w5 | 0 | None | 0.0 |
| w6 | 18 | 0.065309 | 45.719 |
| w7 | 10 | 0.028889 | 6.415 |
| w8 | 0 | 0.060666 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.023109 | -0.878 |
| w11 | 34 | 0.122255 | -24.67 |
| w12 | 0 | None | 0.0 |
| w13 | 5 | -0.083667 | -21.621 |
| w14 | 10 | 0.130032 | 68.146 |
| w15 | 4 | -0.022174 | -10.507 |
| w16 | 4 | 0.365894 | 51.314 |
| w17 | 0 | None | 0.0 |
| w18 | 22 | -0.09754 | 1.521 |
| w19 | 5 | 0.097894 | 16.784 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.108997 | 11.532 |
| w23 | 30 | -0.144523 | -12.515 |
| w24 | 9 | -0.069962 | 11.449 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.141305 | 3.265 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

