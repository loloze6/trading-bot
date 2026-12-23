# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 10 | 0.266951 | 15.638 |
| w18 | 13 | -0.063351 | -2.106 |
| w19 | 0 | None | 0.0 |
| w20 | 10 | 0.020078 | -1.216 |
| w21 | 10 | -0.048522 | -8.249 |
| w22 | 4 | 0.087672 | 3.011 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | 0.116979 | 9.662 |
| w25 | 33 | -0.025273 | -10.501 |
| w26 | 0 | None | 0.0 |
| w27 | 16 | 0.021941 | 6.579 |
| w28 | 18 | 0.004488 | -3.095 |
| w29 | 1 | -0.028427 | -0.819 |
| w30 | 5 | -0.116646 | -5.134 |
| w31 | 7 | -0.086835 | -4.307 |
| w32 | 0 | None | 0.0 |

