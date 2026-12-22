# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.063424 | -0.338 |
| w18 | 2 | 0.186855 | -1.064 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | -0.125042 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.052615 | -0.663 |
| w23 | 0 | None | 0.0 |
| w24 | 7 | -0.218798 | 10.824 |
| w25 | 3 | -0.030507 | -1.429 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.06934 | 5.122 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.11948 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.100918 | -2.198 |

