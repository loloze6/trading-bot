# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 14 | 0.10321 | 11.45 |
| w2 | 17 | -0.152935 | -17.413 |
| w3 | 16 | 0.139664 | 17.502 |
| w4 | 21 | -0.03927 | -3.954 |
| w5 | 11 | 0.006147 | 2.462 |
| w6 | 13 | 0.165514 | 20.403 |
| w7 | 8 | 0.071083 | 4.974 |
| w8 | 7 | 0.157228 | 8.035 |
| w9 | 13 | 0.012456 | -3.399 |
| w10 | 8 | 0.010246 | 1.816 |
| w11 | 13 | -0.127739 | -12.059 |
| w12 | 11 | 0.280249 | 19.049 |
| w13 | 12 | 0.180392 | 12.93 |
| w14 | 12 | 0.125186 | 17.221 |
| w15 | 15 | 0.139049 | 17.92 |
| w16 | 12 | -0.067069 | -2.201 |
| w17 | 4 | 0.248439 | 14.924 |
| w18 | 10 | 0.057695 | 5.448 |
| w19 | 14 | 0.101987 | 7.055 |
| w20 | 13 | 0.145391 | 11.182 |
| w21 | 7 | 0.188331 | 12.42 |
| w22 | 13 | 0.053539 | 4.465 |
| w23 | 12 | -0.05674 | -5.22 |
| w24 | 11 | 0.016067 | 1.101 |
| w25 | 7 | 0.038971 | 6.258 |
| w26 | 8 | 0.131721 | 8.293 |
| w27 | 14 | 0.051143 | 9.628 |
| w28 | 13 | -0.02303 | -2.534 |
| w29 | 13 | 0.219284 | 24.081 |
| w30 | 9 | 0.058951 | 3.103 |
| w31 | 7 | -0.038395 | -5.106 |
| w32 | 13 | 0.149954 | 11.752 |

