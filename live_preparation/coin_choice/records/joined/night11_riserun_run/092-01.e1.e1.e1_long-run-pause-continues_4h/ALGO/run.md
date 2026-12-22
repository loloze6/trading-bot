# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 15 | 0.091082 | 22.032 |
| w15 | 12 | -0.079795 | -4.514 |
| w16 | 23 | -0.028469 | 19.72 |
| w17 | 9 | 0.012807 | 4.603 |
| w18 | 13 | 0.008925 | 1.472 |
| w19 | 17 | 0.017127 | -5.785 |
| w20 | 6 | -0.036332 | -0.977 |
| w21 | 10 | 0.038077 | 10.623 |
| w22 | 9 | 0.007649 | 10.184 |
| w23 | 8 | -0.00275 | -2.921 |
| w24 | 14 | -0.015512 | 28.598 |
| w25 | 13 | 0.031949 | -11.776 |
| w26 | 13 | -0.029972 | -8.556 |
| w27 | 16 | 0.009246 | 20.558 |
| w28 | 16 | 0.036083 | -4.223 |
| w29 | 17 | 0.074977 | -12.969 |
| w30 | 8 | -0.002537 | -16.855 |
| w31 | 20 | -0.024132 | 8.186 |
| w32 | 8 | 0.064783 | 15.684 |

