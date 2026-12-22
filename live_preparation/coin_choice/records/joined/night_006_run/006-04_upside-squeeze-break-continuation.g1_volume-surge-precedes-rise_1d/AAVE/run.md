# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 23 | -0.005889 | -4.761 |
| w18 | 37 | 0.063357 | 2.507 |
| w19 | 20 | 0.207983 | 25.986 |
| w20 | 31 | 0.047387 | 3.904 |
| w21 | 25 | -0.094449 | -20.35 |
| w22 | 26 | 0.057099 | 13.712 |
| w23 | 22 | 0.015418 | -11.569 |
| w24 | 36 | -0.104732 | 5.852 |
| w25 | 20 | 0.098966 | 13.719 |
| w26 | 32 | -0.093036 | -4.93 |
| w27 | 30 | -0.095547 | -1.128 |
| w28 | 31 | -0.105753 | -16.399 |
| w29 | 37 | -0.134694 | -6.799 |
| w30 | 21 | 0.062433 | -1.559 |
| w31 | 20 | -0.057243 | -23.698 |
| w32 | 21 | 0.044854 | 12.613 |

