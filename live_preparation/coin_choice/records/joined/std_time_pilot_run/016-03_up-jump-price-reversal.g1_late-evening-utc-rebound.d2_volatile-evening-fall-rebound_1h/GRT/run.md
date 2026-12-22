# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 46 | 0.016522 | 19.635 |
| w18 | 54 | 0.006052 | -3.621 |
| w19 | 50 | 0.041026 | -7.468 |
| w20 | 47 | -0.032687 | -7.046 |
| w21 | 61 | 0.011884 | -24.956 |
| w22 | 40 | -0.008876 | 20.327 |
| w23 | 52 | 0.005191 | -3.05 |
| w24 | 34 | 0.031629 | 19.574 |
| w25 | 54 | -0.005311 | 21.418 |
| w26 | 35 | -0.027583 | 2.546 |
| w27 | 47 | 0.005685 | 4.249 |
| w28 | 54 | 0.028533 | -2.122 |
| w29 | 48 | 0.000476 | -10.391 |
| w30 | 42 | -0.034348 | -20.583 |
| w31 | 36 | -0.005271 | 0.165 |
| w32 | 60 | 0.007285 | -7.632 |

