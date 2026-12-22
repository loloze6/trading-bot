# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 10 | -0.097216 | -6.357 |
| w17 | 10 | -0.061524 | -6.762 |
| w18 | 9 | 0.096991 | 11.384 |
| w19 | 6 | 0.126196 | 5.219 |
| w20 | 7 | -0.034926 | -3.943 |
| w21 | 8 | 0.016366 | -2.753 |
| w22 | 9 | -0.024895 | -1.581 |
| w23 | 7 | -0.048563 | -5.91 |
| w24 | 10 | -0.028842 | -2.023 |
| w25 | 7 | 0.034654 | 0.3 |
| w26 | 8 | -0.056804 | -5.616 |
| w27 | 11 | 0.013436 | 6.148 |
| w28 | 7 | -0.022684 | -0.852 |
| w29 | 8 | -0.015173 | -2.383 |
| w30 | 5 | 0.032481 | 0.493 |
| w31 | 6 | -0.038782 | -4.838 |
| w32 | 6 | -0.031125 | -3.816 |

