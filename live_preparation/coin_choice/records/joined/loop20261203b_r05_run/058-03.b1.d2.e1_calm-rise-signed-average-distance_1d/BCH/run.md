# Backtest of 058-03.b1.d2.e1_calm-rise-signed-average-distance_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r05_run/plans/058-03.b1.d2.e1_calm-rise-signed-average-distance_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 5 | 0.007 | -0.996 |
| w11 | 15 | 0.030719 | -4.722 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | 0.002578 | -4.696 |
| w14 | 3 | -0.037305 | -7.297 |
| w15 | 1 | 0.307701 | -2.733 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 16 | -0.039774 | -12.486 |
| w23 | 0 | None | 0.0 |
| w24 | 21 | -0.138066 | -24.758 |
| w25 | 3 | -0.122133 | -8.241 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.017978 | -2.957 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.183861 | 10.534 |
| w30 | 16 | -0.047706 | -24.675 |
| w31 | 1 | 0.165335 | 3.631 |
| w32 | 0 | None | 0.0 |

