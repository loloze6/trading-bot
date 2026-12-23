# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.107037 | 4.137 |
| w21 | 7 | 0.194249 | 10.358 |
| w22 | 9 | 0.089442 | 5.943 |
| w23 | 6 | 0.15199 | 8.323 |
| w24 | 5 | 0.102386 | 11.174 |
| w25 | 6 | 0.184335 | 23.012 |
| w26 | 6 | 0.078332 | 2.315 |
| w27 | 7 | 0.044656 | 4.018 |
| w28 | 8 | -0.03898 | -4.958 |
| w29 | 6 | 0.221891 | 16.676 |
| w30 | 5 | 0.024717 | -0.693 |
| w31 | 7 | -0.02999 | -6.376 |
| w32 | 5 | -0.087925 | -7.638 |

