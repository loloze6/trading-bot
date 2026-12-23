# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 9 | 0.130359 | 5.588 |
| w2 | 9 | 0.042721 | 1.743 |
| w3 | 0 | None | 0.0 |
| w4 | 15 | -0.133124 | -22.347 |
| w5 | 24 | 0.09117 | 20.097 |
| w6 | 15 | 0.061328 | 7.047 |
| w7 | 24 | -0.01135 | -3.959 |
| w8 | 0 | None | 0.0 |
| w9 | 5 | -0.000919 | -1.023 |
| w10 | 0 | None | 0.0 |
| w11 | 23 | -0.011881 | 3.403 |
| w12 | 0 | None | 0.0 |
| w13 | 10 | 0.339215 | 18.793 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | 0.016785 | 4.785 |
| w16 | 24 | 0.03061 | 5.476 |
| w17 | 27 | 0.159408 | 17.233 |
| w18 | 0 | None | 0.0 |
| w19 | 6 | 0.035726 | 0.947 |
| w20 | 13 | 0.201652 | 14.69 |
| w21 | 7 | 0.291786 | 13.605 |
| w22 | 4 | 0.060032 | 2.771 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.060199 | 1.015 |
| w25 | 30 | 0.117019 | 21.146 |
| w26 | 15 | 0.123571 | 8.989 |
| w27 | 5 | 0.043634 | 3.209 |
| w28 | 13 | 0.058646 | 3.533 |
| w29 | 0 | None | 0.0 |
| w30 | 6 | -0.09277 | -5.096 |
| w31 | 17 | -0.08148 | -19.976 |
| w32 | 6 | 0.000997 | -0.307 |

