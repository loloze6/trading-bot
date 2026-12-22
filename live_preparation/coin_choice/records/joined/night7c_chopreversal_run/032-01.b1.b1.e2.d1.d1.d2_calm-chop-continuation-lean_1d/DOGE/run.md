# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 39 | 0.095673 | 28.351 |
| w16 | 19 | 0.000598 | 274.999 |
| w17 | 19 | -0.026995 | -7.046 |
| w18 | 35 | -0.106189 | -6.842 |
| w19 | 40 | 0.009253 | -0.274 |
| w20 | 37 | 0.14947 | 10.142 |
| w21 | 26 | 0.08781 | 94.899 |
| w22 | 33 | -0.171867 | -21.328 |
| w23 | 28 | 0.040481 | 6.443 |
| w24 | 35 | 0.158888 | 33.739 |
| w25 | 29 | -0.01789 | 64.441 |
| w26 | 33 | -0.055293 | 8.655 |
| w27 | 28 | 0.036458 | 31.46 |
| w28 | 30 | -0.12901 | -18.558 |
| w29 | 24 | -0.037142 | -3.573 |
| w30 | 36 | 0.063153 | 23.162 |
| w31 | 33 | -0.058495 | 25.111 |
| w32 | 20 | 0.285861 | -8.522 |

