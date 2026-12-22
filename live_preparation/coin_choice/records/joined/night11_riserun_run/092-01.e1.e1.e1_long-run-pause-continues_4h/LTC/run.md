# Backtest of 092-01.e1.e1.e1_long-run-pause-continues_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | -0.012271 | 6.672 |
| w2 | 12 | 0.05017 | -0.068 |
| w3 | 5 | -0.048754 | -2.866 |
| w4 | 8 | -0.020639 | -1.649 |
| w5 | 12 | 0.031229 | -0.101 |
| w6 | 16 | 0.015701 | -0.12 |
| w7 | 4 | -0.027349 | 3.875 |
| w8 | 12 | 0.008619 | -5.927 |
| w9 | 9 | 0.049354 | -7.238 |
| w10 | 15 | 0.001347 | 2.426 |
| w11 | 14 | 0.015955 | -7.718 |
| w12 | 11 | -0.031369 | -21.543 |
| w13 | 22 | -0.030787 | -2.291 |
| w14 | 20 | 0.009894 | 17.375 |
| w15 | 21 | 0.029155 | 64.435 |
| w16 | 18 | 0.063288 | 22.432 |
| w17 | 12 | 0.012063 | -8.547 |
| w18 | 17 | 0.062561 | 21.644 |
| w19 | 17 | 0.021212 | 8.133 |
| w20 | 6 | -0.05271 | -2.094 |
| w21 | 15 | -0.018822 | 0.132 |
| w22 | 6 | -0.013306 | 3.45 |
| w23 | 10 | 0.036015 | 4.259 |
| w24 | 19 | 0.051896 | 6.835 |
| w25 | 14 | 0.000866 | 0.107 |
| w26 | 8 | 0.01899 | 1.919 |
| w27 | 23 | -0.057984 | -21.536 |
| w28 | 21 | 0.059992 | -11.649 |
| w29 | 21 | 0.051034 | 14.827 |
| w30 | 17 | 0.013913 | -16.326 |
| w31 | 20 | -0.005831 | -3.314 |
| w32 | 15 | 0.006643 | 17.931 |

