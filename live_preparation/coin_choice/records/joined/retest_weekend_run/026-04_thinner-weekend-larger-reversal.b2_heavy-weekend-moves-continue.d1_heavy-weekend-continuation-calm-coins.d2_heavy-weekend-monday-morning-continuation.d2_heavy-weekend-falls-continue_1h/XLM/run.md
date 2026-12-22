# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 4 | 0.022301 | -0.46 |
| w9 | 2 | 0.003715 | 1.568 |
| w10 | 6 | -0.009122 | 3.144 |
| w11 | 2 | 0.003592 | 0.129 |
| w12 | 0 | 0.018686 | 0.0 |
| w13 | 2 | -0.025677 | -1.434 |
| w14 | 4 | -0.018391 | -1.03 |
| w15 | 4 | 0.010304 | -0.764 |
| w16 | 2 | -0.004277 | 0.06 |
| w17 | 2 | 0.018782 | -0.16 |
| w18 | 1 | 0.036196 | 6.088 |
| w19 | 1 | 0.00735 | 1.012 |
| w20 | 0 | 0.016045 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | 0.005108 | -0.342 |
| w24 | 1 | 0.009613 | 0.65 |
| w25 | 2 | 0.047258 | -0.757 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.090623 | 2.099 |
| w29 | 2 | -0.000919 | -0.373 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.038767 | -6.271 |
| w32 | 0 | 0.022188 | 0.0 |

