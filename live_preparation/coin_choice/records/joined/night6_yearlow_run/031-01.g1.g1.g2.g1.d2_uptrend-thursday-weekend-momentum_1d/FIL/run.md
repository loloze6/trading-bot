# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.059508 | 3.72 |
| w18 | 5 | -0.067298 | 2.18 |
| w19 | 3 | 0.057908 | -2.518 |
| w20 | 4 | 0.076851 | 8.965 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.089753 | -6.863 |
| w23 | 3 | -0.138993 | -5.9 |
| w24 | 13 | -0.172723 | 2.258 |
| w25 | 11 | 0.013836 | 6.395 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.232653 | 58.184 |
| w28 | 2 | 0.163422 | -0.208 |
| w29 | 5 | -0.12831 | -1.761 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.017606 | -5.319 |
| w32 | 3 | 0.242768 | 2.797 |

