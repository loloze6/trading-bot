# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | 0.143693 | 4.451 |
| w17 | 0 | -0.045078 | 0.0 |
| w18 | 4 | -0.018827 | 1.139 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | -0.044799 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.077936 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | 0.096577 | 0.0 |
| w25 | 3 | 0.016525 | -1.006 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.237405 | 1.14 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.143706 | -0.607 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

