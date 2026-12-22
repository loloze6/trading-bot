# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 53 | 0.02366 | 2.118 |
| w17 | 35 | -0.002762 | 24.927 |
| w18 | 60 | -0.015407 | -1.827 |
| w19 | 38 | 0.038808 | 14.963 |
| w20 | 52 | 0.016395 | 2.618 |
| w21 | 46 | -0.01893 | -0.947 |
| w22 | 49 | 0.00184 | 17.979 |
| w23 | 43 | 0.00134 | -5.709 |
| w24 | 60 | 0.022422 | 17.344 |
| w25 | 42 | -0.030076 | 16.719 |
| w26 | 44 | 0.005674 | -0.817 |
| w27 | 42 | -0.005943 | 1.376 |
| w28 | 43 | 0.036564 | 7.98 |
| w29 | 57 | -0.011911 | -8.56 |
| w30 | 45 | -0.026224 | -13.88 |
| w31 | 56 | -0.013436 | -4.147 |
| w32 | 62 | 0.00829 | -19.831 |

