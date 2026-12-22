# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 23 | 0.025058 | -4.066 |
| w9 | 19 | 0.054616 | 16.536 |
| w10 | 23 | -0.023525 | -1.295 |
| w11 | 28 | -0.067658 | -4.297 |
| w12 | 22 | -0.030432 | -0.104 |
| w13 | 21 | 0.004819 | -1.214 |
| w14 | 31 | 0.058953 | -0.107 |
| w15 | 23 | 0.081084 | 5.103 |
| w16 | 21 | 0.028599 | -0.914 |
| w17 | 22 | 0.082837 | 2.514 |
| w18 | 26 | 0.090306 | 0.453 |
| w19 | 28 | 0.080936 | 17.515 |
| w20 | 26 | -0.03865 | -10.45 |
| w21 | 24 | 0.043921 | -5.49 |
| w22 | 24 | -0.046624 | -4.426 |
| w23 | 22 | -0.062624 | -16.623 |
| w24 | 27 | 0.021591 | -2.261 |
| w25 | 25 | 0.121927 | 9.512 |
| w26 | 23 | -0.006512 | 0.812 |
| w27 | 27 | 0.396503 | 93.992 |
| w28 | 19 | -0.062928 | -2.76 |
| w29 | 27 | 0.093495 | 25.777 |
| w30 | 21 | -0.061875 | -18.675 |
| w31 | 22 | 0.00959 | 1.703 |
| w32 | 28 | -0.102935 | -14.975 |

