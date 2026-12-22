# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 33 | 0.009378 | 47.472 |
| w17 | 33 | 0.020416 | 19.228 |
| w18 | 30 | -0.091637 | -10.342 |
| w19 | 31 | -0.060226 | 0.599 |
| w20 | 33 | -0.076012 | -25.351 |
| w21 | 33 | 0.131924 | -3.296 |
| w22 | 34 | -0.047296 | 5.73 |
| w23 | 32 | -0.019941 | -0.663 |
| w24 | 30 | -0.000397 | 27.158 |
| w25 | 40 | 0.087564 | 14.626 |
| w26 | 23 | 0.233675 | 1.032 |
| w27 | 17 | 0.007255 | 57.83 |
| w28 | 47 | -0.15212 | -32.052 |
| w29 | 30 | -0.02897 | 35.11 |
| w30 | 43 | -0.017663 | -29.341 |
| w31 | 38 | 0.108741 | 32.454 |
| w32 | 32 | 0.038321 | 14.288 |

