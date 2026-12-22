# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 14 | -0.15421 | -10.417 |
| w16 | 15 | 0.04946 | 5.184 |
| w17 | 14 | 0.067161 | 8.089 |
| w18 | 14 | -0.037337 | -3.526 |
| w19 | 16 | 0.104125 | 7.935 |
| w20 | 16 | -0.00276 | -1.854 |
| w21 | 16 | 0.04708 | 0.936 |
| w22 | 15 | 0.044093 | 3.165 |
| w23 | 13 | -0.063032 | -7.275 |
| w24 | 16 | 0.059617 | 5.378 |
| w25 | 16 | 0.136538 | 10.179 |
| w26 | 16 | 0.051851 | 4.78 |
| w27 | 16 | -0.005348 | 1.083 |
| w28 | 15 | -0.034415 | -1.616 |
| w29 | 15 | 0.037425 | 2.423 |
| w30 | 17 | 0.055608 | 0.223 |
| w31 | 16 | 0.146395 | 9.683 |
| w32 | 18 | -0.056941 | -9.035 |

