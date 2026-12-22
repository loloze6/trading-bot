# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 8 | 0.027214 | 11.46 |
| w9 | 5 | -0.006495 | 5.707 |
| w10 | 11 | -0.002048 | 10.416 |
| w11 | 10 | 0.016122 | 7.687 |
| w12 | 2 | 0.057089 | 0.254 |
| w13 | 2 | -0.025677 | -4.53 |
| w14 | 10 | 0.006674 | 4.241 |
| w15 | 8 | -0.021691 | 89.793 |
| w16 | 12 | 0.009131 | 17.507 |
| w17 | 4 | 0.018535 | -1.956 |
| w18 | 6 | 0.031853 | -1.363 |
| w19 | 1 | 0.00735 | 0.137 |
| w20 | 4 | -0.010223 | -0.995 |
| w21 | 4 | 0.000403 | -0.531 |
| w22 | 2 | 0.019619 | 8.547 |
| w23 | 4 | 0.003942 | 1.672 |
| w24 | 6 | 0.005421 | -2.846 |
| w25 | 4 | 0.022505 | -5.499 |
| w26 | 2 | 0.033008 | 2.626 |
| w27 | 8 | 0.017659 | 33.773 |
| w28 | 6 | 0.086056 | -8.868 |
| w29 | 7 | 0.092041 | -13.606 |
| w30 | 6 | 0.007442 | -4.22 |
| w31 | 7 | -0.036724 | -14.285 |
| w32 | 2 | -0.02024 | -5.95 |

