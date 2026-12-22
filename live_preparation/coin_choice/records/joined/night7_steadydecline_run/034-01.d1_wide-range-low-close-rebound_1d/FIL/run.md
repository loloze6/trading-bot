# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 21 | 0.016038 | -5.822 |
| w20 | 55 | -0.040884 | -21.972 |
| w21 | 32 | 0.199315 | 15.955 |
| w22 | 60 | 0.176309 | 46.654 |
| w23 | 0 | None | 0.0 |
| w24 | 32 | 0.045439 | 10.159 |
| w25 | 79 | -0.065344 | -18.782 |
| w26 | 48 | 0.006952 | -10.995 |
| w27 | 39 | 0.04806 | 16.84 |
| w28 | 57 | -0.024693 | -14.139 |
| w29 | 5 | 0.124365 | 5.697 |
| w30 | 38 | -0.084066 | -13.919 |
| w31 | 54 | 0.0582 | -3.584 |
| w32 | 42 | -0.195914 | -31.785 |

