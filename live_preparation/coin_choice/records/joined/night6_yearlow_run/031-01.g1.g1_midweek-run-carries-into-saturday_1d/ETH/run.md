# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 15 | 0.044552 | 3.174 |
| w2 | 16 | -0.192916 | -18.251 |
| w3 | 14 | -0.001 | 5.297 |
| w4 | 15 | -0.183591 | -18.765 |
| w5 | 14 | 0.026923 | 3.189 |
| w6 | 15 | -0.037775 | -3.57 |
| w7 | 14 | 0.069844 | 8.088 |
| w8 | 16 | 0.032397 | 5.249 |
| w9 | 15 | 0.161205 | 26.148 |
| w10 | 12 | -0.001692 | -1.221 |
| w11 | 14 | -0.02958 | -4.759 |
| w12 | 12 | -0.048311 | -4.814 |
| w13 | 14 | 0.095314 | 10.37 |
| w14 | 16 | 0.284918 | 32.958 |
| w15 | 13 | 0.002247 | -2.117 |
| w16 | 14 | -0.123025 | -12.084 |
| w17 | 13 | 0.156141 | 16.763 |
| w18 | 18 | 0.00023 | -1.473 |
| w19 | 13 | 0.100971 | 9.093 |
| w20 | 13 | 0.077216 | 6.919 |
| w21 | 14 | -0.009611 | -1.046 |
| w22 | 15 | -0.002721 | 1.214 |
| w23 | 16 | -0.080327 | -8.598 |
| w24 | 17 | -0.041303 | -5.636 |
| w25 | 14 | 0.099305 | 11.625 |
| w26 | 15 | -0.036964 | -3.82 |
| w27 | 15 | 0.094761 | 7.896 |
| w28 | 13 | -0.015425 | -2.531 |
| w29 | 17 | 0.098748 | 12.529 |
| w30 | 16 | -0.019995 | -2.326 |
| w31 | 16 | 0.074421 | 8.344 |
| w32 | 15 | -0.016997 | -3.176 |

