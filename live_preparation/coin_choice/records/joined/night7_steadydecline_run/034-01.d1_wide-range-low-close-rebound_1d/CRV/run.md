# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 64 | -0.027595 | -17.67 |
| w21 | 22 | 0.195247 | 15.876 |
| w22 | 18 | 0.078959 | 9.584 |
| w23 | 2 | 0.021345 | -0.05 |
| w24 | 30 | 0.111839 | 16.572 |
| w25 | 54 | -0.023033 | -17.104 |
| w26 | 74 | 0.120483 | 3.33 |
| w27 | 43 | 0.167056 | 94.978 |
| w28 | 89 | 0.160416 | 20.308 |
| w29 | 2 | -0.024684 | -1.863 |
| w30 | 23 | 0.03256 | -2.895 |
| w31 | 20 | 0.02031 | -3.556 |
| w32 | 35 | -0.039719 | -3.027 |

