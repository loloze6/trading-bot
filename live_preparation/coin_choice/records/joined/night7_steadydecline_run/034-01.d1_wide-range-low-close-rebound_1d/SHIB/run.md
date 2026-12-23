# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 13 | -0.030391 | -1.361 |
| w23 | 30 | -0.019584 | -10.811 |
| w24 | 42 | 0.181612 | 31.841 |
| w25 | 62 | 0.168058 | 64.877 |
| w26 | 66 | -0.047655 | -25.178 |
| w27 | 61 | -0.132607 | -12.656 |
| w28 | 29 | 0.051934 | 0.368 |
| w29 | 13 | -0.038505 | -4.935 |
| w30 | 19 | 0.092088 | 2.494 |
| w31 | 31 | -0.029102 | -7.945 |
| w32 | 27 | 0.00854 | -6.089 |

