# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 34 | -0.020669 | 20.716 |
| w14 | 58 | 0.012989 | 69.166 |
| w15 | 36 | -0.07333 | -17.508 |
| w16 | 47 | -0.028066 | 27.187 |
| w17 | 25 | 0.070304 | -2.654 |
| w18 | 31 | -0.011365 | -10.345 |
| w19 | 29 | 0.157884 | 11.382 |
| w20 | 20 | -0.074712 | -16.896 |
| w21 | 24 | -0.03238 | -15.229 |
| w22 | 39 | -0.090999 | 2.158 |
| w23 | 29 | 0.0042 | -1.146 |
| w24 | 46 | -0.067612 | 48.35 |
| w25 | 35 | 0.016382 | -1.734 |
| w26 | 28 | 0.011764 | 9.949 |
| w27 | 34 | 0.032249 | 16.561 |
| w28 | 18 | -0.047178 | -14.657 |
| w29 | 38 | 0.075055 | 30.966 |
| w30 | 25 | -0.125359 | -27.1 |
| w31 | 33 | -0.090597 | -19.679 |
| w32 | 32 | 0.187674 | 47.715 |

