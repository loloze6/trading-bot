# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.032458 | 0.0 |
| w2 | 10 | -0.002414 | 2.289 |
| w3 | 0 | None | 0.0 |
| w4 | 6 | -0.000159 | -2.159 |
| w5 | 9 | -0.021572 | 0.86 |
| w6 | 9 | 0.01923 | 37.146 |
| w7 | 3 | -0.002394 | -6.075 |
| w8 | 5 | 0.025837 | 5.945 |
| w9 | 4 | -0.003908 | 4.508 |
| w10 | 9 | -0.021791 | -3.056 |
| w11 | 10 | 0.053365 | 8.127 |
| w12 | 6 | 0.057289 | -4.158 |
| w13 | 10 | 0.00478 | 5.749 |
| w14 | 12 | -0.017575 | 24.952 |
| w15 | 8 | -5.1e-05 | -1.233 |
| w16 | 6 | -0.024063 | 0.591 |
| w17 | 4 | 0.027193 | 2.532 |
| w18 | 3 | 0.021018 | -16.229 |
| w19 | 3 | 0.042173 | 2.494 |
| w20 | 8 | -0.012269 | 1.014 |
| w21 | 2 | -0.009218 | -0.134 |
| w22 | 6 | 0.037728 | 14.204 |
| w23 | 8 | 0.009509 | -1.008 |
| w24 | 4 | 0.008344 | 9.399 |
| w25 | 2 | -0.001755 | -6.535 |
| w26 | 0 | -0.029143 | 0.0 |
| w27 | 8 | 0.108788 | 5.819 |
| w28 | 3 | 0.063306 | 0.75 |
| w29 | 4 | 0.038846 | 5.989 |
| w30 | 5 | -0.008847 | -6.983 |
| w31 | 2 | -0.034568 | -2.329 |
| w32 | 8 | -0.015844 | -8.093 |

