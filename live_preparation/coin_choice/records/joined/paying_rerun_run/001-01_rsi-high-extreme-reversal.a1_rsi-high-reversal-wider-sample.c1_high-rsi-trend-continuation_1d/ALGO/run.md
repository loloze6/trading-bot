# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 25 | -0.113769 | -18.26 |
| w16 | 54 | 0.017472 | 54.893 |
| w17 | 32 | -0.087825 | -15.977 |
| w18 | 40 | -0.029527 | 4.893 |
| w19 | 12 | 0.004026 | -6.461 |
| w20 | 19 | -0.050473 | -9.965 |
| w21 | 16 | 0.026564 | -6.269 |
| w22 | 35 | -0.084079 | -9.794 |
| w23 | 6 | -0.096166 | -3.608 |
| w24 | 44 | 0.039009 | 62.963 |
| w25 | 31 | 0.102032 | 16.446 |
| w26 | 15 | -0.033446 | -6.221 |
| w27 | 31 | 0.238304 | 142.27 |
| w28 | 16 | -0.036839 | -5.194 |
| w29 | 29 | 0.055627 | 16.276 |
| w30 | 6 | -0.164657 | -5.574 |
| w31 | 31 | 0.010669 | -2.128 |
| w32 | 26 | -0.041815 | -9.867 |

