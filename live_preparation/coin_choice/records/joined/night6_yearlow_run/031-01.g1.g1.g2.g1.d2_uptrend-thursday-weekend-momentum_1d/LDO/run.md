# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 2 | 0.051665 | -0.141 |
| w22 | 15 | 0.130218 | 10.6 |
| w23 | 3 | 0.06058 | 2.643 |
| w24 | 13 | 0.050115 | 9.652 |
| w25 | 7 | 0.083308 | -8.485 |
| w26 | 4 | -0.224901 | -8.925 |
| w27 | 10 | 0.095091 | 8.783 |
| w28 | 7 | 0.143043 | 2.182 |
| w29 | 9 | 0.067784 | 9.009 |
| w30 | 1 | -0.095537 | -1.37 |
| w31 | 2 | -0.056374 | -13.134 |
| w32 | 7 | -0.000868 | -8.147 |

