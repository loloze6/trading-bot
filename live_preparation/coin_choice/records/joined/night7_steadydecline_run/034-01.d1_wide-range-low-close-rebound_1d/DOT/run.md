# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 4 | -0.11048 | -5.209 |
| w20 | 54 | 0.064988 | -4.346 |
| w21 | 17 | 0.022951 | -3.807 |
| w22 | 14 | -0.034752 | -3.349 |
| w23 | 0 | None | 0.0 |
| w24 | 54 | 0.182803 | 61.478 |
| w25 | 66 | -0.126119 | -29.251 |
| w26 | 72 | -0.053081 | -31.261 |
| w27 | 38 | 0.025542 | 16.671 |
| w28 | 59 | -0.068942 | -20.525 |
| w29 | 37 | -0.051255 | -13.377 |
| w30 | 50 | 0.007184 | -10.633 |
| w31 | 47 | 0.047303 | -2.161 |
| w32 | 0 | None | 0.0 |

