# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | 0.024946 | -0.669 |
| w2 | 9 | 0.10877 | 27.055 |
| w3 | 19 | 0.183521 | 35.825 |
| w4 | 20 | -0.11275 | -15.936 |
| w5 | 20 | -0.072043 | 4.785 |
| w6 | 21 | 0.061489 | 26.413 |
| w7 | 0 | 0.181777 | 0.0 |
| w8 | 3 | 0.094019 | 4.511 |
| w9 | 0 | -0.016136 | 0.0 |
| w10 | 12 | 0.071569 | 6.739 |
| w11 | 15 | 0.088477 | 28.87 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | 0.01185 | 0.636 |
| w14 | 9 | -0.093904 | 6.392 |
| w15 | 16 | 0.010967 | 16.736 |
| w16 | 13 | 0.001831 | 3.589 |
| w17 | 12 | 0.234157 | 23.071 |
| w18 | 8 | 0.109454 | 8.123 |
| w19 | 4 | 0.054889 | 1.141 |
| w20 | 1 | -0.232843 | -1.806 |
| w21 | 4 | 0.150671 | 6.892 |
| w22 | 14 | 0.144603 | 36.499 |
| w23 | 5 | 0.070846 | 2.528 |
| w24 | 14 | 0.005555 | 8.862 |
| w25 | 12 | -0.029605 | -4.932 |
| w26 | 2 | -0.00536 | 0.774 |
| w27 | 11 | 0.051119 | 4.525 |
| w28 | 5 | 0.005736 | -1.487 |
| w29 | 16 | -0.104931 | -7.316 |
| w30 | 4 | -0.267445 | -16.679 |
| w31 | 8 | 0.053664 | -0.09 |
| w32 | 7 | 0.090624 | 1.118 |

