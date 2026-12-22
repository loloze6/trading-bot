# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | 0.064581 | 1.672 |
| w23 | 11 | -0.078488 | -4.724 |
| w24 | 6 | 0.011466 | -7.495 |
| w25 | 1 | -0.020982 | -1.052 |
| w26 | 6 | 0.074964 | 5.213 |
| w27 | 3 | 0.048545 | 0.979 |
| w28 | 13 | -0.073371 | -6.694 |
| w29 | 4 | -0.051981 | -2.077 |
| w30 | 14 | -0.116461 | -12.921 |
| w31 | 13 | -0.04401 | -3.859 |
| w32 | 5 | 0.11437 | 5.465 |

