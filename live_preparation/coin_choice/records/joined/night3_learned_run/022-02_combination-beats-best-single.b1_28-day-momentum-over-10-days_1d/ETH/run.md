# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 27 | 0.167238 | 197.942 |
| w2 | 42 | -0.053782 | -8.972 |
| w3 | 52 | 0.034526 | 21.422 |
| w4 | 38 | 0.026943 | 274.278 |
| w5 | 31 | 0.113055 | 103.435 |
| w6 | 29 | 0.053624 | 50.248 |
| w7 | 40 | 0.080506 | 19.431 |
| w8 | 33 | 0.019319 | 16.882 |
| w9 | 30 | 0.026549 | 42.069 |
| w10 | 40 | -0.138773 | -21.903 |
| w11 | 31 | 0.063598 | -15.476 |
| w12 | 32 | -0.072174 | -16.85 |
| w13 | 44 | -0.008716 | 24.783 |
| w14 | 30 | -0.010057 | 55.744 |
| w15 | 39 | 0.062691 | 44.46 |
| w16 | 31 | 0.028663 | 87.865 |
| w17 | 33 | 0.012434 | 25.998 |
| w18 | 36 | -0.006479 | -4.088 |
| w19 | 47 | 0.008144 | 7.946 |
| w20 | 49 | 0.105987 | 82.359 |
| w21 | 35 | -0.155393 | -25.707 |
| w22 | 31 | -0.040419 | -6.437 |
| w23 | 32 | -0.065451 | -6.015 |
| w24 | 42 | 0.033305 | 13.594 |
| w25 | 26 | 0.044235 | 6.695 |
| w26 | 44 | -0.059362 | -16.455 |
| w27 | 36 | 0.007705 | 39.263 |
| w28 | 46 | -0.124302 | 23.566 |
| w29 | 36 | -0.031467 | 43.501 |
| w30 | 39 | 0.012537 | 15.32 |
| w31 | 27 | 0.046731 | -16.805 |
| w32 | 38 | 0.126112 | 38.269 |

