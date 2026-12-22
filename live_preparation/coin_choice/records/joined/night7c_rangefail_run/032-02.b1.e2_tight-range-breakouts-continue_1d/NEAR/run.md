# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | -0.010863 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.092708 | 0.0 |
| w25 | 2 | 0.009026 | 14.014 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.151614 | 2.328 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.115732 | 0.0 |
| w30 | 1 | -0.026216 | -3.812 |
| w31 | 0 | None | 0.0 |
| w32 | 5 | 0.232181 | 13.651 |

