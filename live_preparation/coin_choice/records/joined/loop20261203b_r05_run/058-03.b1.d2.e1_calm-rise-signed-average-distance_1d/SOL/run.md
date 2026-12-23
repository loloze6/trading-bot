# Backtest of 058-03.b1.d2.e1_calm-rise-signed-average-distance_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r05_run/plans/058-03.b1.d2.e1_calm-rise-signed-average-distance_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 1 | None | -0.006 |
| w23 | 9 | 0.001963 | -1.244 |
| w24 | 3 | 0.202171 | 123.372 |
| w25 | 0 | None | 0.0 |
| w26 | 1 | 0.160639 | -1.633 |
| w27 | 11 | 0.084749 | 36.147 |
| w28 | 12 | -0.015443 | -16.367 |
| w29 | 1 | -0.123709 | -1.587 |
| w30 | 12 | -0.026365 | -10.774 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

