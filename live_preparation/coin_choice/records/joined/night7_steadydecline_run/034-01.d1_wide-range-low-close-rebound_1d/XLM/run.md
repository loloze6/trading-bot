# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | 0.024727 | 0.0 |
| w10 | 0 | -0.044164 | 0.0 |
| w11 | 36 | 0.023387 | -4.688 |
| w12 | 42 | -0.129718 | -24.399 |
| w13 | 49 | 0.038969 | -0.456 |
| w14 | 31 | -0.006159 | 2.101 |
| w15 | 54 | 0.188152 | 52.38 |
| w16 | 81 | -0.051339 | 10.559 |
| w17 | 41 | 0.058776 | 2.643 |
| w18 | 10 | -0.02396 | -3.388 |
| w19 | 0 | None | 0.0 |
| w20 | 46 | 0.043486 | -3.524 |
| w21 | 23 | 0.190173 | 13.602 |
| w22 | 19 | 0.058853 | 6.449 |
| w23 | 46 | 0.001743 | 21.575 |
| w24 | 25 | -0.037449 | -4.269 |
| w25 | 59 | 0.069132 | -3.349 |
| w26 | 52 | 0.079854 | 4.109 |
| w27 | 33 | 0.149687 | 76.537 |
| w28 | 87 | 0.02546 | -13.456 |
| w29 | 52 | 0.134084 | 33.021 |
| w30 | 19 | 0.020566 | -6.297 |
| w31 | 27 | 0.10466 | 5.959 |
| w32 | 42 | -0.007377 | 4.353 |

