# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 36 | 0.010808 | 5.296 |
| w8 | 26 | 0.014589 | 6.286 |
| w9 | 31 | 0.094067 | 23.278 |
| w10 | 30 | 0.05065 | 50.111 |
| w11 | 36 | 0.022787 | -0.008 |
| w12 | 28 | 0.088099 | 7.256 |
| w13 | 40 | 0.032278 | 16.901 |
| w14 | 34 | -0.029102 | 2.406 |
| w15 | 41 | 0.005035 | -2.216 |
| w16 | 32 | -0.037474 | 9.615 |
| w17 | 28 | 0.05139 | 11.134 |
| w18 | 28 | 0.030811 | -2.508 |
| w19 | 20 | 0.042185 | -6.292 |
| w20 | 21 | 0.011097 | -2.143 |
| w21 | 28 | -0.025921 | -2.401 |
| w22 | 19 | -0.006333 | -7.443 |
| w23 | 26 | 0.066071 | 16.725 |
| w24 | 28 | -0.016237 | -9.13 |
| w25 | 33 | -0.038291 | -5.815 |
| w26 | 34 | -0.011818 | -12.531 |
| w27 | 24 | -0.004874 | -3.916 |
| w28 | 34 | 0.022213 | -5.549 |
| w29 | 46 | -0.033284 | -7.038 |
| w30 | 41 | -0.032554 | -13.258 |
| w31 | 24 | 0.007147 | -8.532 |
| w32 | 26 | 0.044581 | 9.288 |

