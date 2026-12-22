# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 48 | 0.002114 | 8.863 |
| w17 | 39 | 0.000519 | 20.386 |
| w18 | 48 | 0.013773 | -4.306 |
| w19 | 33 | 0.054871 | -5.173 |
| w20 | 45 | -0.004432 | -2.497 |
| w21 | 51 | -0.032132 | -13.52 |
| w22 | 46 | 0.020134 | 3.557 |
| w23 | 42 | 0.001801 | 14.892 |
| w24 | 54 | 0.02709 | 19.508 |
| w25 | 48 | 0.006375 | 21.096 |
| w26 | 37 | 0.009453 | -0.515 |
| w27 | 39 | 0.02588 | 34.207 |
| w28 | 52 | 0.018396 | 4.307 |
| w29 | 35 | 0.022631 | -5.034 |
| w30 | 29 | -0.087272 | -20.275 |
| w31 | 45 | 0.000974 | -0.369 |
| w32 | 55 | 0.018086 | -20.763 |

