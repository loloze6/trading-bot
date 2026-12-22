# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 6 | 0.011122 | 9.682 |
| w21 | 9 | -0.044635 | 4.09 |
| w22 | 12 | -0.02521 | 24.608 |
| w23 | 13 | 0.048864 | -9.072 |
| w24 | 8 | -0.034834 | -3.046 |
| w25 | 15 | -0.009481 | -8.604 |
| w26 | 9 | -0.024484 | -4.39 |
| w27 | 13 | -0.065851 | -7.594 |
| w28 | 19 | 0.056254 | 21.651 |
| w29 | 16 | 0.048067 | 13.096 |
| w30 | 11 | -0.015059 | 2.165 |
| w31 | 15 | -0.021487 | -14.419 |
| w32 | 3 | 0.052654 | -2.581 |

