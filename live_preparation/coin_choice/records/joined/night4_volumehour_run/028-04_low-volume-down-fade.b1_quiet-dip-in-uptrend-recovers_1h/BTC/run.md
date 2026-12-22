# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 164 | 0.019402 | -8.429 |
| w2 | 111 | -0.011463 | 6.413 |
| w3 | 257 | 0.01312 | 35.731 |
| w4 | 234 | 0.01271 | 18.706 |
| w5 | 260 | -0.004313 | -6.702 |
| w6 | 321 | -0.02687 | 20.402 |
| w7 | 194 | 0.013281 | 0.709 |
| w8 | 170 | 0.024972 | 3.53 |
| w9 | 134 | 0.017911 | -8.819 |
| w10 | 138 | -0.013505 | 13.282 |
| w11 | 174 | 0.018074 | 49.557 |
| w12 | 108 | 0.041767 | 6.578 |
| w13 | 228 | -0.010791 | 5.989 |
| w14 | 156 | -0.002072 | 1.99 |
| w15 | 284 | 0.008879 | 28.2 |
| w16 | 241 | -0.004452 | 12.452 |
| w17 | 200 | 0.004174 | 9.555 |
| w18 | 170 | -0.013311 | -21.139 |
| w19 | 125 | 0.038131 | 16.529 |
| w20 | 127 | 0.011958 | -20.679 |
| w21 | 122 | 0.050386 | -7.451 |
| w22 | 152 | 0.018704 | 44.99 |
| w23 | 115 | 0.006997 | 7.949 |
| w24 | 209 | 0.025904 | 30.548 |
| w25 | 173 | 0.031829 | 7.471 |
| w26 | 134 | 0.007211 | 1.663 |
| w27 | 176 | 0.032217 | 22.997 |
| w28 | 113 | 0.007736 | -1.677 |
| w29 | 177 | 0.007983 | 3.396 |
| w30 | 143 | -0.034957 | -11.832 |
| w31 | 150 | 0.010481 | 13.898 |
| w32 | 136 | -0.008899 | -6.438 |

