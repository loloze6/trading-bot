# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 17 | 0.016265 | 52.232 |
| w17 | 22 | 0.062349 | 3.232 |
| w18 | 17 | 0.026809 | -17.268 |
| w19 | 12 | 0.006453 | -0.814 |
| w20 | 4 | 0.016712 | -1.459 |
| w21 | 15 | -0.041749 | -11.836 |
| w22 | 16 | -0.000739 | 14.972 |
| w23 | 13 | 0.037554 | -1.909 |
| w24 | 16 | -0.000972 | 28.693 |
| w25 | 22 | -0.044534 | -9.537 |
| w26 | 13 | 0.004333 | -6.359 |
| w27 | 16 | -0.040035 | 1.075 |
| w28 | 12 | -0.007292 | 2.296 |
| w29 | 18 | 0.012845 | -1.566 |
| w30 | 19 | -0.001869 | -5.775 |
| w31 | 15 | 0.028476 | -14.034 |
| w32 | 8 | 0.068461 | 8.22 |

