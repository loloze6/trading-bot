# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 13 | 0.024519 | 4.425 |
| w21 | 4 | -0.008226 | 5.28 |
| w22 | 4 | 0.011732 | 9.287 |
| w23 | 4 | -0.026954 | -4.698 |
| w24 | 6 | -0.034678 | -14.815 |
| w25 | 4 | 0.023706 | 1.929 |
| w26 | 4 | -0.000645 | -9.555 |
| w27 | 6 | -0.00451 | 4.194 |
| w28 | 4 | 0.063765 | 0.063 |
| w29 | 7 | -0.003314 | -3.354 |
| w30 | 2 | 0.004619 | 0.206 |
| w31 | 7 | 0.01152 | 3.603 |
| w32 | 12 | -0.003229 | -4.395 |

