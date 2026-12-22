# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 13 | -0.023243 | 33.378 |
| w15 | 14 | 0.065332 | 14.391 |
| w16 | 16 | -0.040257 | 50.451 |
| w17 | 14 | 0.004112 | 10.196 |
| w18 | 8 | 0.020821 | -0.207 |
| w19 | 12 | -0.007621 | 9.857 |
| w20 | 6 | 0.033967 | 5.793 |
| w21 | 8 | -0.000324 | 3.131 |
| w22 | 20 | 0.034585 | 25.46 |
| w23 | 8 | -0.012661 | -12.991 |
| w24 | 21 | 0.016684 | -7.456 |
| w25 | 17 | -0.059885 | 83.944 |
| w26 | 14 | 0.047135 | -15.223 |
| w27 | 25 | 0.001283 | 13.216 |
| w28 | 19 | -0.01957 | 1.732 |
| w29 | 13 | 0.038231 | 23.77 |
| w30 | 18 | 0.0268 | -11.569 |
| w31 | 17 | 0.002101 | 3.792 |
| w32 | 12 | 0.035356 | -11.72 |

