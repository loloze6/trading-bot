# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 15 | -0.036561 | 6.499 |
| w16 | 20 | -0.080792 | 5.21 |
| w17 | 14 | 0.07451 | 5.539 |
| w18 | 20 | 0.016588 | -8.93 |
| w19 | 22 | 0.020691 | -0.401 |
| w20 | 8 | 0.007127 | 1.268 |
| w21 | 2 | -0.016644 | 3.414 |
| w22 | 15 | 0.033709 | 3.103 |
| w23 | 8 | 0.001047 | 10.066 |
| w24 | 22 | 0.060149 | 18.386 |
| w25 | 21 | 0.026226 | -10.566 |
| w26 | 23 | 0.031994 | 27.432 |
| w27 | 30 | 0.006065 | -8.308 |
| w28 | 20 | 0.005072 | -0.739 |
| w29 | 32 | -0.004883 | 2.337 |
| w30 | 19 | -0.043447 | -15.959 |
| w31 | 36 | -0.097888 | -17.193 |
| w32 | 17 | 0.011821 | 7.976 |

