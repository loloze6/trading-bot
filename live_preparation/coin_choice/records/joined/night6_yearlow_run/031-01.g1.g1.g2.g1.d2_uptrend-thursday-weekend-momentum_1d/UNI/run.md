# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 5 | 0.077134 | 4.611 |
| w18 | 2 | -0.07846 | -0.891 |
| w19 | 2 | 0.052764 | 1.332 |
| w20 | 5 | -0.065118 | -1.891 |
| w21 | 4 | 0.159234 | 9.31 |
| w22 | 9 | 0.066493 | 9.6 |
| w23 | 5 | 0.04408 | -1.638 |
| w24 | 9 | -0.082667 | -2.324 |
| w25 | 9 | 0.245149 | 41.442 |
| w26 | 0 | 0.032309 | 0.0 |
| w27 | 13 | 0.09158 | 16.252 |
| w28 | 2 | 0.119047 | 0.793 |
| w29 | 13 | 0.014672 | -7.514 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 8 | -0.136694 | -8.182 |

