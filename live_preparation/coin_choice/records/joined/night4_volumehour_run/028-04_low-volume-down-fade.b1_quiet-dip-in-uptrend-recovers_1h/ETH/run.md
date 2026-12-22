# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 1441 bars asked, 768 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 147 | 0.008078 | 11.048 |
| w3 | 85 | -0.001916 | -0.397 |
| w4 | 217 | -0.000429 | 78.227 |
| w5 | 219 | -0.007104 | 4.526 |
| w6 | 214 | -0.015513 | 10.613 |
| w7 | 131 | 0.010871 | 30.086 |
| w8 | 158 | 0.037924 | -0.404 |
| w9 | 141 | 0.000257 | 3.435 |
| w10 | 181 | -0.00932 | 28.157 |
| w11 | 167 | 0.016676 | 8.453 |
| w12 | 166 | 0.036763 | -6.775 |
| w13 | 218 | -0.010923 | 56.436 |
| w14 | 193 | 0.032404 | 73.646 |
| w15 | 194 | 0.008271 | 2.108 |
| w16 | 287 | 0.021329 | 28.337 |
| w17 | 207 | 0.015896 | 27.691 |
| w18 | 210 | -0.007401 | -16.672 |
| w19 | 129 | 0.01254 | -3.395 |
| w20 | 138 | 0.007376 | 2.561 |
| w21 | 157 | -0.00558 | 3.927 |
| w22 | 159 | 0.021036 | 22.703 |
| w23 | 117 | 0.02327 | -22.773 |
| w24 | 155 | 0.022228 | 18.25 |
| w25 | 205 | 0.010307 | 25.575 |
| w26 | 109 | -0.01505 | 9.198 |
| w27 | 140 | 0.03365 | -5.541 |
| w28 | 146 | -0.017967 | -25.475 |
| w29 | 180 | 0.010095 | 18.997 |
| w30 | 109 | 0.008599 | -7.08 |
| w31 | 181 | 0.01519 | -7.354 |
| w32 | 139 | 0.01599 | -6.036 |

