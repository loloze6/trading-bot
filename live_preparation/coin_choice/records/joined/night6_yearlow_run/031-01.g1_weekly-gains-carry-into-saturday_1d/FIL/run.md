# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.059275 | 3.473 |
| w18 | 7 | 0.05105 | 3.389 |
| w19 | 5 | 0.021859 | -0.404 |
| w20 | 3 | 0.173725 | 8.933 |
| w21 | 7 | 0.042259 | 0.524 |
| w22 | 8 | 0.089476 | 11.078 |
| w23 | 8 | -0.04887 | -5.903 |
| w24 | 9 | 0.006468 | 2.545 |
| w25 | 6 | 0.029218 | 0.316 |
| w26 | 9 | 0.089693 | 3.58 |
| w27 | 8 | 0.121148 | 12.951 |
| w28 | 7 | -0.034676 | -2.574 |
| w29 | 6 | 0.12844 | 8.042 |
| w30 | 5 | -0.09379 | -6.457 |
| w31 | 8 | -0.039474 | -4.249 |
| w32 | 4 | -0.168505 | -13.67 |

