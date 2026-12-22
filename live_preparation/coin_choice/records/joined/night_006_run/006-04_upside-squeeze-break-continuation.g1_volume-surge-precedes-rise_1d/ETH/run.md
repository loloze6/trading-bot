# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 31 | 0.016237 | 44.145 |
| w2 | 29 | -0.075624 | -12.638 |
| w3 | 22 | 0.022089 | -10.28 |
| w4 | 32 | 0.101821 | 97.39 |
| w5 | 23 | 0.01452 | 19.153 |
| w6 | 24 | 0.111982 | 23.795 |
| w7 | 27 | -0.107862 | -14.89 |
| w8 | 23 | 0.053414 | -7.074 |
| w9 | 37 | -0.06175 | -29.509 |
| w10 | 20 | 0.065033 | 10.098 |
| w11 | 18 | 0.222253 | 43.558 |
| w12 | 24 | -0.007775 | -11.798 |
| w13 | 41 | -0.01526 | 9.046 |
| w14 | 18 | 0.160853 | 48.833 |
| w15 | 32 | -0.025407 | 5.672 |
| w16 | 22 | 0.071838 | 47.865 |
| w17 | 20 | 0.06398 | 8.868 |
| w18 | 34 | 0.027933 | 3.128 |
| w19 | 24 | 0.068361 | 4.723 |
| w20 | 23 | -0.070939 | -29.2 |
| w21 | 23 | 0.00032 | -5.748 |
| w22 | 25 | 0.209805 | 47.887 |
| w23 | 29 | -0.037794 | -7.288 |
| w24 | 38 | -0.016811 | 22.064 |
| w25 | 30 | 0.072978 | 19.547 |
| w26 | 20 | 0.058459 | 3.925 |
| w27 | 36 | 0.021091 | 11.174 |
| w28 | 24 | -0.001675 | -15.659 |
| w29 | 37 | 0.02742 | 39.575 |
| w30 | 27 | 0.057443 | 1.208 |
| w31 | 27 | -0.207928 | -35.933 |
| w32 | 25 | -0.001596 | -3.483 |

