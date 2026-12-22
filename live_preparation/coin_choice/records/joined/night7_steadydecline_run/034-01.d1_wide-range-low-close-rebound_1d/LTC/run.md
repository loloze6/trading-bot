# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | -0.042494 | 0.0 |
| w3 | 9 | -0.056834 | -4.103 |
| w4 | 58 | 0.01951 | 27.021 |
| w5 | 77 | -0.087175 | 18.959 |
| w6 | 45 | 0.035451 | 28.17 |
| w7 | 39 | 0.00999 | 0.53 |
| w8 | 0 | None | 0.0 |
| w9 | 44 | 0.123984 | 3.334 |
| w10 | 81 | 0.083693 | 36.882 |
| w11 | 52 | 0.109087 | 11.468 |
| w12 | 0 | None | 0.0 |
| w13 | 37 | 0.016009 | -4.209 |
| w14 | 17 | 0.032263 | 5.192 |
| w15 | 61 | 0.069301 | 27.236 |
| w16 | 85 | -0.155864 | -4.575 |
| w17 | 48 | 0.074922 | 6.291 |
| w18 | 40 | -0.07046 | -13.797 |
| w19 | 0 | None | 0.0 |
| w20 | 50 | 0.03177 | -10.046 |
| w21 | 35 | 0.077199 | 11.265 |
| w22 | 21 | 0.017405 | 2.219 |
| w23 | 49 | 0.06511 | 4.282 |
| w24 | 5 | 0.189582 | 8.93 |
| w25 | 62 | 0.124651 | 33.648 |
| w26 | 54 | 0.097529 | 1.677 |
| w27 | 58 | 0.027017 | 29.619 |
| w28 | 86 | -0.011081 | -6.007 |
| w29 | 24 | -0.062952 | -7.584 |
| w30 | 41 | -0.051374 | -11.055 |
| w31 | 25 | 0.114485 | 4.917 |
| w32 | 0 | None | 0.0 |

