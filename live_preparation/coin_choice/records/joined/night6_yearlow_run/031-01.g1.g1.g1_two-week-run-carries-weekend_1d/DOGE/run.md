# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 26 | 0.102297 | 2.534 |
| w15 | 25 | 0.110577 | 31.216 |
| w16 | 23 | 0.012991 | 42.551 |
| w17 | 20 | -0.046943 | 0.272 |
| w18 | 27 | -0.010057 | 0.543 |
| w19 | 23 | 0.039496 | 24.762 |
| w20 | 27 | 0.088409 | 1.142 |
| w21 | 24 | 0.217708 | 32.1 |
| w22 | 23 | 0.013241 | -2.843 |
| w23 | 26 | 0.028837 | 1.544 |
| w24 | 23 | -0.085449 | -1.363 |
| w25 | 22 | 0.021369 | 13.976 |
| w26 | 26 | -0.02439 | 2.792 |
| w27 | 25 | 0.073994 | 41.899 |
| w28 | 26 | -0.017974 | -2.956 |
| w29 | 22 | 0.065972 | 18.652 |
| w30 | 20 | 0.016926 | -11.574 |
| w31 | 23 | -0.039522 | -0.192 |
| w32 | 25 | -0.05325 | -15.732 |

