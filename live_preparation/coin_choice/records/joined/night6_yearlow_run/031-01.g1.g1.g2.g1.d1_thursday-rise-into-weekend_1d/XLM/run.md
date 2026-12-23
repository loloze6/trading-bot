# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | -0.083679 | -1.657 |
| w9 | 13 | 0.018513 | -1.751 |
| w10 | 11 | 0.107442 | 8.273 |
| w11 | 3 | -0.056865 | -3.802 |
| w12 | 5 | -0.194066 | -15.764 |
| w13 | 15 | 0.008435 | 0.458 |
| w14 | 11 | -0.058455 | 0.689 |
| w15 | 12 | 0.067239 | 17.066 |
| w16 | 12 | -0.05053 | 5.754 |
| w17 | 13 | 0.09719 | 12.598 |
| w18 | 7 | -0.082823 | 2.332 |
| w19 | 5 | -0.079394 | -3.239 |
| w20 | 10 | -0.034822 | -3.857 |
| w21 | 4 | 0.023892 | -1.44 |
| w22 | 12 | 0.114216 | 15.651 |
| w23 | 7 | -0.076135 | -3.072 |
| w24 | 10 | 0.040507 | 6.876 |
| w25 | 10 | -0.060286 | -7.462 |
| w26 | 3 | 0.079569 | 1.072 |
| w27 | 18 | 0.214741 | 169.153 |
| w28 | 6 | 0.001139 | 1.107 |
| w29 | 13 | 0.11903 | 27.693 |
| w30 | 4 | -0.340807 | -13.605 |
| w31 | 12 | -0.026136 | -7.704 |
| w32 | 11 | 0.266832 | 14.079 |

