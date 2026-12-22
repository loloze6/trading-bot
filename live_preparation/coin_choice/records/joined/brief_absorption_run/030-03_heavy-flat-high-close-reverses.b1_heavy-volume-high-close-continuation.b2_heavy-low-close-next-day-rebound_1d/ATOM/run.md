# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 12 | 0.059262 | 6.88 |
| w13 | 13 | 0.171832 | 10.579 |
| w14 | 21 | 0.115037 | 23.749 |
| w15 | 7 | 0.00819 | -1.344 |
| w16 | 11 | -0.091808 | -6.64 |
| w17 | 10 | 0.244167 | 19.846 |
| w18 | 13 | 0.055706 | 1.927 |
| w19 | 12 | -0.004307 | -3.311 |
| w20 | 12 | -0.091263 | -16.624 |
| w21 | 6 | 0.121701 | 2.674 |
| w22 | 11 | 0.113989 | 10.328 |
| w23 | 7 | 0.046348 | -2.775 |
| w24 | 13 | -0.038688 | -4.144 |
| w25 | 10 | -0.028731 | -5.736 |
| w26 | 9 | -0.108841 | -14.333 |
| w27 | 13 | 0.026796 | 3.499 |
| w28 | 9 | 0.097827 | 7.22 |
| w29 | 12 | 0.129638 | 11.0 |
| w30 | 8 | 0.200128 | 11.823 |
| w31 | 10 | 0.137501 | 8.669 |
| w32 | 10 | -0.015781 | -6.019 |

