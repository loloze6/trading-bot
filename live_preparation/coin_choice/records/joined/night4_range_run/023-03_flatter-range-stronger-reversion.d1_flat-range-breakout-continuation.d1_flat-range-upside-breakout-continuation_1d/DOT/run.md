# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 59 | 0.035372 | 35.778 |
| w17 | 25 | 0.056815 | 11.978 |
| w18 | 29 | 0.050085 | 5.27 |
| w19 | 26 | 0.00557 | -11.181 |
| w20 | 32 | 0.081494 | -11.778 |
| w21 | 17 | 0.017369 | -15.121 |
| w22 | 36 | -0.014163 | 6.784 |
| w23 | 21 | -0.0264 | -5.149 |
| w24 | 37 | 0.058757 | 34.261 |
| w25 | 27 | 0.011883 | 4.2 |
| w26 | 23 | -0.062485 | -12.233 |
| w27 | 24 | 0.101169 | 11.673 |
| w28 | 13 | -0.142884 | -23.028 |
| w29 | 29 | -0.071951 | -9.24 |
| w30 | 19 | -0.01193 | -18.16 |
| w31 | 22 | -0.091012 | -18.777 |
| w32 | 18 | 0.066081 | -11.832 |

