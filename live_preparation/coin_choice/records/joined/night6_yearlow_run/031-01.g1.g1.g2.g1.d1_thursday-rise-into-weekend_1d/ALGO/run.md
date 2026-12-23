# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 12 | -0.227787 | -1.275 |
| w15 | 7 | -0.008105 | 6.546 |
| w16 | 15 | 0.292621 | 50.97 |
| w17 | 11 | 0.134089 | 9.711 |
| w18 | 9 | -0.142899 | -8.347 |
| w19 | 6 | -0.007548 | -3.76 |
| w20 | 8 | -0.060721 | -2.349 |
| w21 | 4 | 0.229001 | 19.538 |
| w22 | 14 | 0.16052 | 14.264 |
| w23 | 3 | 0.053765 | 2.206 |
| w24 | 20 | 0.058106 | 30.642 |
| w25 | 10 | -0.023613 | -9.49 |
| w26 | 10 | 0.154535 | 4.875 |
| w27 | 16 | 0.573278 | 121.596 |
| w28 | 10 | 0.008539 | -1.953 |
| w29 | 9 | -0.098522 | -8.222 |
| w30 | 2 | -0.441735 | -12.712 |
| w31 | 11 | 0.204076 | 7.984 |
| w32 | 9 | 0.002679 | -6.343 |

