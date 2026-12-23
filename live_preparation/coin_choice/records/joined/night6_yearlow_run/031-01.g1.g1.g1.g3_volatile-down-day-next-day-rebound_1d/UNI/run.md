# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 15 | 0.095298 | 8.835 |
| w21 | 5 | 0.207066 | 11.016 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.060148 | -2.277 |
| w25 | 34 | -0.007232 | -1.852 |
| w26 | 18 | 0.043163 | 2.297 |
| w27 | 13 | -0.079296 | -3.252 |
| w28 | 3 | 0.073173 | 1.666 |
| w29 | 17 | -0.095627 | -5.149 |
| w30 | 20 | -0.047053 | -4.183 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

