# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 76 | 0.006339 | -6.672 |
| w21 | 25 | 0.156328 | 10.723 |
| w22 | 0 | None | 0.0 |
| w23 | 25 | 0.073662 | 4.385 |
| w24 | 57 | -0.075239 | 4.131 |
| w25 | 62 | -0.148802 | -33.793 |
| w26 | 63 | 0.086267 | 28.849 |
| w27 | 74 | 0.028752 | 41.274 |
| w28 | 75 | 0.084453 | -2.976 |
| w29 | 5 | 0.024815 | 2.338 |
| w30 | 41 | 0.004225 | -12.105 |
| w31 | 35 | 0.090557 | 3.501 |
| w32 | 39 | -0.005027 | 6.474 |

