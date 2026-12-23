# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 24 of 32 windows run. 8 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 35 | 0.11773 | 14.133 |
| w10 | 6 | 0.060881 | 1.766 |
| w11 | 37 | 0.093354 | 10.253 |
| w12 | 23 | 0.05105 | 1.76 |
| w13 | 74 | -0.01353 | -4.339 |
| w14 | 12 | 0.003412 | 1.683 |
| w15 | 47 | 0.028958 | 9.065 |
| w16 | 85 | -0.005332 | 45.333 |
| w17 | 44 | 0.080207 | 5.043 |
| w18 | 4 | -0.001102 | -0.667 |
| w19 | 9 | 0.007138 | -2.46 |
| w20 | 32 | -0.002876 | -10.851 |
| w21 | 41 | -0.045257 | -8.318 |
| w22 | 28 | -0.015391 | 0.71 |
| w23 | 37 | -0.087975 | -4.589 |
| w24 | 28 | -0.028882 | -1.575 |
| w25 | 52 | -0.055064 | -14.251 |
| w26 | 49 | 0.028772 | 12.24 |
| w27 | 61 | 0.089744 | 99.255 |
| w28 | 82 | 0.036858 | 2.047 |
| w29 | 15 | 0.082074 | 9.246 |
| w30 | 24 | 0.004217 | -5.605 |
| w31 | 21 | 0.188272 | 16.114 |
| w32 | 11 | 0.169355 | 19.442 |

