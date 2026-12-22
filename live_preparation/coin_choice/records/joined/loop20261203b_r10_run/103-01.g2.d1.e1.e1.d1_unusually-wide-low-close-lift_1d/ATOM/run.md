# Backtest of 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | 0.314988 | 21.364 |
| w16 | 3 | -0.117305 | -4.905 |
| w17 | 0 | None | 0.0 |
| w18 | 1 | -0.049551 | -3.804 |
| w19 | 36 | 0.102711 | -1.673 |
| w20 | 0 | None | 0.0 |
| w21 | 20 | 0.098344 | -1.805 |
| w22 | 36 | 0.03472 | 0.899 |
| w23 | 11 | 0.045436 | 2.053 |
| w24 | 12 | -0.040642 | 6.312 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | 0.02224 | 3.338 |
| w30 | 18 | 0.074404 | -2.284 |
| w31 | 0 | None | 0.0 |
| w32 | 15 | -0.08459 | -7.29 |

