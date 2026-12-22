# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 28 | -0.104194 | -19.48 |
| w20 | 30 | -0.007043 | 3.081 |
| w21 | 31 | -0.139719 | -17.403 |
| w22 | 52 | -0.032426 | 59.837 |
| w23 | 21 | -0.031814 | -7.274 |
| w24 | 54 | 0.120789 | 132.033 |
| w25 | 27 | 0.039364 | -1.786 |
| w26 | 30 | 0.007537 | -9.062 |
| w27 | 29 | 0.109789 | 25.641 |
| w28 | 10 | -0.146042 | -22.657 |
| w29 | 34 | -0.011586 | -8.517 |
| w30 | 14 | -0.029112 | -15.693 |
| w31 | 21 | 0.008583 | -5.309 |
| w32 | 31 | 0.012301 | 16.818 |

