# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 14 | 0.075748 | -9.575 |
| w18 | 16 | 0.007075 | 10.736 |
| w19 | 15 | 0.01099 | -6.14 |
| w20 | 8 | -0.040276 | 0.707 |
| w21 | 5 | -0.017417 | 8.552 |
| w22 | 14 | -0.031139 | 17.59 |
| w23 | 9 | -0.027697 | -6.321 |
| w24 | 11 | -0.043939 | 7.534 |
| w25 | 22 | 0.096602 | -10.387 |
| w26 | 17 | -0.018687 | -8.7 |
| w27 | 17 | 0.004616 | 18.123 |
| w28 | 10 | -0.024663 | 5.18 |
| w29 | 24 | 0.002712 | 7.72 |
| w30 | 13 | -0.011102 | -35.111 |
| w31 | 15 | -0.033075 | 5.334 |
| w32 | 14 | 0.110887 | 13.093 |

