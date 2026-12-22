# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 8 | 0.079823 | 5.687 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | 0.080568 | 2.118 |
| w20 | 4 | -0.056966 | -2.31 |
| w21 | 2 | 0.057771 | 3.868 |
| w22 | 9 | 0.127019 | 13.394 |
| w23 | 4 | 0.14352 | 3.511 |
| w24 | 15 | -0.125067 | -9.052 |
| w25 | 5 | -0.100676 | -16.883 |
| w26 | 10 | 0.033838 | -7.664 |
| w27 | 18 | 0.090851 | 17.689 |
| w28 | 1 | 0.020662 | -0.768 |
| w29 | 16 | -0.042781 | -2.58 |
| w30 | 0 | -0.019673 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | 0.068943 | 8.169 |

