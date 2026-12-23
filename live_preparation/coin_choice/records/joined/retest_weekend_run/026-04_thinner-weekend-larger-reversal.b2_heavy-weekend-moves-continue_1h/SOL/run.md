# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.114881 | 2.808 |
| w20 | 4 | -0.040871 | 11.715 |
| w21 | 4 | -0.000911 | 10.482 |
| w22 | 4 | 0.004615 | 1.876 |
| w23 | 4 | 0.003295 | 5.589 |
| w24 | 6 | -0.032347 | 0.013 |
| w25 | 4 | -0.02628 | -2.848 |
| w26 | 2 | 0.099994 | -2.872 |
| w27 | 2 | 0.005573 | 0.277 |
| w28 | 5 | -0.072546 | -12.48 |
| w29 | 6 | -0.020071 | -10.372 |
| w30 | 2 | 0.005292 | 0.736 |
| w31 | 2 | -0.040208 | 3.192 |
| w32 | 8 | -0.006027 | -3.847 |

