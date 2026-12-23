# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 2 | -0.02919 | -2.023 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | 0.288888 | 0.0 |
| w23 | 0 | 0.059047 | 0.0 |
| w24 | 2 | 0.0793 | 3.667 |
| w25 | 3 | 0.14145 | 20.205 |
| w26 | 2 | -0.06554 | -1.443 |
| w27 | 4 | -0.019239 | 7.08 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.114618 | -4.608 |
| w30 | 2 | 0.124942 | 3.11 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.173244 | 12.536 |

