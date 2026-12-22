# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | -0.028115 | -17.901 |
| w18 | 6 | 0.096172 | -5.546 |
| w19 | 5 | 0.042028 | 6.885 |
| w20 | 3 | -0.010645 | -0.335 |
| w21 | 2 | 0.017188 | 1.462 |
| w22 | 8 | 0.018327 | -2.955 |
| w23 | 11 | -0.001608 | -2.362 |
| w24 | 6 | -0.014112 | 5.565 |
| w25 | 4 | 0.008391 | -0.353 |
| w26 | 7 | 0.097375 | 15.883 |
| w27 | 4 | -0.006326 | -0.45 |
| w28 | 2 | 0.046212 | -0.903 |
| w29 | 6 | 0.002009 | 2.271 |
| w30 | 12 | 0.011778 | 10.375 |
| w31 | 2 | -0.035015 | -0.726 |
| w32 | 7 | -0.029412 | -10.421 |

