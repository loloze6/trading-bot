# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 19 | 0.32045 | 21.892 |
| w18 | 5 | -0.026165 | -1.228 |
| w19 | 0 | None | 0.0 |
| w20 | 14 | 0.210184 | 10.606 |
| w21 | 1 | 0.126898 | 1.051 |
| w22 | 3 | 0.265475 | 10.138 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.001664 | 0.207 |
| w25 | 6 | 0.285866 | 16.671 |
| w26 | 4 | -0.018975 | -0.379 |
| w27 | 19 | -0.044089 | -3.468 |
| w28 | 10 | -0.060914 | -3.24 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.099061 | 0.0 |

