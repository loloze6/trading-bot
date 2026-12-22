# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 24 | 0.047161 | 1.176 |
| w18 | 25 | -0.017121 | 7.258 |
| w19 | 23 | 0.017504 | 17.818 |
| w20 | 25 | 0.212377 | 39.639 |
| w21 | 22 | -0.062895 | -12.57 |
| w22 | 23 | 0.095402 | 25.66 |
| w23 | 21 | -0.003842 | -5.916 |
| w24 | 23 | 0.077459 | 36.563 |
| w25 | 20 | 0.118706 | 21.385 |
| w26 | 26 | -0.101708 | -2.387 |
| w27 | 26 | 0.199843 | 25.966 |
| w28 | 24 | -0.051297 | 2.478 |
| w29 | 25 | -0.073235 | -7.626 |
| w30 | 25 | -0.030598 | -12.26 |
| w31 | 17 | 0.012176 | -0.528 |
| w32 | 23 | -0.19697 | -27.185 |

