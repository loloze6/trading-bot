# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 32 | -0.046788 | -14.015 |
| w14 | 45 | -0.024808 | 44.003 |
| w15 | 35 | -0.091218 | -11.366 |
| w16 | 53 | -0.023358 | 31.543 |
| w17 | 32 | 0.032985 | 16.71 |
| w18 | 45 | -0.162101 | -18.86 |
| w19 | 31 | -0.060221 | -12.772 |
| w20 | 34 | -0.050344 | -10.517 |
| w21 | 20 | -0.052152 | -12.539 |
| w22 | 38 | -0.003165 | 3.57 |
| w23 | 8 | -0.122203 | -7.128 |
| w24 | 36 | -0.049183 | 15.615 |
| w25 | 24 | 0.103155 | 16.204 |
| w26 | 6 | -0.188155 | -4.041 |
| w27 | 28 | 0.125581 | 48.75 |
| w28 | 16 | -0.098499 | -6.941 |
| w29 | 34 | -0.079846 | -16.4 |
| w30 | 7 | -0.015872 | -4.239 |
| w31 | 37 | -0.006153 | -5.773 |
| w32 | 32 | -0.088805 | -19.604 |

