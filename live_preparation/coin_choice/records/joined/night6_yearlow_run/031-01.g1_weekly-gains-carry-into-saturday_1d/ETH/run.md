# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | 0.065205 | 14.395 |
| w2 | 8 | -0.04949 | -2.679 |
| w3 | 7 | -0.070036 | -5.513 |
| w4 | 10 | -0.243861 | -17.034 |
| w5 | 10 | 0.064683 | 9.558 |
| w6 | 7 | -0.034755 | -0.062 |
| w7 | 6 | 0.057974 | 4.204 |
| w8 | 4 | 0.11464 | 1.988 |
| w9 | 5 | 0.106681 | 5.652 |
| w10 | 9 | 0.056758 | 2.716 |
| w11 | 6 | 0.065597 | 6.34 |
| w12 | 5 | -0.05274 | -4.66 |
| w13 | 13 | -0.039949 | -5.101 |
| w14 | 9 | 0.324669 | 36.322 |
| w15 | 8 | 0.030213 | 4.23 |
| w16 | 11 | -0.090764 | -4.288 |
| w17 | 9 | 0.112589 | 14.049 |
| w18 | 8 | -0.008503 | -0.78 |
| w19 | 6 | 0.041396 | 1.595 |
| w20 | 7 | 0.070933 | 2.993 |
| w21 | 9 | 0.031224 | 1.829 |
| w22 | 10 | 0.007598 | 4.253 |
| w23 | 6 | -0.125482 | -6.471 |
| w24 | 11 | -0.041813 | -1.07 |
| w25 | 8 | 0.014308 | 2.652 |
| w26 | 6 | 0.0458 | 2.534 |
| w27 | 9 | 0.117877 | 11.944 |
| w28 | 7 | -0.000138 | -2.647 |
| w29 | 9 | 0.118638 | 16.246 |
| w30 | 3 | -0.029209 | -2.132 |
| w31 | 8 | -0.006289 | -1.841 |
| w32 | 4 | -0.054905 | -2.907 |

