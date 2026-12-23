# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 9 | 0.079102 | 2.456 |
| w10 | 8 | 0.031744 | 1.035 |
| w11 | 0 | None | 0.0 |
| w12 | 5 | 0.080053 | 3.09 |
| w13 | 16 | 0.187098 | 10.765 |
| w14 | 0 | None | 0.0 |
| w15 | 11 | -0.047039 | -6.486 |
| w16 | 25 | 0.04205 | 9.423 |
| w17 | 19 | 0.323987 | 27.89 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 27 | 0.233063 | 19.535 |
| w21 | 5 | 0.39933 | 22.74 |
| w22 | 0 | None | 0.0 |
| w23 | 13 | 0.078148 | 5.334 |
| w24 | 8 | 0.184883 | 7.226 |
| w25 | 32 | 0.03891 | 2.379 |
| w26 | 3 | 0.135949 | 3.568 |
| w27 | 3 | 0.068417 | 2.348 |
| w28 | 9 | -0.067301 | -5.503 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | 0.11506 | 3.934 |
| w31 | 9 | 0.246056 | 13.987 |
| w32 | 16 | 0.045664 | -0.576 |

