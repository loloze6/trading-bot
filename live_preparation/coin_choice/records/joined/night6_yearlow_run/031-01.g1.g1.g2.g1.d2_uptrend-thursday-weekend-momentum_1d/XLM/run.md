# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 3 | 0.034437 | 0.25 |
| w9 | 5 | 0.007415 | -0.516 |
| w10 | 7 | 0.083073 | 4.067 |
| w11 | 3 | -0.057197 | -3.802 |
| w12 | 2 | -0.076194 | -3.148 |
| w13 | 7 | -0.000964 | -9.629 |
| w14 | 11 | -0.058455 | 0.689 |
| w15 | 7 | 0.094129 | 16.93 |
| w16 | 12 | -0.05053 | 5.754 |
| w17 | 5 | 0.036248 | -1.035 |
| w18 | 3 | -0.075514 | -2.544 |
| w19 | 3 | 0.015878 | 1.356 |
| w20 | 3 | -0.040753 | -1.041 |
| w21 | 2 | 0.038671 | -5.005 |
| w22 | 10 | 0.00798 | -5.776 |
| w23 | 5 | -0.07818 | -3.325 |
| w24 | 4 | -0.003223 | 2.001 |
| w25 | 4 | -0.092249 | -13.206 |
| w26 | 0 | -0.095364 | 0.0 |
| w27 | 10 | 0.261162 | 176.829 |
| w28 | 2 | 0.131097 | 0.144 |
| w29 | 10 | -0.117366 | -5.627 |
| w30 | 1 | -0.000202 | -0.774 |
| w31 | 2 | -0.029852 | -4.552 |
| w32 | 9 | 0.204157 | 6.109 |

