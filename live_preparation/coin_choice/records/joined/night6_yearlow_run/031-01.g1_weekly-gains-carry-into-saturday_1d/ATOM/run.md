# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 7 | 0.006972 | 0.073 |
| w13 | 10 | -0.120848 | -18.839 |
| w14 | 9 | -0.029993 | -0.259 |
| w15 | 6 | 0.066137 | 2.056 |
| w16 | 11 | -0.078468 | -4.776 |
| w17 | 10 | 0.110642 | 13.51 |
| w18 | 6 | -0.075447 | -8.105 |
| w19 | 8 | -0.010603 | -1.896 |
| w20 | 8 | -0.03566 | -4.462 |
| w21 | 9 | 0.005548 | -1.575 |
| w22 | 9 | -0.068698 | -5.25 |
| w23 | 4 | 0.038536 | -0.18 |
| w24 | 9 | 0.095211 | 9.258 |
| w25 | 6 | 0.059759 | 2.968 |
| w26 | 6 | 0.140052 | 4.769 |
| w27 | 6 | 0.081018 | 7.972 |
| w28 | 8 | 0.007595 | -1.672 |
| w29 | 6 | 0.176786 | 10.449 |
| w30 | 3 | 0.034243 | -0.233 |
| w31 | 10 | 0.022514 | -1.426 |
| w32 | 7 | -0.049499 | -7.837 |

