# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 30 | -0.118667 | -0.989 |
| w2 | 19 | -0.075324 | 1.497 |
| w3 | 27 | -0.09469 | -18.449 |
| w4 | 23 | 0.064905 | 2.539 |
| w5 | 17 | 0.029829 | 11.684 |
| w6 | 27 | 0.102738 | 21.875 |
| w7 | 21 | -0.036868 | -5.066 |
| w8 | 21 | 0.041597 | 2.92 |
| w9 | 21 | 0.026904 | -4.1 |
| w10 | 25 | 0.117911 | 15.04 |
| w11 | 27 | 0.082308 | 8.569 |
| w12 | 22 | -0.055149 | 0.294 |
| w13 | 23 | 0.023092 | 6.059 |
| w14 | 22 | 0.125973 | -4.186 |
| w15 | 28 | 0.089103 | 4.821 |
| w16 | 27 | 0.105256 | -3.796 |
| w17 | 20 | 0.03261 | 8.004 |
| w18 | 24 | 0.004336 | 5.426 |
| w19 | 27 | 0.039683 | 14.737 |
| w20 | 24 | -0.031736 | -13.063 |
| w21 | 28 | 0.071052 | 0.979 |
| w22 | 22 | 0.007144 | -5.589 |
| w23 | 24 | -0.060819 | -6.805 |
| w24 | 22 | 0.024863 | 9.856 |
| w25 | 23 | 0.092371 | 7.94 |
| w26 | 27 | -0.14498 | -7.412 |
| w27 | 22 | 0.118613 | 34.804 |
| w28 | 26 | -0.055012 | 3.982 |
| w29 | 27 | 0.08167 | 17.935 |
| w30 | 23 | 0.006449 | -6.838 |
| w31 | 24 | 0.047773 | 3.104 |
| w32 | 29 | -0.072884 | -19.718 |

