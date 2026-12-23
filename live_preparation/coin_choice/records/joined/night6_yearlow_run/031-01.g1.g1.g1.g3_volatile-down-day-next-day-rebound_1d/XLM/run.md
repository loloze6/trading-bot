# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | -0.019957 | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 7 | 0.009446 | -0.848 |
| w12 | 7 | -0.069532 | -6.162 |
| w13 | 15 | 0.082999 | 1.253 |
| w14 | 0 | None | 0.0 |
| w15 | 23 | 0.237512 | 34.515 |
| w16 | 11 | -0.067041 | -3.226 |
| w17 | 12 | 0.12392 | 7.753 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 12 | 0.147881 | 8.392 |
| w21 | 7 | 0.354834 | 17.61 |
| w22 | 0 | None | 0.0 |
| w23 | 14 | -0.087248 | -3.532 |
| w24 | 2 | 0.063685 | 0.357 |
| w25 | 20 | 0.24232 | 19.797 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | -0.025841 | 6.713 |
| w28 | 19 | 0.066625 | -0.815 |
| w29 | 5 | -0.016601 | -0.876 |
| w30 | 0 | None | 0.0 |
| w31 | 12 | -0.037777 | -2.147 |
| w32 | 9 | -0.000518 | -0.124 |

