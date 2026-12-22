# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | -0.023892 | 0.0 |
| w8 | 0 | -0.050719 | 0.0 |
| w9 | 0 | -0.014692 | 0.0 |
| w10 | 5 | 0.071171 | 23.488 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.086974 | 0.0 |
| w14 | 2 | 0.077097 | 2.645 |
| w15 | 2 | -0.078763 | -0.892 |
| w16 | 6 | 0.097344 | 0.542 |
| w17 | 4 | 0.037366 | -0.427 |
| w18 | 2 | -0.220939 | -5.114 |
| w19 | 2 | -0.066768 | -0.025 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 3 | 0.088771 | 0.822 |
| w23 | 0 | 0.033098 | 0.0 |
| w24 | 1 | -0.123381 | -3.201 |
| w25 | 2 | 0.004841 | 1.318 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | 0.054206 | 1.755 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.258577 | 0.916 |
| w30 | 1 | -0.129015 | -0.881 |
| w31 | 1 | -0.058584 | -1.286 |
| w32 | 1 | -0.080257 | -1.623 |

