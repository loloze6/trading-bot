# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | 0.023188 | -13.076 |
| w18 | 10 | 0.010373 | 8.366 |
| w19 | 13 | 0.002097 | 12.486 |
| w20 | 11 | 0.04341 | 36.491 |
| w21 | 8 | 0.010808 | -7.2 |
| w22 | 13 | 0.024154 | 37.409 |
| w23 | 6 | -0.015573 | -2.429 |
| w24 | 13 | -0.051302 | -0.86 |
| w25 | 11 | 0.025093 | 5.776 |
| w26 | 9 | -0.015292 | -12.356 |
| w27 | 20 | 0.080573 | -2.809 |
| w28 | 12 | 0.042639 | 7.683 |
| w29 | 24 | 0.008506 | -20.247 |
| w30 | 12 | 0.106639 | -11.978 |
| w31 | 10 | -0.082564 | -8.425 |
| w32 | 16 | 0.023139 | -10.429 |

