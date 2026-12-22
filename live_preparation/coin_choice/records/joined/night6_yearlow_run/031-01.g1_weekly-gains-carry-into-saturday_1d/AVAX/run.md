# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.065266 | 1.935 |
| w21 | 7 | -0.001715 | -1.836 |
| w22 | 11 | -0.046918 | -2.296 |
| w23 | 2 | -0.016052 | -1.822 |
| w24 | 10 | 0.135944 | 22.128 |
| w25 | 5 | -0.021344 | -2.327 |
| w26 | 7 | 0.093348 | 4.486 |
| w27 | 9 | -0.02317 | 0.498 |
| w28 | 8 | 0.074722 | 2.858 |
| w29 | 5 | 0.188696 | 14.002 |
| w30 | 6 | -0.001733 | -1.621 |
| w31 | 6 | -0.021387 | -4.145 |
| w32 | 6 | -0.092245 | -8.427 |

