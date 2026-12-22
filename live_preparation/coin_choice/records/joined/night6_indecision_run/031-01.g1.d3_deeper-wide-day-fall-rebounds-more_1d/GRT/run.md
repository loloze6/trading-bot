# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 2 | -0.005873 | -0.207 |
| w18 | 3 | 0.225098 | 16.133 |
| w19 | 7 | 0.104819 | 5.511 |
| w20 | 5 | -0.010191 | -1.676 |
| w21 | 7 | 0.091707 | 2.427 |
| w22 | 5 | -0.030972 | -0.68 |
| w23 | 5 | -0.073183 | -7.547 |
| w24 | 7 | 0.004952 | 3.318 |
| w25 | 4 | 0.061246 | 2.959 |
| w26 | 4 | -0.037989 | -4.874 |
| w27 | 2 | -0.154525 | -8.901 |
| w28 | 7 | 0.002849 | -5.242 |
| w29 | 3 | 0.115688 | 8.555 |
| w30 | 5 | 0.052744 | 1.558 |
| w31 | 3 | 0.159152 | 6.334 |
| w32 | 3 | 0.031139 | -0.003 |

