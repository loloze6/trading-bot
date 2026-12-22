# Backtest of 058-03.b1.d2.e1_calm-rise-signed-average-distance_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r05_run/plans/058-03.b1.d2.e1_calm-rise-signed-average-distance_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.100345 | 0.0 |
| w2 | 0 | 0.022015 | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 0 | None | 0.0 |
| w5 | 0 | None | 0.0 |
| w6 | 5 | -0.067148 | -2.668 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | 0.034434 | -5.575 |
| w14 | 4 | -0.12832 | -4.052 |
| w15 | 1 | 0.14834 | -6.112 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 4 | 0.037871 | 12.733 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 4 | -0.006748 | -3.706 |
| w22 | 27 | 0.13009 | 7.389 |
| w23 | 6 | 0.006447 | -20.828 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | -0.106312 | 13.755 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.105689 | -12.194 |
| w30 | 14 | -0.17637 | -29.775 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

