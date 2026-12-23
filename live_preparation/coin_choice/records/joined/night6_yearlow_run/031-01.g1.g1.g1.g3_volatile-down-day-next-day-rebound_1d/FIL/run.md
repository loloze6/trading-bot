# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 4 | 0.135518 | 4.916 |
| w20 | 20 | -0.02285 | -6.673 |
| w21 | 10 | 0.252189 | 16.742 |
| w22 | 12 | -0.015041 | 0.597 |
| w23 | 0 | None | 0.0 |
| w24 | 1 | 0.075166 | 2.49 |
| w25 | 35 | -0.001013 | -6.052 |
| w26 | 2 | 0.124074 | 3.511 |
| w27 | 16 | -0.108764 | -6.154 |
| w28 | 9 | -0.083842 | -7.254 |
| w29 | 0 | None | 0.0 |
| w30 | 17 | -0.094796 | -8.203 |
| w31 | 9 | 0.074264 | 1.676 |
| w32 | 12 | 0.032636 | -0.076 |

