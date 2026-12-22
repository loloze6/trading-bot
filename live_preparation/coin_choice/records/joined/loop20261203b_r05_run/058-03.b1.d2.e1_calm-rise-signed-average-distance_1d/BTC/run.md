# Backtest of 058-03.b1.d2.e1_calm-rise-signed-average-distance_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r05_run/plans/058-03.b1.d2.e1_calm-rise-signed-average-distance_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | 0.000437 | 8.032 |
| w2 | 15 | 0.11982 | 81.19 |
| w3 | 22 | 0.008038 | 114.418 |
| w4 | 3 | -0.035741 | -32.141 |
| w5 | 0 | None | 0.0 |
| w6 | 0 | None | 0.0 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 3 | -0.08594 | -1.584 |
| w11 | 9 | 0.157326 | 47.922 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.012756 | -6.51 |
| w14 | 17 | 0.0797 | -4.447 |
| w15 | 30 | 0.065092 | 200.416 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 14 | -0.068629 | -1.908 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 27 | -0.091279 | -32.424 |
| w23 | 26 | -0.029095 | -28.601 |
| w24 | 8 | -0.071104 | 26.58 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.051435 | 6.241 |
| w28 | 12 | -0.069392 | 7.447 |
| w29 | 26 | -0.028974 | -7.088 |
| w30 | 13 | -0.037933 | -28.39 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

