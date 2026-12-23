# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 3 | 0.067844 | 1.907 |
| w10 | 0 | None | 0.0 |
| w11 | 8 | -0.008599 | -0.768 |
| w12 | 0 | None | 0.0 |
| w13 | 21 | 0.06241 | -0.871 |
| w14 | 0 | None | 0.0 |
| w15 | 18 | -0.066911 | -7.8 |
| w16 | 22 | 0.009989 | 9.248 |
| w17 | 8 | 0.07277 | 1.777 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 7 | 0.076321 | 2.477 |
| w21 | 13 | 0.210795 | 12.048 |
| w22 | 6 | 0.152321 | 6.924 |
| w23 | 4 | -0.01875 | -0.342 |
| w24 | 1 | 0.200065 | 6.924 |
| w25 | 23 | 0.182669 | 18.401 |
| w26 | 14 | -0.072604 | -6.941 |
| w27 | 12 | -0.021853 | 3.02 |
| w28 | 15 | 0.093665 | 7.491 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 9 | 0.414337 | 19.589 |
| w32 | 4 | -0.004326 | -0.221 |

