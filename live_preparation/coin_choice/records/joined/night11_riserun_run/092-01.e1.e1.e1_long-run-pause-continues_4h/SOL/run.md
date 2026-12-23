# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 13 | 0.009167 | -12.538 |
| w20 | 12 | 0.035482 | 13.349 |
| w21 | 11 | -0.003879 | -23.976 |
| w22 | 12 | -0.033211 | 8.013 |
| w23 | 12 | -0.022681 | -14.373 |
| w24 | 19 | -0.018287 | 63.763 |
| w25 | 18 | -0.004721 | 15.027 |
| w26 | 20 | 0.03898 | -21.777 |
| w27 | 18 | 0.024092 | 1.654 |
| w28 | 15 | 0.012125 | -3.267 |
| w29 | 22 | 0.032576 | -7.378 |
| w30 | 13 | -0.022429 | 1.913 |
| w31 | 20 | -0.012933 | -13.128 |
| w32 | 12 | 0.030854 | 9.642 |

