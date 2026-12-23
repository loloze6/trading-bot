# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 4 | 0.062938 | -0.686 |
| w21 | 8 | 0.017633 | 0.94 |
| w22 | 8 | 0.031188 | 1.468 |
| w23 | 14 | 5.6e-05 | 1.733 |
| w24 | 12 | 0.001751 | -2.325 |
| w25 | 6 | 0.014322 | 21.754 |
| w26 | 3 | -0.043042 | 1.936 |
| w27 | 4 | 0.047084 | -3.929 |
| w28 | 8 | 0.061962 | -6.477 |
| w29 | 11 | 0.015118 | -8.554 |
| w30 | 10 | 0.016561 | -3.332 |
| w31 | 12 | -0.04544 | -1.291 |
| w32 | 10 | 0.013958 | -17.452 |

