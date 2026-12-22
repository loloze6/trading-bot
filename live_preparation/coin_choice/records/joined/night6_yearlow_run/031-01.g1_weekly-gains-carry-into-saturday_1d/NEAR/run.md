# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 8 | 0.114126 | 11.489 |
| w23 | 4 | 0.051724 | 1.123 |
| w24 | 8 | 0.117041 | 12.651 |
| w25 | 7 | 0.01836 | 3.886 |
| w26 | 5 | 0.027091 | 0.317 |
| w27 | 8 | 0.108121 | 10.109 |
| w28 | 6 | -0.057496 | -5.633 |
| w29 | 5 | 0.219832 | 17.926 |
| w30 | 5 | 0.067733 | 3.219 |
| w31 | 9 | 0.073477 | 2.43 |
| w32 | 5 | 0.068909 | 6.553 |

