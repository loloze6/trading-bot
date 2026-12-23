# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 121 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 9 | 0.031439 | 28.089 |
| w15 | 2 | -0.087383 | -1.87 |
| w16 | 6 | -0.1126 | 0.15 |
| w17 | 2 | -0.028918 | -16.732 |
| w18 | 2 | -0.063547 | -4.49 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.024794 | -2.945 |
| w21 | 2 | -0.008126 | -6.34 |
| w22 | 3 | -0.237638 | -6.335 |
| w23 | 0 | -0.081803 | 0.0 |
| w24 | 3 | 0.117212 | 1.098 |
| w25 | 3 | -0.09258 | -1.322 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.034044 | 12.919 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.026789 | -0.1 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.029656 | 7.04 |

