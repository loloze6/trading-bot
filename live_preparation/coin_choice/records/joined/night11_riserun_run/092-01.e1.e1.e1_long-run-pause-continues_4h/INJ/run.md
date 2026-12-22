# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 10 | 0.020031 | -2.084 |
| w20 | 10 | -0.020909 | -10.581 |
| w21 | 6 | -0.061448 | 4.772 |
| w22 | 14 | 0.011543 | 13.328 |
| w23 | 10 | 0.023446 | -4.029 |
| w24 | 18 | -0.012008 | 4.751 |
| w25 | 13 | 0.023587 | -2.75 |
| w26 | 13 | -0.021802 | -2.756 |
| w27 | 10 | -0.031427 | -3.06 |
| w28 | 18 | 0.070457 | 13.048 |
| w29 | 27 | 0.037148 | -18.512 |
| w30 | 15 | -0.000741 | -6.539 |
| w31 | 10 | -0.028324 | 8.352 |
| w32 | 17 | -0.03083 | 16.648 |

