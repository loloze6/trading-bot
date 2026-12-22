# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 16 | -0.012503 | 1.128 |
| w7 | 12 | 0.044293 | 2.66 |
| w8 | 16 | -0.008336 | 0.966 |
| w9 | 15 | 0.09435 | 13.093 |
| w10 | 14 | -0.022539 | -3.18 |
| w11 | 16 | -0.070528 | -10.221 |
| w12 | 15 | -0.052478 | -5.018 |
| w13 | 15 | 0.040881 | 0.738 |
| w14 | 16 | 0.241465 | 33.679 |
| w15 | 15 | 0.139438 | 37.995 |
| w16 | 14 | 0.098723 | 11.376 |
| w17 | 12 | 0.155994 | 15.663 |
| w18 | 15 | 0.024656 | 2.586 |
| w19 | 14 | 0.06913 | 8.602 |
| w20 | 13 | 0.089442 | 7.71 |
| w21 | 16 | -0.048247 | -9.854 |
| w22 | 14 | -0.027501 | -1.969 |
| w23 | 15 | -0.033252 | -8.577 |
| w24 | 16 | -0.019995 | -2.329 |
| w25 | 15 | 0.068911 | 5.09 |
| w26 | 12 | -0.012646 | -8.028 |
| w27 | 15 | 0.192694 | 27.732 |
| w28 | 15 | -0.037326 | -3.467 |
| w29 | 18 | 0.07717 | 6.562 |
| w30 | 17 | -0.105775 | -11.145 |
| w31 | 16 | 0.047614 | 2.001 |
| w32 | 16 | -0.024178 | -6.701 |

