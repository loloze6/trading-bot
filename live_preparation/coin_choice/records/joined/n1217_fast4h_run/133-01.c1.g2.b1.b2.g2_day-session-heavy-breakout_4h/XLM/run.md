# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 18 | -0.016314 | 1.872 |
| w9 | 27 | -0.039902 | -2.598 |
| w10 | 22 | 0.0186 | 2.005 |
| w11 | 29 | -0.045868 | -6.933 |
| w12 | 16 | 0.118351 | 20.546 |
| w13 | 33 | 0.081829 | 15.382 |
| w14 | 21 | -0.019196 | 2.693 |
| w15 | 35 | 0.043336 | 24.392 |
| w16 | 37 | -0.003868 | 5.632 |
| w17 | 24 | 1.3e-05 | -2.216 |
| w18 | 34 | 0.048711 | 2.424 |
| w19 | 18 | 0.015031 | -3.489 |
| w20 | 24 | 0.010399 | -4.88 |
| w21 | 25 | 0.057041 | 2.458 |
| w22 | 28 | 0.016147 | -5.39 |
| w23 | 20 | 0.333953 | 55.153 |
| w24 | 41 | -0.100423 | -15.154 |
| w25 | 23 | 0.040078 | -5.711 |
| w26 | 19 | 0.003944 | -2.202 |
| w27 | 30 | 0.058997 | 40.71 |
| w28 | 30 | 0.101589 | -2.064 |
| w29 | 28 | 0.11938 | 22.785 |
| w30 | 19 | 0.018695 | -1.865 |
| w31 | 35 | 0.015663 | -6.086 |
| w32 | 26 | 0.05042 | 12.158 |

