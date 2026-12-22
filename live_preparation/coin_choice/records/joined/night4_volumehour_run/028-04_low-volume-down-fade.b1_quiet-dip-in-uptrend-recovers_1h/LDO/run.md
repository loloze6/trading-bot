# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 80 | -0.00534 | -22.566 |
| w22 | 159 | -0.001208 | -10.968 |
| w23 | 88 | 0.010588 | -11.811 |
| w24 | 102 | -0.046151 | 10.399 |
| w25 | 149 | 0.004684 | -17.673 |
| w26 | 125 | -0.004255 | -10.346 |
| w27 | 155 | 0.02417 | -8.381 |
| w28 | 126 | 0.003671 | -18.869 |
| w29 | 141 | 0.003516 | 2.439 |
| w30 | 111 | -0.00707 | -26.208 |
| w31 | 130 | 0.000295 | -27.378 |
| w32 | 143 | -0.019471 | -18.595 |

