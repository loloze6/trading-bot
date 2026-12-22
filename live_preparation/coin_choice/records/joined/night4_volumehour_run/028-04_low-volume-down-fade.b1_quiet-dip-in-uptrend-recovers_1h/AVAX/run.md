# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 110 | 0.002053 | -3.757 |
| w21 | 111 | 0.001075 | -17.508 |
| w22 | 146 | 0.022654 | 0.754 |
| w23 | 72 | 0.031437 | -6.311 |
| w24 | 202 | -0.000293 | -3.696 |
| w25 | 143 | -0.001176 | 48.25 |
| w26 | 154 | 0.02858 | -25.745 |
| w27 | 178 | 0.021886 | 43.069 |
| w28 | 123 | 0.010867 | -1.583 |
| w29 | 189 | 0.005084 | -11.457 |
| w30 | 134 | 0.013204 | -9.727 |
| w31 | 150 | -0.002571 | -16.627 |
| w32 | 150 | -0.00889 | -24.919 |

