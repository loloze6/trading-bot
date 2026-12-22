# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 17 | 0.086381 | 23.799 |
| w17 | 6 | 0.161546 | 2.631 |
| w18 | 12 | -0.210182 | -16.795 |
| w19 | 1 | -0.123142 | -2.727 |
| w20 | 4 | -0.046504 | -6.219 |
| w21 | 0 | -0.078389 | 0.0 |
| w22 | 11 | 0.368833 | 27.047 |
| w23 | 1 | -0.053796 | -2.04 |
| w24 | 11 | 0.091807 | 16.081 |
| w25 | 2 | -0.131529 | -14.926 |
| w26 | 0 | None | 0.0 |
| w27 | 11 | 0.212917 | 71.448 |
| w28 | 4 | 0.009471 | 0.085 |
| w29 | 9 | 0.045503 | 7.139 |
| w30 | 0 | 0.034876 | 0.0 |
| w31 | 1 | -0.056211 | -3.542 |
| w32 | 11 | -0.074998 | -17.656 |

