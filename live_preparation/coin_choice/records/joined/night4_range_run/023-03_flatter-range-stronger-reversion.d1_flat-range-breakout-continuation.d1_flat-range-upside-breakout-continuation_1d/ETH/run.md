# Backtest of 023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d1_flat-range-breakout-continuation.d1_flat-range-upside-breakout-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 45 | -0.022307 | 75.327 |
| w2 | 32 | -0.029242 | 11.08 |
| w3 | 19 | 0.020598 | -9.565 |
| w4 | 54 | -0.052131 | 140.916 |
| w5 | 43 | -0.010813 | 43.619 |
| w6 | 26 | 0.032202 | 23.468 |
| w7 | 25 | 0.03087 | -3.208 |
| w8 | 10 | -0.019744 | -10.346 |
| w9 | 22 | -0.041023 | -6.814 |
| w10 | 35 | 0.147008 | 27.531 |
| w11 | 30 | 0.190209 | 37.57 |
| w12 | 32 | -0.008142 | -2.618 |
| w13 | 30 | -0.021531 | 30.989 |
| w14 | 55 | -0.033774 | 38.864 |
| w15 | 43 | -0.016099 | 27.486 |
| w16 | 51 | 0.088978 | 107.088 |
| w17 | 26 | 0.094486 | 32.014 |
| w18 | 30 | -0.008711 | -8.119 |
| w19 | 28 | -0.041913 | -11.751 |
| w20 | 26 | 0.242667 | 5.52 |
| w21 | 18 | -0.043795 | -3.275 |
| w22 | 37 | 0.009106 | 23.742 |
| w23 | 20 | -0.066312 | -16.602 |
| w24 | 35 | -0.002192 | 20.438 |
| w25 | 27 | 0.088928 | 14.417 |
| w26 | 29 | -0.038868 | -13.396 |
| w27 | 27 | -0.124148 | -5.44 |
| w28 | 14 | -0.073001 | -13.124 |
| w29 | 38 | 0.053995 | 55.45 |
| w30 | 23 | -0.113826 | -22.831 |
| w31 | 39 | 0.017536 | -5.244 |
| w32 | 39 | 0.178678 | 45.703 |

