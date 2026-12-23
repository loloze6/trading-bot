# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 32 | 0.015333 | -10.246 |
| w22 | 24 | 0.080535 | 7.24 |
| w23 | 31 | 0.177431 | 25.703 |
| w24 | 49 | 0.038602 | 11.058 |
| w25 | 39 | -0.002769 | 217.158 |
| w26 | 31 | -0.025232 | 13.619 |
| w27 | 44 | 0.112179 | 43.048 |
| w28 | 43 | -0.112409 | -8.769 |
| w29 | 28 | -0.074517 | -25.394 |
| w30 | 41 | -0.01856 | 0.606 |
| w31 | 24 | -0.138588 | 0.103 |
| w32 | 31 | 0.06349 | -5.848 |

