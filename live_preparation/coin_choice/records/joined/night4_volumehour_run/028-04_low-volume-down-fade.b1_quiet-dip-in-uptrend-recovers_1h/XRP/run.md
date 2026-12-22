# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 211 | 0.031439 | 49.78 |
| w7 | 101 | 0.005863 | 19.479 |
| w8 | 120 | 0.01475 | -0.23 |
| w9 | 128 | 0.021327 | -4.838 |
| w10 | 107 | -0.029894 | -16.275 |
| w11 | 136 | 4.7e-05 | -9.109 |
| w12 | 157 | -0.01214 | -15.093 |
| w13 | 220 | 0.009734 | 4.777 |
| w14 | 146 | 0.009194 | 27.158 |
| w15 | 194 | -0.008574 | -3.367 |
| w16 | 181 | 0.042291 | 54.563 |
| w17 | 137 | -0.011737 | 23.326 |
| w18 | 154 | 0.006019 | -17.984 |
| w19 | 118 | 0.007591 | -1.203 |
| w20 | 99 | -0.003935 | -20.45 |
| w21 | 119 | -0.018556 | -20.157 |
| w22 | 131 | 0.003508 | -9.189 |
| w23 | 123 | 0.026613 | -0.949 |
| w24 | 194 | 0.01724 | 3.299 |
| w25 | 170 | -0.022041 | -33.176 |
| w26 | 160 | 0.004184 | 4.497 |
| w27 | 150 | 0.03055 | 34.097 |
| w28 | 169 | -0.008364 | -2.48 |
| w29 | 173 | 0.016513 | -16.264 |
| w30 | 138 | -0.017183 | -22.251 |
| w31 | 152 | 0.005541 | 6.097 |
| w32 | 111 | -0.009689 | 1.532 |

