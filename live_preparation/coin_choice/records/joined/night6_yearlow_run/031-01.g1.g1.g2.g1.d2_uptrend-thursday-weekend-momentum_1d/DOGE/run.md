# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 10 | -0.166502 | -0.506 |
| w15 | 10 | 0.038533 | 50.52 |
| w16 | 13 | 0.064695 | 27.603 |
| w17 | 6 | 0.14813 | 1.653 |
| w18 | 3 | -0.059987 | -6.926 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.141765 | -3.758 |
| w21 | 6 | 0.08201 | 61.911 |
| w22 | 5 | 0.067042 | 2.139 |
| w23 | 2 | -0.012199 | 3.629 |
| w24 | 12 | 0.068268 | 1.576 |
| w25 | 7 | 0.096836 | 11.16 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.050153 | 28.262 |
| w28 | 2 | 0.27241 | 1.008 |
| w29 | 9 | -0.058087 | 1.781 |
| w30 | 4 | -0.204404 | -11.041 |
| w31 | 3 | 0.03207 | 0.337 |
| w32 | 5 | -0.076297 | -10.588 |

