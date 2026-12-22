# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 121 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.096126 | 2.909 |
| w14 | 4 | -0.078226 | 15.739 |
| w15 | 3 | 0.101355 | 4.267 |
| w16 | 4 | 0.243769 | 22.871 |
| w17 | 7 | 0.02495 | 0.398 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.013914 | -4.217 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.03627 | -2.367 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.028156 | 14.453 |
| w25 | 2 | -0.087791 | 1.12 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.328891 | 14.664 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.102311 | -1.658 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.019185 | -1.729 |

