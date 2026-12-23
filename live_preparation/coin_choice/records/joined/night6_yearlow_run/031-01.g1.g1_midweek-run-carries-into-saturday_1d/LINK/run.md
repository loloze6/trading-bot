# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 14 | 0.054418 | 7.185 |
| w14 | 17 | 0.10855 | 15.823 |
| w15 | 14 | 0.086745 | 4.686 |
| w16 | 13 | -0.061893 | -7.004 |
| w17 | 15 | 0.043461 | 5.02 |
| w18 | 16 | 0.120829 | 11.225 |
| w19 | 15 | 0.138266 | 14.034 |
| w20 | 15 | -0.126821 | -11.747 |
| w21 | 14 | 0.025796 | 0.55 |
| w22 | 15 | 0.079971 | 7.28 |
| w23 | 17 | -0.03071 | -4.399 |
| w24 | 14 | -0.089263 | -9.508 |
| w25 | 15 | 0.079521 | 5.952 |
| w26 | 18 | -0.049709 | -7.892 |
| w27 | 17 | -0.010915 | -5.496 |
| w28 | 14 | -0.063211 | -6.003 |
| w29 | 17 | 0.150164 | 17.593 |
| w30 | 16 | -0.0367 | -4.219 |
| w31 | 15 | 0.082559 | 7.026 |
| w32 | 17 | 0.032459 | 2.677 |

