# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 12 | 0.007046 | -4.663 |
| w20 | 12 | 0.029717 | -7.354 |
| w21 | 8 | 0.007085 | -0.621 |
| w22 | 8 | 0.003734 | 2.963 |
| w23 | 10 | 0.020944 | -1.742 |
| w24 | 6 | 0.003908 | 21.185 |
| w25 | 2 | 0.028525 | 0.299 |
| w26 | 3 | 0.038838 | 12.996 |
| w27 | 6 | 0.016445 | -4.047 |
| w28 | 6 | 0.049951 | -5.239 |
| w29 | 6 | 0.006579 | -4.288 |
| w30 | 4 | -0.026937 | -0.278 |
| w31 | 12 | -0.008894 | -5.755 |
| w32 | 4 | -0.01342 | 1.548 |

