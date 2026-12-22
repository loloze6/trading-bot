# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 7 | 0.104018 | 4.591 |
| w15 | 6 | 0.117922 | 20.532 |
| w16 | 7 | 0.00917 | 37.821 |
| w17 | 5 | -0.04061 | -0.642 |
| w18 | 7 | 0.020907 | 0.216 |
| w19 | 5 | 0.067496 | 4.896 |
| w20 | 5 | 0.052391 | 1.204 |
| w21 | 6 | 0.348002 | 43.125 |
| w22 | 9 | 0.046109 | 2.786 |
| w23 | 7 | 0.04741 | 1.174 |
| w24 | 11 | -0.073972 | -3.447 |
| w25 | 6 | -0.040745 | -3.234 |
| w26 | 5 | 0.134627 | 7.678 |
| w27 | 8 | 0.052785 | 14.6 |
| w28 | 8 | 0.006135 | -2.123 |
| w29 | 6 | 0.231445 | 22.834 |
| w30 | 4 | 0.064626 | 1.885 |
| w31 | 6 | -0.051877 | -6.392 |
| w32 | 6 | 0.012777 | -0.831 |

