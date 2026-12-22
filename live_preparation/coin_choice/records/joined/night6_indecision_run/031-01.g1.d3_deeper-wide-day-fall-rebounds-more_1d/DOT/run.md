# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | 0.054279 | 4.829 |
| w17 | 5 | 0.050094 | 8.679 |
| w18 | 3 | -0.017434 | -1.957 |
| w19 | 6 | 0.043964 | 1.505 |
| w20 | 6 | 0.056746 | 2.152 |
| w21 | 6 | 0.203416 | 12.869 |
| w22 | 6 | 0.015479 | 1.134 |
| w23 | 1 | None | -0.42 |
| w24 | 1 | -0.079599 | -4.162 |
| w25 | 1 | 0.072774 | 2.495 |
| w26 | 1 | -0.103599 | -8.059 |
| w27 | 6 | 0.025994 | 1.287 |
| w28 | 5 | -0.022703 | -5.775 |
| w29 | 6 | -0.002489 | -2.646 |
| w30 | 3 | -0.004697 | -1.485 |
| w31 | 2 | 0.116217 | 6.922 |
| w32 | 4 | 0.094478 | 3.738 |

