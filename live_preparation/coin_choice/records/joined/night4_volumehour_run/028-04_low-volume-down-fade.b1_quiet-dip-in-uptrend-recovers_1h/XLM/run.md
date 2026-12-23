# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 115 | 0.009867 | -8.681 |
| w9 | 141 | -0.005 | -11.002 |
| w10 | 98 | -0.003653 | -9.662 |
| w11 | 81 | 0.004534 | -7.424 |
| w12 | 85 | 0.006395 | -24.155 |
| w13 | 172 | 0.000317 | 5.453 |
| w14 | 174 | 0.009572 | -11.439 |
| w15 | 149 | -0.00168 | -0.987 |
| w16 | 232 | 0.031909 | 35.546 |
| w17 | 167 | -0.001477 | -24.37 |
| w18 | 178 | 0.010836 | -33.125 |
| w19 | 125 | 0.026012 | -10.916 |
| w20 | 78 | 0.013312 | -7.04 |
| w21 | 42 | -0.020379 | -13.929 |
| w22 | 129 | 0.026016 | -11.542 |
| w23 | 115 | 0.032406 | 0.612 |
| w24 | 176 | 0.015523 | -15.492 |
| w25 | 140 | -0.00449 | -17.39 |
| w26 | 104 | 0.016314 | -20.208 |
| w27 | 165 | 0.019478 | 28.817 |
| w28 | 169 | 0.019324 | -8.725 |
| w29 | 126 | 0.013045 | 1.552 |
| w30 | 130 | -0.014242 | -29.73 |
| w31 | 166 | -0.000845 | -24.895 |
| w32 | 94 | -0.02405 | 12.587 |

