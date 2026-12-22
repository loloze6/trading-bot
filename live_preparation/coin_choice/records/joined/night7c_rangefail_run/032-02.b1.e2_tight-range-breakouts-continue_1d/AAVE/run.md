# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.156359 | 0.508 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | -0.025624 | 0.0 |
| w20 | 0 | -0.049616 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.154596 | 4.531 |
| w23 | 0 | -0.060395 | 0.0 |
| w24 | 5 | -0.045667 | -0.085 |
| w25 | 0 | 0.034832 | 0.0 |
| w26 | 4 | 0.182594 | -1.792 |
| w27 | 7 | -0.042083 | 2.788 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.007082 | -2.99 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.108249 | 0.363 |

