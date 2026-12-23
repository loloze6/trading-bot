# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 15 | -0.070663 | 0.127 |
| w7 | 8 | 0.137046 | 8.377 |
| w8 | 6 | 0.027684 | 0.156 |
| w9 | 11 | 0.188511 | 14.656 |
| w10 | 7 | 0.169864 | 7.703 |
| w11 | 7 | -0.068793 | -6.539 |
| w12 | 8 | -0.100683 | -8.83 |
| w13 | 15 | 0.007835 | -3.291 |
| w14 | 12 | 0.014131 | 29.144 |
| w15 | 9 | 0.014445 | 98.868 |
| w16 | 13 | -0.025839 | 13.98 |
| w17 | 11 | 0.107522 | 23.16 |
| w18 | 7 | -0.136849 | -7.025 |
| w19 | 8 | -0.075654 | 4.782 |
| w20 | 5 | -0.031758 | 1.104 |
| w21 | 4 | 0.053407 | -1.901 |
| w22 | 13 | 0.039151 | 1.745 |
| w23 | 7 | -0.070197 | -9.38 |
| w24 | 12 | -0.035919 | -1.433 |
| w25 | 8 | -0.072445 | -10.427 |
| w26 | 8 | -0.006145 | 2.315 |
| w27 | 14 | 0.399538 | 126.225 |
| w28 | 6 | -0.05092 | -3.043 |
| w29 | 13 | 0.017865 | 4.8 |
| w30 | 5 | -0.157498 | -6.008 |
| w31 | 12 | 0.039666 | -3.947 |
| w32 | 7 | 0.123747 | 5.73 |

