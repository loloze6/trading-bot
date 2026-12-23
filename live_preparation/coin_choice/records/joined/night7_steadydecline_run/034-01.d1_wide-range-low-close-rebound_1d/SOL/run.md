# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 21 | -0.102444 | -23.308 |
| w22 | 37 | 0.079644 | 31.499 |
| w23 | 8 | 0.024119 | 1.188 |
| w24 | 51 | 0.078141 | 63.271 |
| w25 | 63 | -0.099698 | -12.924 |
| w26 | 68 | 0.053111 | 6.918 |
| w27 | 0 | None | 0.0 |
| w28 | 83 | 0.101983 | 7.517 |
| w29 | 22 | 0.061422 | 9.023 |
| w30 | 48 | 0.023263 | -5.502 |
| w31 | 27 | -0.039232 | -13.973 |
| w32 | 6 | 0.090689 | 5.844 |

