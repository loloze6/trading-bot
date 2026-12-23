# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 7 | 0.099235 | 8.097 |
| w2 | 6 | 0.077689 | 3.823 |
| w3 | 8 | 0.183065 | 3.71 |
| w4 | 3 | -0.202455 | -1.768 |
| w5 | 10 | 0.241239 | 14.644 |
| w6 | 7 | 0.17718 | 10.54 |
| w7 | 12 | 0.083557 | 4.606 |
| w8 | 8 | 0.114181 | 3.535 |
| w9 | 16 | 0.051128 | 0.54 |
| w10 | 3 | 0.045943 | 1.27 |
| w11 | 8 | 0.103822 | 8.915 |
| w12 | 7 | 0.022699 | -0.663 |
| w13 | 4 | 0.254524 | 11.915 |
| w14 | 2 | 0.042549 | 0.912 |
| w15 | 8 | -0.037869 | -2.812 |
| w16 | 6 | -0.036058 | -0.09 |
| w17 | 2 | 0.302156 | 6.91 |
| w18 | 5 | 0.222154 | 14.779 |
| w19 | 3 | -0.085534 | -3.395 |
| w20 | 8 | -0.00576 | -2.36 |
| w21 | 6 | 0.232905 | 8.896 |
| w22 | 6 | 0.030337 | 2.574 |
| w23 | 3 | 0.111962 | 2.578 |
| w24 | 4 | -0.095274 | -3.785 |
| w25 | 6 | 0.145886 | 7.393 |
| w26 | 1 | 0.050023 | -0.046 |
| w27 | 3 | -0.01054 | -0.866 |
| w28 | 5 | 0.022087 | 0.398 |
| w29 | 6 | 0.058185 | 2.371 |
| w30 | 5 | 0.191768 | 5.341 |
| w31 | 4 | 0.238548 | 11.801 |
| w32 | 2 | -0.074034 | -2.872 |

