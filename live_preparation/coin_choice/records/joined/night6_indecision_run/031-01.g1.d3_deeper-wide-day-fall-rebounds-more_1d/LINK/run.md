# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 2 | 0.182348 | 11.679 |
| w14 | 3 | 0.112077 | 11.52 |
| w15 | 4 | -0.006311 | -3.904 |
| w16 | 4 | 0.108305 | 11.605 |
| w17 | 3 | -0.01297 | -0.69 |
| w18 | 2 | -0.0435 | -5.241 |
| w19 | 4 | 0.088047 | 4.685 |
| w20 | 8 | -0.083452 | -10.667 |
| w21 | 6 | 0.254774 | 22.1 |
| w22 | 6 | 0.061125 | 7.119 |
| w23 | 2 | 0.080069 | 6.261 |
| w24 | 2 | -0.074833 | -3.487 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.027796 | -2.073 |
| w27 | 3 | -0.092501 | -8.34 |
| w28 | 4 | 0.050448 | 2.94 |
| w29 | 0 | None | 0.0 |
| w30 | 3 | 0.151286 | 7.872 |
| w31 | 3 | 0.202937 | 14.575 |
| w32 | 4 | 0.04046 | 2.783 |

