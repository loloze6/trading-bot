# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 13 | 0.063439 | 6.016 |
| w11 | 16 | -0.200526 | -24.031 |
| w12 | 13 | -0.061294 | -7.23 |
| w13 | 16 | 0.043208 | 1.123 |
| w14 | 17 | 0.22316 | 24.785 |
| w15 | 14 | -0.026147 | -6.529 |
| w16 | 12 | 0.056514 | 7.967 |
| w17 | 15 | 0.049439 | 8.938 |
| w18 | 14 | -0.150629 | -18.479 |
| w19 | 14 | 0.129201 | 11.624 |
| w20 | 15 | -0.021827 | -1.8 |
| w21 | 16 | -0.014467 | -1.304 |
| w22 | 15 | -0.002923 | -2.081 |
| w23 | 14 | -0.022999 | -4.127 |
| w24 | 15 | 0.045776 | 1.456 |
| w25 | 15 | 0.109751 | 9.831 |
| w26 | 16 | -0.071227 | -13.071 |
| w27 | 16 | 0.07679 | 7.791 |
| w28 | 13 | -0.063807 | -10.468 |
| w29 | 17 | 0.105729 | 10.622 |
| w30 | 16 | -0.054311 | -7.034 |
| w31 | 16 | 0.068727 | 3.572 |
| w32 | 15 | 0.086474 | 6.887 |

