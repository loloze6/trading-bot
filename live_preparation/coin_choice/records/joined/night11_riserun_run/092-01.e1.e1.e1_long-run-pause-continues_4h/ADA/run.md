# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 13 | 0.004113 | 0.115 |
| w11 | 7 | -0.043633 | 11.707 |
| w12 | 20 | 0.051053 | -2.637 |
| w13 | 38 | -0.006365 | -12.274 |
| w14 | 13 | -0.043818 | 10.156 |
| w15 | 29 | -0.02595 | -7.961 |
| w16 | 18 | 0.091249 | 46.291 |
| w17 | 12 | 0.04166 | 8.592 |
| w18 | 4 | 0.031726 | -7.949 |
| w19 | 14 | -0.00083 | 8.626 |
| w20 | 13 | 0.058692 | -9.785 |
| w21 | 9 | 0.042724 | -3.982 |
| w22 | 16 | 0.036937 | 11.977 |
| w23 | 10 | 0.012564 | -1.388 |
| w24 | 14 | 0.057382 | 5.88 |
| w25 | 20 | -0.015087 | -5.74 |
| w26 | 13 | 0.019729 | 24.544 |
| w27 | 23 | -0.017149 | 9.18 |
| w28 | 20 | 0.029727 | 9.439 |
| w29 | 22 | 0.082452 | 8.269 |
| w30 | 13 | 0.017464 | -4.885 |
| w31 | 13 | 0.002839 | 4.17 |
| w32 | 11 | 0.032125 | 12.822 |

