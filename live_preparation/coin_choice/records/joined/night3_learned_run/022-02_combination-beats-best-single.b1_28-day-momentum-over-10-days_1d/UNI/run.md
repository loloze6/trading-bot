# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 37 | -0.105642 | -5.895 |
| w18 | 43 | -0.078331 | -16.765 |
| w19 | 45 | -0.009511 | -11.636 |
| w20 | 45 | 0.044859 | 23.727 |
| w21 | 32 | -0.204776 | -18.755 |
| w22 | 38 | -0.04215 | -13.638 |
| w23 | 35 | 0.00985 | 11.573 |
| w24 | 41 | -0.015457 | -8.939 |
| w25 | 25 | 0.124824 | 31.014 |
| w26 | 40 | -0.031764 | -6.562 |
| w27 | 35 | -0.110713 | 57.231 |
| w28 | 42 | -0.166035 | 14.042 |
| w29 | 40 | -0.295582 | 6.903 |
| w30 | 45 | -0.078801 | -7.457 |
| w31 | 43 | -0.034799 | -12.734 |
| w32 | 48 | 0.020877 | -12.969 |

