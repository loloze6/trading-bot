# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | 0.156182 | 6.783 |
| w17 | 3 | 0.041556 | 2.125 |
| w18 | 5 | 0.045909 | 4.76 |
| w19 | 4 | 0.106786 | 5.972 |
| w20 | 4 | -0.064614 | -6.984 |
| w21 | 5 | 0.104645 | -1.267 |
| w22 | 4 | 0.013491 | 1.554 |
| w23 | 3 | 0.271761 | 19.99 |
| w24 | 4 | -0.064786 | -5.551 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | -0.130702 | -9.681 |
| w27 | 2 | -0.087671 | -4.787 |
| w28 | 7 | 0.087284 | 9.009 |
| w29 | 3 | -0.034814 | -2.906 |
| w30 | 2 | -0.061423 | -4.004 |
| w31 | 3 | 0.208272 | 9.365 |
| w32 | 5 | -0.031287 | -3.622 |

