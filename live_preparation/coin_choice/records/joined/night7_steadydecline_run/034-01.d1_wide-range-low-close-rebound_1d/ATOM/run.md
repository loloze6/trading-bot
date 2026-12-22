# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 52 | 0.090656 | 7.832 |
| w16 | 82 | 0.05318 | 51.889 |
| w17 | 59 | 0.062134 | 15.003 |
| w18 | 32 | 0.22107 | 41.606 |
| w19 | 13 | 0.111333 | 5.415 |
| w20 | 36 | -0.007539 | -4.684 |
| w21 | 39 | 0.104245 | 8.098 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 39 | 0.145602 | 31.153 |
| w25 | 63 | -0.136499 | -31.253 |
| w26 | 62 | -0.030101 | -34.564 |
| w27 | 70 | -0.005608 | 9.458 |
| w28 | 85 | -0.000329 | -14.613 |
| w29 | 4 | 0.084069 | 4.835 |
| w30 | 37 | 0.066373 | -5.359 |
| w31 | 22 | -0.085599 | -9.708 |
| w32 | 27 | 0.074253 | 4.493 |

