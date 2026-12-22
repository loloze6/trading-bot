# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 102 | -0.008571 | -11.465 |
| w8 | 136 | 0.001775 | -22.285 |
| w9 | 134 | -0.006861 | -12.06 |
| w10 | 148 | 0.012501 | -8.329 |
| w11 | 153 | 0.004064 | -26.898 |
| w12 | 178 | 0.065514 | -1.998 |
| w13 | 241 | 0.016381 | 7.952 |
| w14 | 155 | 0.018181 | -12.858 |
| w15 | 234 | -0.038142 | -38.151 |
| w16 | 247 | -0.018171 | 18.842 |
| w17 | 151 | 0.009697 | 1.666 |
| w18 | 111 | 0.020387 | -25.703 |
| w19 | 104 | 0.039762 | -4.084 |
| w20 | 64 | -0.001855 | -9.859 |
| w21 | 69 | -0.006652 | -30.653 |
| w22 | 122 | -0.000952 | 6.995 |
| w23 | 106 | -0.006968 | -6.401 |
| w24 | 128 | 0.006824 | -24.524 |
| w25 | 145 | 0.018522 | 12.829 |
| w26 | 111 | 0.026519 | -22.635 |
| w27 | 149 | -0.001762 | -15.098 |
| w28 | 85 | 0.025893 | -10.87 |
| w29 | 172 | -0.000983 | -23.117 |
| w30 | 174 | -0.00675 | -27.24 |
| w31 | 114 | -0.018006 | -26.96 |
| w32 | 92 | -0.006612 | -10.876 |

