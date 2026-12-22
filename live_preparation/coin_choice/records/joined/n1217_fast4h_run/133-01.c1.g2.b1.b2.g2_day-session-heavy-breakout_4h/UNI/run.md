# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 30 | 0.004444 | 3.388 |
| w18 | 35 | 0.019214 | 1.561 |
| w19 | 35 | -0.04731 | -8.318 |
| w20 | 26 | -0.015663 | -0.915 |
| w21 | 30 | -0.041966 | -7.723 |
| w22 | 27 | -0.076592 | -9.336 |
| w23 | 24 | 0.038462 | -0.378 |
| w24 | 27 | -0.019132 | 0.839 |
| w25 | 26 | -0.010336 | 6.705 |
| w26 | 24 | 0.064271 | 1.608 |
| w27 | 39 | 0.011775 | 3.423 |
| w28 | 22 | 0.005295 | -1.517 |
| w29 | 44 | 0.045509 | 2.246 |
| w30 | 29 | 0.020873 | 22.627 |
| w31 | 23 | -0.029206 | -11.814 |
| w32 | 49 | 0.026127 | 2.636 |

