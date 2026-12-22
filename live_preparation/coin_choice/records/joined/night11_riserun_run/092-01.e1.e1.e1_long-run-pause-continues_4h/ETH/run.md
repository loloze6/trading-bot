# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | 0.014374 | -7.416 |
| w2 | 12 | 0.059974 | -8.177 |
| w3 | 15 | 0.04029 | -21.332 |
| w4 | 29 | -0.028783 | 131.846 |
| w5 | 24 | -0.01744 | 58.71 |
| w6 | 25 | -0.000673 | 4.81 |
| w7 | 11 | -0.035704 | 14.805 |
| w8 | 17 | 0.032981 | -13.892 |
| w9 | 12 | 0.036001 | 18.38 |
| w10 | 19 | 0.031347 | 16.268 |
| w11 | 12 | -0.030419 | 10.611 |
| w12 | 22 | -0.01969 | -7.503 |
| w13 | 23 | 0.044089 | 24.793 |
| w14 | 23 | -0.067283 | 53.215 |
| w15 | 14 | -0.034451 | 15.919 |
| w16 | 24 | 0.036448 | 16.919 |
| w17 | 14 | 0.01549 | -4.42 |
| w18 | 23 | 0.053206 | -4.83 |
| w19 | 11 | 0.02542 | -1.762 |
| w20 | 6 | -0.024017 | 17.032 |
| w21 | 12 | 0.003018 | -1.635 |
| w22 | 9 | -0.00939 | 5.156 |
| w23 | 16 | -0.036176 | 14.874 |
| w24 | 25 | -0.024201 | -6.634 |
| w25 | 20 | 0.044269 | 3.836 |
| w26 | 12 | 0.005294 | 5.234 |
| w27 | 23 | -0.007201 | 29.177 |
| w28 | 15 | 0.019067 | -0.436 |
| w29 | 24 | 0.016009 | 69.596 |
| w30 | 14 | 0.024481 | 7.683 |
| w31 | 17 | 0.003322 | 9.638 |
| w32 | 16 | 0.009129 | 9.686 |

