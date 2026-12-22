# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 10 | 0.057945 | 1.393 |
| w22 | 10 | 0.010937 | 6.068 |
| w23 | 10 | 0.024437 | -7.403 |
| w24 | 10 | -0.001807 | -3.835 |
| w25 | 14 | -0.007135 | 3.089 |
| w26 | 19 | 0.039397 | 7.265 |
| w27 | 15 | -0.042576 | 2.522 |
| w28 | 12 | 0.020912 | -10.128 |
| w29 | 21 | 0.032445 | 46.291 |
| w30 | 18 | 0.006912 | -8.145 |
| w31 | 13 | -0.014115 | 4.398 |
| w32 | 8 | 0.004622 | -3.884 |

