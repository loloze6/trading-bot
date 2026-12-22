# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 48 | 0.248929 | 33.351 |
| w18 | 29 | 0.148979 | 38.069 |
| w19 | 0 | None | 0.0 |
| w20 | 32 | -0.185661 | -30.311 |
| w21 | 26 | -0.064577 | -12.698 |
| w22 | 43 | -0.160296 | -23.351 |
| w23 | 22 | 0.038141 | -6.719 |
| w24 | 37 | 0.02205 | 14.419 |
| w25 | 71 | -0.081332 | -21.761 |
| w26 | 43 | 0.033905 | -8.068 |
| w27 | 26 | 0.151361 | 69.618 |
| w28 | 83 | 0.022798 | -10.916 |
| w29 | 52 | 0.067538 | 8.439 |
| w30 | 23 | 0.082033 | 0.362 |
| w31 | 43 | -0.038678 | -8.914 |
| w32 | 0 | None | 0.0 |

