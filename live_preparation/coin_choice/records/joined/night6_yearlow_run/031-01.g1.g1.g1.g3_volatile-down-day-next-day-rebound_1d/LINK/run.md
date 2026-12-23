# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13, w14, w15 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 8 | 0.080848 | 5.661 |
| w17 | 14 | 0.085571 | 6.089 |
| w18 | 5 | 0.014126 | -0.383 |
| w19 | 0 | None | 0.0 |
| w20 | 15 | 0.006955 | -0.918 |
| w21 | 7 | 0.185827 | 9.56 |
| w22 | 0 | None | 0.0 |
| w23 | 9 | -0.016307 | -0.993 |
| w24 | 19 | 0.037568 | 8.733 |
| w25 | 17 | 0.170443 | 15.156 |
| w26 | 5 | 0.284229 | 10.429 |
| w27 | 22 | -0.052708 | 0.756 |
| w28 | 16 | -0.019213 | -4.271 |
| w29 | 6 | 0.220269 | 12.615 |
| w30 | 12 | -0.0382 | -4.059 |
| w31 | 2 | -0.041172 | -0.39 |
| w32 | 0 | None | 0.0 |

