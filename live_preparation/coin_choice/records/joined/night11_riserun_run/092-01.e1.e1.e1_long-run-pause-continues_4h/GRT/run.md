# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | -0.00246 | 4.977 |
| w18 | 12 | 0.005134 | -7.945 |
| w19 | 14 | -0.059966 | -1.362 |
| w20 | 18 | -0.051276 | -11.926 |
| w21 | 5 | -0.021742 | -2.022 |
| w22 | 17 | -0.075605 | -0.129 |
| w23 | 8 | 0.039508 | -0.753 |
| w24 | 13 | -0.027871 | 15.745 |
| w25 | 14 | -0.029603 | -14.199 |
| w26 | 12 | -0.037914 | -3.936 |
| w27 | 15 | -0.009525 | 14.621 |
| w28 | 23 | -0.058781 | -8.437 |
| w29 | 17 | -0.017531 | 1.18 |
| w30 | 10 | -0.021478 | -3.143 |
| w31 | 20 | -0.017853 | -12.062 |
| w32 | 9 | -0.041008 | 10.325 |

