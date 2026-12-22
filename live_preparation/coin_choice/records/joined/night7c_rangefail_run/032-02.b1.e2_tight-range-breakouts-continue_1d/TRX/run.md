# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.001368 | 0.552 |
| w16 | 2 | -0.15736 | 3.674 |
| w17 | 2 | 0.013244 | 0.157 |
| w18 | 5 | -0.231458 | -6.777 |
| w19 | 2 | 0.031373 | -6.024 |
| w20 | 2 | -0.263611 | -2.524 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.09657 | 3.585 |
| w23 | 5 | 0.127361 | -7.549 |
| w24 | 4 | -0.022765 | 7.367 |
| w25 | 4 | 0.02569 | 5.393 |
| w26 | 5 | 0.163995 | 14.177 |
| w27 | 5 | -0.037965 | -5.852 |
| w28 | 1 | -0.036411 | -2.649 |
| w29 | 10 | -0.150671 | 4.235 |
| w30 | 0 | None | 0.0 |
| w31 | 8 | -0.114198 | -5.952 |
| w32 | 2 | 0.009867 | -4.719 |

