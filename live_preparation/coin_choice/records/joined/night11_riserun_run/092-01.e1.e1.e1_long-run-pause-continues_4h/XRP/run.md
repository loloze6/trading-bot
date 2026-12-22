# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 17 | 0.005193 | 22.972 |
| w7 | 9 | 0.022055 | 9.022 |
| w8 | 8 | 0.02309 | -12.371 |
| w9 | 16 | -0.007597 | 25.504 |
| w10 | 10 | -0.137287 | -11.745 |
| w11 | 16 | -0.038191 | 16.899 |
| w12 | 11 | 0.032603 | 7.302 |
| w13 | 21 | 0.030837 | -16.947 |
| w14 | 6 | 0.091905 | 8.49 |
| w15 | 15 | 0.087411 | 67.109 |
| w16 | 23 | 0.042702 | 51.227 |
| w17 | 6 | 0.017953 | 5.452 |
| w18 | 21 | -0.015689 | -17.199 |
| w19 | 16 | 0.022589 | 14.08 |
| w20 | 8 | 0.014344 | -1.938 |
| w21 | 15 | -0.089345 | -5.867 |
| w22 | 18 | -0.020427 | -13.152 |
| w23 | 10 | 0.026657 | -1.836 |
| w24 | 4 | 0.004227 | -12.368 |
| w25 | 18 | 0.001673 | -13.896 |
| w26 | 11 | 0.009149 | 6.216 |
| w27 | 18 | -0.05032 | 86.891 |
| w28 | 17 | 0.110356 | 4.043 |
| w29 | 16 | 0.064318 | 3.922 |
| w30 | 11 | 0.013566 | -9.551 |
| w31 | 11 | 0.001822 | 2.906 |
| w32 | 16 | 0.058805 | -1.034 |

