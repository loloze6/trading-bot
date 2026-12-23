# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 212 | 0.007924 | 62.578 |
| w14 | 241 | 0.01416 | 60.33 |
| w15 | 166 | 0.011182 | -10.665 |
| w16 | 308 | 0.025535 | 4.513 |
| w17 | 223 | 0.024057 | 6.978 |
| w18 | 199 | 0.002621 | -28.289 |
| w19 | 109 | -0.000194 | -1.234 |
| w20 | 159 | 0.02712 | -6.283 |
| w21 | 148 | 0.0155 | -17.143 |
| w22 | 191 | -0.037513 | -20.79 |
| w23 | 109 | 0.026796 | -8.702 |
| w24 | 259 | 0.000134 | 5.505 |
| w25 | 183 | 0.004858 | 7.614 |
| w26 | 156 | 0.032048 | 7.827 |
| w27 | 256 | 0.013222 | 6.334 |
| w28 | 127 | -0.008682 | 2.571 |
| w29 | 192 | 0.033321 | -9.356 |
| w30 | 117 | -0.020371 | -25.637 |
| w31 | 172 | 0.032913 | -9.349 |
| w32 | 184 | 0.014437 | 34.965 |

