# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 31 | -0.006568 | 32.492 |
| w7 | 13 | -0.023938 | 6.686 |
| w8 | 17 | -0.004537 | 5.552 |
| w9 | 30 | 0.084913 | 25.034 |
| w10 | 24 | 0.05918 | 11.417 |
| w11 | 31 | -0.014486 | 4.583 |
| w12 | 18 | 0.033629 | 10.983 |
| w13 | 35 | 0.050518 | 22.165 |
| w14 | 26 | -0.005175 | 2.392 |
| w15 | 33 | 0.038684 | 77.535 |
| w16 | 51 | 0.09391 | 36.837 |
| w17 | 34 | 0.01096 | 8.584 |
| w18 | 22 | -0.011898 | -8.48 |
| w19 | 14 | -0.012139 | -5.928 |
| w20 | 12 | -0.052797 | -8.001 |
| w21 | 24 | 0.002006 | -0.763 |
| w22 | 40 | 0.084362 | 7.943 |
| w23 | 19 | 0.272476 | 17.759 |
| w24 | 28 | -0.015986 | -3.412 |
| w25 | 20 | 0.092405 | -3.51 |
| w26 | 25 | -0.047711 | -8.706 |
| w27 | 35 | 0.069399 | 28.235 |
| w28 | 31 | 0.056843 | 6.455 |
| w29 | 50 | 0.090271 | 7.503 |
| w30 | 24 | 0.001976 | -4.614 |
| w31 | 36 | -0.016279 | -10.972 |
| w32 | 30 | 0.103976 | 18.025 |

