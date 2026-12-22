# Backtest of 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 5 | 0.019076 | 0.639 |
| w11 | 1 | -0.078399 | -2.04 |
| w12 | 10 | -0.151009 | -25.028 |
| w13 | 9 | -0.032225 | -3.005 |
| w14 | 12 | 0.116484 | 13.35 |
| w15 | 26 | 0.139173 | 31.737 |
| w16 | 0 | None | 0.0 |
| w17 | 0 | None | 0.0 |
| w18 | 30 | -0.090059 | -17.983 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 30 | 0.124819 | 24.054 |
| w23 | 16 | 0.300017 | 53.301 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 18 | -0.07279 | -17.491 |
| w27 | 15 | 0.097185 | 10.539 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.098245 | 0.797 |
| w30 | 22 | 0.086276 | 4.899 |
| w31 | 3 | 0.089981 | -3.799 |
| w32 | 0 | None | 0.0 |

